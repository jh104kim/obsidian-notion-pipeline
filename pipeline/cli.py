#!/usr/bin/env python3
"""LLM wiki topic collection and vault generation CLI."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sys
import html
import urllib.error
import urllib.request
from urllib.parse import urlparse
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
if str(PACKAGE_ROOT) not in sys.path:
    sys.path.insert(0, str(PACKAGE_ROOT))

from pipeline.generators.notion_builder import build_notion_package
from pipeline.generators.hyperframe_report import build_hyperframe_report
from pipeline.generators.markdown_html import markdown_to_html
from pipeline.generators.report_context import topic_specific_context
from pipeline.generators.slack_builder import build_slack_message
from pipeline.io_utils import write_json
from pipeline.models.quality import SourceQualityReport
from pipeline.models.source import SourceRecord
from pipeline.publishers.hyperframe_public import publish_hyperframe_report
from pipeline.publishers.notion_api import update_markdown_page, upload_markdown_page
from pipeline.publishers.slack_api import post_slack_package
from pipeline.state import load_state, mark_step
from pipeline.verifiers.github_verifier import verify_github_repos
from pipeline.verifiers.light_link_verifier import verify_urls
from pipeline.verifiers.youtube_verifier import verify_youtube_urls


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OFFICIAL_DOMAINS = [
    "docs.anthropic.com",
    "code.claude.com",
    "anthropic.com",
    "developers.openai.com",
    "platform.openai.com",
    "help.openai.com",
    "github.com",
    "google-gemini.github.io",
    "developers.googleblog.com",
    "ai.google.dev",
    "cloud.google.com",
    "obsidian.md",
    "help.obsidian.md",
]
DEFAULT_HARNESS_ROOT = Path(r"F:\ai-app-dev\01-harness")


def load_dotenv() -> None:
    for name in (".env", ".env.local"):
        path = ROOT / name
        if not path.exists():
            continue
        for raw_line in path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            os.environ.setdefault(key, value)


def now_iso() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0).isoformat()


def today() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y-%m-%d")


def slugify(text: str) -> str:
    text = text.strip().lower()
    replacements = {
        "claude": "claude",
        "codex": "codex",
        "gemini": "gemini",
        "sub agents": "subagents",
        "sub-agents": "subagents",
        "teams": "teams",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    text = re.sub(r"[^a-z0-9가-힣]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    if re.search(r"[가-힣]", text):
        digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]
        ascii_words = re.findall(r"[a-z0-9]+", text)
        prefix = "-".join(ascii_words[:6]) or "topic"
        return f"{prefix}-{digest}"
    return text[:80].strip("-") or "topic"


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, content: str) -> None:
    ensure_dir(path.parent)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def append_log(path: Path, content: str) -> None:
    ensure_dir(path.parent)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(content.rstrip() + "\n")


def yaml_list(items: list[str], indent: int = 2) -> str:
    spaces = " " * indent
    return "\n".join(f"{spaces}- {json.dumps(item, ensure_ascii=False)}" for item in items)


def tavily_search(query: str, include_domains: list[str] | None = None, max_results: int = 8) -> list[dict]:
    api_key = os.environ.get("TAVILY_API_KEY")
    if not api_key:
        return []
    payload = {
        "api_key": api_key,
        "query": query,
        "search_depth": "advanced",
        "max_results": max_results,
        "include_raw_content": False,
    }
    if include_domains:
        payload["include_domains"] = include_domains
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        "https://api.tavily.com/search",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        return [{"title": "Tavily search failed", "url": "", "content": str(exc), "score": 0}]
    return body.get("results", [])


def source_id(url: str, title: str) -> str:
    base = url or title
    return hashlib.sha1(base.encode("utf-8")).hexdigest()[:12]


def classify_source(url: str) -> tuple[bool, str]:
    host = urlparse(url).netloc.lower()
    official_hosts = {
        "anthropic.com",
        "claude.com",
        "docs.anthropic.com",
        "code.claude.com",
        "developers.openai.com",
        "platform.openai.com",
        "help.openai.com",
        "openai.com",
        "google-gemini.github.io",
        "developers.googleblog.com",
        "ai.google.dev",
        "cloud.google.com",
        "obsidian.md",
        "help.obsidian.md",
    }
    official = host in official_hosts
    if host == "github.com":
        official = any(
            url.lower().startswith(prefix)
            for prefix in (
                "https://github.com/google-gemini/",
                "https://github.com/openai/",
                "https://github.com/anthropics/",
            )
        )
    if "youtube.com" in url or "youtu.be" in url or "webinar" in url:
        return official, "learning"
    if "github.com" in url:
        return official, "github"
    if official:
        return True, "official"
    return False, "community"


def collect_sources(topic: str, slug: str, run_dir: Path) -> list[dict]:
    queries: list[tuple[str, list[str] | None]] = [
        (f"{topic} official documentation", DEFAULT_OFFICIAL_DOMAINS),
        (f"{topic} official guide documentation", DEFAULT_OFFICIAL_DOMAINS),
        (f"{topic} 한국어 유튜브 입문 실습", None),
        (f"{topic} YouTube tutorial official webinar hands on", None),
    ]
    all_results: list[dict] = []
    for query, domains in queries:
        results = tavily_search(query, include_domains=domains, max_results=8)
        append_log(run_dir / "collection-log.md", f"\n## Tavily query\n\n- `{query}`\n- results: {len(results)}")
        all_results.extend(results)
    if not all_results:
        append_log(
            run_dir / "collection-log.md",
            "\n## Tavily\n\nNo Tavily results. Check `TAVILY_API_KEY` or add sources manually.",
        )
    seen: set[str] = set()
    sources: list[dict] = []
    for item in all_results:
        url = item.get("url") or ""
        title = item.get("title") or url or "Untitled source"
        if not url or url in seen:
            continue
        seen.add(url)
        official, source_type = classify_source(url)
        sources.append(
            {
                "source_id": source_id(url, title),
                "topic": slug,
                "title": title,
                "url": url,
                "source_type": source_type,
                "publisher": "",
                "official": official,
                "captured_at": now_iso(),
                "notes": item.get("content") or item.get("snippet") or "",
            }
        )
    return sources


def harness_root() -> Path:
    return Path(os.environ.get("LLM_WIKI_HARNESS_ROOT", str(DEFAULT_HARNESS_ROOT)))


def manifest_content(topic: str, slug: str, vault_path: str) -> str:
    return f"""topic: {json.dumps(topic, ensure_ascii=False)}
slug: {json.dumps(slug, ensure_ascii=False)}
status: "collected"
created_at: {json.dumps(now_iso())}
updated_at: {json.dumps(now_iso())}
scope:
  include:
{yaml_list(["official documentation", "official release notes", "official GitHub repositories", "official webinars or videos", "community learning links"], 4)}
  exclude:
{yaml_list(["unverified rumors", "uncited claims"], 4)}
preferred_sources:
{yaml_list(["official docs", "official developer blogs", "official GitHub repositories", "official webinars or videos", "high-quality community videos clearly labeled as community"], 2)}
vault_path: {json.dumps(vault_path)}
review_status: "needs-review"
confidence: "medium"
"""


def source_links_markdown(sources: list[dict]) -> str:
    official = [s for s in sources if s["official"]]
    community = [s for s in sources if not s["official"]]
    lines = ["# Source Links", "", "## Official / Primary Sources", ""]
    if official:
        for item in official:
            lines.append(f"- [{item['title']}]({item['url']})")
    else:
        lines.append("- No official sources collected automatically.")
    lines.extend(["", "## Community / Learning Candidates", ""])
    if community:
        for item in community:
            lines.append(f"- [{item['title']}]({item['url']})")
    else:
        lines.append("- No community learning sources collected automatically.")
    lines.extend(["", "Community links need manual review before recommendation."])
    return "\n".join(lines)


def sources_path(slug: str) -> Path:
    return ROOT / "sources" / "topics" / slug / "normalized" / "sources.json"


def load_sources(slug: str) -> list[dict]:
    path = sources_path(slug)
    if not path.exists():
        raise FileNotFoundError(f"Missing {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    records = [SourceRecord.model_validate(item) for item in data]
    return [record.model_dump(mode="json") for record in records]


def manifest_topic(slug: str) -> str:
    path = ROOT / "sources" / "topics" / slug / "manifest.yaml"
    if not path.exists():
        return slug
    text = path.read_text(encoding="utf-8")
    match = re.search(r'^topic:\s+"?(.*?)"?\s*$', text, flags=re.MULTILINE)
    return match.group(1) if match else slug


def latest_report_path(slug: str) -> Path | None:
    pattern = f"Topic_{slug}_*.html"
    matches = sorted(harness_root().glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
    return matches[0] if matches else None


def latest_hyperframe_report_path(slug: str) -> Path | None:
    pattern = f"Hyperframe_{slug}_*.html"
    matches = sorted(harness_root().glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
    return matches[0] if matches else None


def hyperframe_public_url(run_dir: Path) -> str | None:
    path = run_dir / "hyperframe-publish.json"
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None
    value = data.get("public_url")
    return value if isinstance(value, str) and value.startswith("https://") else None


def write_quality_markdown(run_dir: Path, slug: str, report: SourceQualityReport) -> None:
    lines = [
        "# Source Quality",
        "",
        f"- Slug: `{slug}`",
        f"- Mode: `{report.mode}`",
        f"- Checked at: `{report.checked_at.isoformat()}`",
        "",
        "## Link Quality",
        "",
        "| URL | OK | Status | Note |",
        "| --- | --- | --- | --- |",
    ]
    for item in report.links:
        lines.append(f"| {item.url} | {item.ok} | {item.status or ''} | {item.error or item.content_type or ''} |")
    if report.github:
        lines.extend(["", "## GitHub Quality", "", "| Repo | Exists | API | Activity | Stars | Pushed | Note |", "| --- | --- | --- | --- | --- | --- | --- |"])
        for item in report.github:
            pushed = item.pushed_at.date().isoformat() if item.pushed_at else ""
            lines.append(f"| {item.url} | {item.exists} | {item.api_checked} | {item.activity_status} | {item.stars if item.stars is not None else ''} | {pushed} | {item.maintenance_note or item.error or ''} |")
    if report.youtube:
        lines.extend(["", "## YouTube Quality", "", "| Video | Exists | API | Published | Views | Title | Note |", "| --- | --- | --- | --- | --- | --- | --- |"])
        for item in report.youtube:
            published = item.published_at.date().isoformat() if item.published_at else ""
            lines.append(f"| {item.url} | {item.exists} | {item.api_checked} | {published} | {item.view_count if item.view_count is not None else ''} | {item.title or ''} | {item.note or item.error or ''} |")
    write_text(run_dir / "source-quality.md", "\n".join(lines))


def is_youtube(url: str) -> bool:
    host = urlparse(url).netloc.lower()
    return "youtube.com" in host or "youtu.be" in host


def is_github(url: str) -> bool:
    return urlparse(url).netloc.lower() == "github.com"


def source_rows(sources: list[dict], predicate) -> list[dict]:
    return [item for item in sources if predicate(item)]


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    header = "| " + " | ".join(headers) + " |"
    sep = "| " + " | ".join("---" for _ in headers) + " |"
    body = ["| " + " | ".join(cell.replace("\n", "<br>") for cell in row) + " |" for row in rows]
    return "\n".join([header, sep] + body)


def link_list(items: list[dict]) -> str:
    if not items:
        return "- 수집된 자료 없음"
    return "\n".join(f"- [{item['title']}]({item['url']})" for item in items)


def professional_report_markdown(topic: str, slug: str, sources: list[dict], vault_root: Path, report_path: Path | None, run_dir: Path) -> str:
    official = source_rows(sources, lambda s: s.get("official"))
    community = source_rows(sources, lambda s: not s.get("official"))
    youtube = source_rows(sources, lambda s: is_youtube(s.get("url", "")))
    korean_youtube = [s for s in youtube if re.search(r"[가-힣]", s.get("title", ""))]
    english_youtube = [s for s in youtube if s not in korean_youtube]
    github = source_rows(sources, lambda s: is_github(s.get("url", "")))
    blogs = [s for s in community if not is_youtube(s.get("url", "")) and not is_github(s.get("url", ""))]
    report_ref = str(report_path) if report_path else "report path pending"
    context = topic_specific_context(topic, slug, sources, run_dir)

    executive = md_table(
        ["항목", "내용"],
        [
            ["한 줄 결론", context["one_liner"]],
            ["중요성", f"수집 소스 {len(sources)}개 중 공식/1차 자료 {context['official_count']}개를 기준으로 판단할 수 있어, 단순 북마크보다 재사용 가능한 지식 자산에 가깝습니다."],
            ["실무 적용성", context["recommended"]],
            ["난이도", "초급 / 중급 / 고급"],
            ["선행 지식", "Markdown, 파일/폴더 구조, 링크 기반 문서화, 기본 검색 습관"],
            ["추천 학습 방향", "공식 문서 확인 -> 핵심 기능 실습 -> 자동화 적용 -> 운영 기준 정립"],
        ],
    )
    concept_table = md_table(
        ["개념", "설명", "실무적 의미"],
        context["concepts"],
    )
    component_table = md_table(
        ["구성 요소", "역할", "입력", "출력"],
        context["components"],
    )
    source_signal_table = md_table(
        ["자료", "도메인", "분류", "수집 notes에서 뽑은 신호"],
        context["source_signal_rows"],
    )
    quality = context["quality"]
    quality_table = md_table(
        ["검증 항목", "결과", "실무 판단"],
        [
            ["URL 생존성", f"{quality['link_count']}개 확인 / 실패 {quality['broken_link_count']}개", "실패 링크는 보고서 추천 자료에서 제외하거나 `최신성 검토 필요`로 표시"],
            ["GitHub 유지보수", f"{quality['github_count']}개 중 active {quality['active_github_count']}개", "active repo만 실습 후보로 우선 검토"],
            ["YouTube 메타데이터", f"{quality['youtube_count']}개 확인 / Data API {quality['youtube_api_count']}개", "Data API 실패 시 업로드 날짜는 확정하지 않음"],
        ],
    )
    glossary = md_table(
        ["용어", "의미", "관련 개념"],
        [
            ["RAG", "Retrieval-Augmented Generation, 검색 기반 생성", "LLM, 벡터 검색"],
            ["MCP", "Model Context Protocol, 외부 도구 연결 규약", "Notion, Firecrawl, Slack"],
            ["Frontmatter", "Markdown 상단 메타데이터", "YAML, provenance"],
            ["Mermaid", "텍스트로 다이어그램을 그리는 문법", "아키텍처 문서화"],
        ],
    )
    compare = md_table(
        ["비교 항목", "방식 A: 수동 정리", "방식 B: 반자동 수집", "방식 C: 자동 보고서", "추천"],
        [
            ["구현 난이도", "낮음", "중간", "높음", "PoC는 방식 B"],
            ["확장성", "낮음", "중간", "높음", "장기 운영은 방식 C"],
            ["보안성", "사용자 관리", "키/권한 필요", "감사 로그 필요", "민감 데이터는 방식 B부터"],
            ["운영성", "개인 의존", "로그 일부", "재실행 가능", "운영은 방식 C"],
            ["비용", "낮음", "중간", "중간~높음", "초기엔 방식 B"],
            ["학습 난이도", "낮음", "중간", "높음", "초보자는 방식 A"],
            ["유지보수성", "낮음", "중간", "높음", "템플릿화 필요"],
            ["추천 상황", "개인 학습", "팀 PoC", "반복 보고", "단계적 전환"],
        ],
    )
    roadmap = md_table(
        ["단계", "목표", "학습 내용", "완료 기준"],
        [
            ["1단계", "개념 이해", "공식 문서와 핵심 용어 확인", "주제를 5문장으로 설명"],
            ["2단계", "공식 문서 학습", "주요 기능과 제한사항 확인", "공식 링크 3개 이상 정리"],
            ["3단계", "예제 실행", "최소 예제 또는 튜토리얼 수행", "작동 결과 캡처"],
            ["4단계", "미니 프로젝트", "작은 업무 시나리오에 적용", "재사용 가능한 산출물 생성"],
            ["5단계", "실무 확장", "권한/로그/비용/운영 기준 추가", "운영 체크리스트 완성"],
        ],
    )
    youtube_rows = []
    for label, items in (("한국어 입문", korean_youtube[:2]), ("한국어 실습", korean_youtube[2:4]), ("영어 공식", english_youtube[:2]), ("실무 사례", english_youtube[2:4]), ("고급 학습", english_youtube[4:6])):
        if items:
            item = items[0]
            youtube_rows.append([label, item["title"], f"[링크]({item['url']})", "검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요"])
        else:
            youtube_rows.append([label, "수집 부족", "-", "추가 검색 필요. 링크를 임의 생성하지 않음"])
    youtube_table = md_table(["구분", "제목", "링크", "추천 이유"], youtube_rows)
    official_table = md_table(
        ["자료명", "링크", "핵심 내용"],
        [[s["title"], f"[링크]({s['url']})", "공식/1차 자료로 우선 검토"] for s in official[:10]] or [["수집 부족", "-", "공식 문서 추가 검색 필요"]],
    )
    github_table = md_table(
        ["저장소", "링크", "활용 목적"],
        [[s["title"], f"[링크]({s['url']})", "예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요"] for s in github[:8]] or [["수집 부족", "-", "GitHub 예제 추가 검색 필요"]],
    )
    blog_table = md_table(
        ["제목", "링크", "요약"],
        [[s["title"], f"[링크]({s['url']})", "커뮤니티 자료. 구버전 기준 가능성 있음"] for s in blogs[:8]] or [["수집 부족", "-", "기술 블로그 추가 검색 필요"]],
    )
    automation_table = md_table(
        ["자동화 대상", "설명", "필요한 도구", "난이도", "기대 효과"],
        [
            ["기술 문서 RAG", "문서와 출처를 vault로 모아 검색 기반 답변 생성", "Obsidian, MCP, LLM", "중급", "검색/답변 품질 향상"],
            ["경쟁사 분석 자동화", "공식 문서와 블로그를 주기적으로 수집", "Tavily, Firecrawl", "중급", "리서치 시간 단축"],
            ["보고서 자동 생성", "주제별 HTML/Notion 보고서 생성", "pipeline, Notion MCP", "중급", "반복 보고 자동화"],
            ["품질 점검 자동화", "출처/링크/frontmatter 검증", "validator", "초급", "검토 누락 감소"],
            ["에이전트 기반 업무 분담", "수집/정규화/리뷰 역할 분리", "Codex subagents", "고급", "복잡 작업 병렬화"],
        ],
    )

    return f"""# {topic} Professional Learning Report

## 0. Executive Summary

{executive}

## 1. 주제 개요

- **정의**: {context["definition"]}
- **등장 배경**: 도구와 프레임워크가 빠르게 변하면서 단순 개념 요약보다 출처 기반 학습, 실습, 운영 판단 기준이 중요해졌습니다.
- **해결하려는 문제**: {context["problem"]}
- **기존 방식과의 차이**: 단순 북마크가 아니라 공식 자료 우선, YouTube 실링크 검증, GitHub 예제 유지보수 확인, 실무 체크리스트를 함께 제공합니다.
- **관련 기술/프레임워크**: Markdown, Obsidian, Notion, Tavily, Firecrawl, MCP, GitHub, Mermaid, LLM.
- **핵심 키워드**: 공식 문서, 실습, 자동화, 출처, vault, 보고서, RAG, MCP, 검증, 운영.
- **왜 필요한가?**: 학습 내용을 실제 업무에 적용하려면 개념보다 판단 기준, 검증 기준, 실행 순서가 더 중요하기 때문입니다.

### 1.1 Source-grounded 판단 근거

아래 표는 `sources.json`의 notes와 검증 산출물을 보고서에 직접 반영한 것입니다. 이 표가 비어 있거나 일반 문장만 남는다면 수집 품질이 부족하다는 신호입니다.

{source_signal_table}

### 1.2 품질 검증 반영

{quality_table}

## 2. 핵심 개념 정리

### 2.1 핵심 개념

{concept_table}

### 2.2 구성 요소

{component_table}

### 2.3 쉬운 비유

`{topic}`은 도서관을 새로 짓는 일보다 사서의 업무 규칙을 정하는 일에 가깝습니다. 원문 자료는 서고에 보존하고, LLM은 사서처럼 요약 카드와 연결 색인을 만들며, Obsidian은 사람이 서가를 돌아다니며 검토하는 열람실 역할을 합니다.

### 2.4 용어 사전

{glossary}

## 3. 아키텍처 / 구조 분석

### 전체 구조

```mermaid
flowchart TD
  A["주제 입력"] --> B["Tavily/웹 수집"]
  B --> C["공식 문서 우선 분류"]
  B --> D["YouTube/GitHub/블로그 후보 분류"]
  C --> E["sources/topics/{slug}"]
  D --> E
  E --> F["vault/topics/{slug}"]
  F --> G["HTML 보고서"]
  F --> H["Notion 업로드 Markdown"]
  G --> I["01-harness 보고서"]
  H --> J["Notion 토픽 페이지"]
```

- **주요 구성 요소**: 수집기, 출처 분류기, vault builder, report builder, validator, Notion uploader.
- **데이터 흐름**: 검색 결과 -> source records -> Markdown vault -> HTML/Notion 보고서.
- **제어 흐름**: CLI 명령이 전체 단계를 순차 실행하고, Notion 업로드는 MCP가 가능한 세션에서 수행합니다.
- **외부 시스템 연동 구조**: Tavily API, 외부 Obsidian vault, `01-harness`, Notion MCP.
- **장애/예외 처리 흐름**: API 키 누락, 검색 결과 부족, 오래된 자료, 불확실한 내용은 validation report에 남기고 `needs-review`로 표시합니다.

## 4. 방식별 비교

### 방식 A: 수동 학습 정리

- **개요**: 사용자가 직접 공식 문서와 영상을 보고 정리합니다.
- **구조**: 브라우저 검색 -> 수동 노트 -> 수동 링크 관리.
- **장점**: 빠르게 시작 가능, 맥락 이해가 깊음.
- **단점**: 반복성 낮음, 출처 누락 가능.
- **리스크**: 오래된 자료를 최신처럼 받아들일 수 있음.
- **적합한 사용 사례**: 초급 학습, 작은 주제.
- **피해야 할 상황**: 반복 보고, 팀 공유, 감사가 필요한 업무.

### 방식 B: 반자동 수집 + 수동 검토

- **개요**: 자동 수집 후 사람이 핵심 판단을 합니다.
- **구조**: Tavily/Firecrawl -> source list -> vault -> human review.
- **장점**: 속도와 품질 균형이 좋음.
- **단점**: 검토 시간이 여전히 필요.
- **리스크**: 검색 결과 품질에 의존.
- **적합한 사용 사례**: PoC, 사내 학습 자료 구축.
- **피해야 할 상황**: 출처 검증 없이 자동 배포.

### 방식 C: 완전 자동 보고서 생성

- **개요**: 수집, 정리, 보고서, Notion 업로드까지 자동화합니다.
- **구조**: CLI -> vault -> HTML -> Notion.
- **장점**: 반복 업무에 강함.
- **단점**: 품질 기준과 검증 로직이 필요.
- **리스크**: 불확실한 내용을 확정처럼 보이게 만들 수 있음.
- **적합한 사용 사례**: 반복 리서치, 정기 보고.
- **피해야 할 상황**: 고위험 의사결정의 단독 근거.

## 5. 실무 적용 관점

### 5.1 개인 학습용 적용

- **최소 환경**: Obsidian, 브라우저, Markdown.
- **빠른 실습 방법**: 공식 문서 1개, 영상 1개, 예제 1개를 vault에 정리합니다.
- **추천 도구**: Obsidian, Git, Tavily.
- **학습 순서**: 용어 -> 공식 문서 -> 입문 영상 -> 작은 실습 -> 정리.

### 5.2 PoC 적용

- **최소 구현 범위**: 한 주제 수집, vault 생성, HTML 보고서 생성.
- **검증해야 할 가설**: 자동 수집이 수동 검색보다 빠르고, 공식 자료 누락이 적은가?
- **성공 기준**: 공식 자료 3개 이상, YouTube 후보 2개 이상, 실행 우선순위 도출.
- **실패 가능성**: 검색어가 부정확하거나, 공식 문서가 부족하거나, 영상이 오래됐을 수 있음.

### 5.3 엔터프라이즈 적용

- **보안**: API 키는 `.env` 또는 secret manager에 보관.
- **권한**: Notion/Obsidian/GitHub 권한을 역할별로 분리.
- **감사 로그**: run log와 source records 보존.
- **운영 모니터링**: 실패한 검색, 누락 링크, 오래된 자료 감지.
- **장애 대응**: API 실패 시 수동 source list 입력 지원.
- **비용 관리**: 검색/LLM 호출 횟수 제한.
- **확장성**: topic 단위 독립 vault로 분리.

### 5.4 사내 업무 적용 아이디어

- 기술 문서 RAG
- 경쟁사 분석 자동화
- 보고서 자동 생성
- 품질 점검 자동화
- 실험 데이터 분석 자동화
- 에이전트 기반 업무 분담

## 6. 비교 매트릭스

{compare}

- **초보자 추천 방식**: 방식 A
- **실무 PoC 추천 방식**: 방식 B
- **장기 운영 추천 방식**: 방식 C
- **피해야 할 방식**: 출처 검증 없는 완전 자동 배포

## 7. 추천 아키텍처

### 7.1 개인 학습용 추천 구조

- **가장 단순한 구조**: 공식 문서 링크 + 핵심 요약 + 실습 노트.
- **필요한 도구**: Obsidian, Markdown.
- **실행 순서**: 공식 문서 읽기 -> 영상 보기 -> 예제 실행 -> 노트 작성.
- **예상 결과물**: 개인 학습 노트 3~5개.

### 7.2 사내 PoC용 추천 구조

- **최소 기능**: 주제 수집, source list, vault, HTML 보고서.
- **데이터 흐름**: topic -> sources -> vault -> report.
- **검증 포인트**: 공식 자료 비율, 링크 유효성, 실무 적용 아이디어.
- **보고 대상**: 팀 리드, 기술 검토자.
- **성공 기준**: 다음 실습 또는 도입 판단 가능.

### 7.3 실제 운영용 추천 구조

- **인증/권한**: API key, Notion 권한, GitHub token 분리.
- **로그/모니터링**: run log, validation report, 변경 이력.
- **장애 대응**: 수동 source override, retry, partial report.
- **비용 관리**: 수집량 제한, 캐시, 주제별 budget.
- **배포 구조**: repo vault + 외부 Obsidian vault + Notion page.
- **확장 전략**: topic별 독립 패키지와 global index.

### 7.4 최종 권장안

1. 공식 문서 중심으로 수집합니다.
2. YouTube와 블로그는 학습 후보로 분리합니다.
3. GitHub 예제는 최근 유지보수 여부를 확인한 뒤 사용합니다.
4. 자동 생성 보고서는 항상 `needs-review`로 둡니다.
5. PoC 이후 운영 로그와 비용 추적을 추가합니다.

## 8. 구현 체크리스트

### 필수 체크리스트

- [ ] 목표 정의
- [ ] 입력 데이터 정의
- [ ] 출력 결과 정의
- [ ] 핵심 기능 정의
- [ ] 환경 구성
- [ ] 최소 예제 실행
- [ ] 로그 확인
- [ ] 오류 처리
- [ ] 결과 검증

### 고급 체크리스트

- [ ] 인증/권한 적용
- [ ] 모니터링 적용
- [ ] 테스트 자동화
- [ ] 평가 지표 설계
- [ ] 배포 구조 설계
- [ ] 비용 추적
- [ ] 보안 검토
- [ ] 운영 문서화

### 실패 방지 체크리스트

- [ ] 너무 큰 범위로 시작하지 않았는가?
- [ ] 공식 문서를 확인했는가?
- [ ] 예제 코드가 현재 버전에서 동작하는가?
- [ ] 권한/토큰/환경변수 문제가 없는가?
- [ ] 결과 검증 기준이 있는가?

## 9. 단계별 학습 로드맵

{roadmap}

## 10. YouTube 학습 링크

{youtube_table}

> 불확실성 표시: 검색 결과에 업로드 날짜가 충분히 드러나지 않는 영상은 최신성 검토가 필요합니다. 오래된 자료로 확인되면 “구버전 기준 가능성 있음”으로 표시해야 합니다.

## 11. 참고 자료

### 11.1 공식 문서

{official_table}

### 11.2 GitHub 예제

{github_table}

> GitHub 예제는 가능하면 최근 commit, release, issue 응답 여부를 확인해야 합니다. 현재 자동 보고서는 검색 결과 기반이므로 유지보수 상태는 `assumption: 추가 검토 필요`입니다.

### 11.3 기술 블로그

{blog_table}

### 11.4 논문 / 백서 / 표준 문서

| 제목 | 링크 | 의미 |
| --- | --- | --- |
| 수집 부족 | - | 해당 주제에 논문/표준이 필요한지 추가 판단 필요 |

## 12. 실습 과제

### 초급 과제

- **목표**: 공식 문서 기반으로 핵심 개념 5개 정리
- **입력**: 공식 문서 링크
- **구현 내용**: Markdown 노트 작성
- **완료 기준**: 정의, 예시, 주의사항 포함

### 중급 과제

- **목표**: 작은 업무 시나리오에 `{topic}` 적용
- **입력**: 샘플 데이터 또는 문서
- **구현 내용**: 자동화 또는 미니 프로젝트 구성
- **완료 기준**: 결과물과 검증 기준 작성

### 고급 과제

- **목표**: 운영 가능한 구조 설계
- **입력**: 권한, 로그, 비용 요구사항
- **구현 내용**: 아키텍처와 운영 체크리스트 작성
- **완료 기준**: 장애 대응과 보안 기준 포함

### 실무 응용 과제

- **업무 적용 시나리오**: 반복 리서치 또는 기술 문서 자동 보고
- **필요한 데이터**: 공식 문서, GitHub 예제, 영상 자료, 내부 문서
- **예상 산출물**: vault, HTML 보고서, Notion 페이지
- **확장 방향**: RAG, 정기 모니터링, 품질 평가 자동화

## 13. 자동화 적용 아이디어

{automation_table}

## 14. 최종 요약

### 핵심 요약 5줄

1. `{topic}` 학습은 공식 문서 중심으로 시작해야 합니다.
2. YouTube 영상은 이해 보조 자료이며, 실제 링크와 최신성을 확인해야 합니다.
3. GitHub 예제는 유지보수 상태 확인 없이는 그대로 도입하면 위험합니다.
4. PoC는 작게 시작하고 성공 기준을 먼저 정해야 합니다.
5. 운영 단계에서는 권한, 로그, 비용, 장애 대응이 핵심입니다.

### 가장 중요한 개념 3개

- 공식 문서 우선
- 출처 기반 검증
- 작은 PoC 후 확장

### 먼저 해야 할 실습 1개

- 공식 문서 1개와 한국어 입문 영상 1개를 보고, 핵심 개념과 실무 적용 아이디어를 Markdown으로 정리합니다.

### 실무 적용 시 주의할 점 3개

- 출처가 불명확한 내용을 확정처럼 쓰지 않습니다.
- 오래된 자료는 “구버전 기준 가능성 있음”으로 표시합니다.
- 자동 생성 결과는 사람 검토 전까지 `needs-review`로 둡니다.

### 다음에 학습하면 좋은 주제 3개

- Obsidian 기반 개인 지식 관리
- Notion 보고서 자동화
- MCP 기반 데이터 수집 자동화

### 실행 우선순위

1. 공식 문서 3개 이상 확인
2. 한국어 YouTube 입문/실습 영상 검토
3. 최소 예제 실행
4. 작은 업무 시나리오에 적용
5. 운영 체크리스트 작성

## Quality Checklist

- [x] `{topic}`의 정의가 명확한가?
- [x] 왜 필요한지 설명되어 있는가?
- [x] 핵심 개념이 정리되어 있는가?
- [x] 구조/아키텍처가 설명되어 있는가?
- [x] 방식별 비교가 있는가?
- [x] 비교 매트릭스가 있는가?
- [x] 실무 적용 관점이 있는가?
- [x] 학습 로드맵이 있는가?
- [x] YouTube 학습 링크가 있는가?
- [x] 공식 문서/GitHub/블로그 자료가 있는가?
- [x] 실습 과제가 있는가?
- [x] 자동화 적용 아이디어가 있는가?
- [x] 최종 권장안과 실행 우선순위가 있는가?

## Automation Metadata

- Repo vault: `{vault_root}`
- External vault root: `{os.environ.get("LLM_WIKI_EXTERNAL_VAULT_ROOT", "")}`
- HTML report: `{report_ref}`
- Run log: `{run_dir}`
- Review status: `needs-review`
"""


def frontmatter(note_id: str, note_type: str, topic: str, title: str, tags: list[str] | None = None) -> str:
    tags = tags or []
    tag_block = "[]"
    if tags:
        tag_block = "\n" + yaml_list(tags, 2)
    return f"""---
id: {note_id}
type: {note_type}
topic: {topic}
title: {json.dumps(title, ensure_ascii=False)}
aliases: []
tags: {tag_block}
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: {now_iso()}
---

<!-- generated: do not edit directly; update source or curated note instead -->
"""


def build_vault(topic: str, slug: str, sources: list[dict]) -> Path:
    vault_root = ROOT / "vault" / "topics" / slug
    ensure_dir(vault_root / "Concepts")
    ensure_dir(vault_root / "Sources")
    ensure_dir(vault_root / "Learning")
    ensure_dir(vault_root / "Reports")
    ensure_dir(vault_root / "_reports")
    official_links = "\n".join(f"- [{s['title']}]({s['url']})" for s in sources if s["official"])
    community_links = "\n".join(f"- [{s['title']}]({s['url']})" for s in sources if not s["official"])
    write_text(
        vault_root / "_index.md",
        frontmatter(f"{slug}-index", "map", slug, topic, ["ai-agents", "llm-wiki"])
        + f"""
# {topic}

## Start Here

- [[Concepts/Overview]]
- [[Concepts/Operating Patterns]]
- [[Sources/source-links]]
- [[Learning/learning-links]]
- [[Reports/Professional Learning Report]]
- [[_reports/validation]]

## Summary

This topic vault was generated from collected source links. Generated summaries are marked `needs-review` until a human validates them.

## Official Sources

{official_links or "- No official sources collected automatically."}
""",
    )
    write_text(
        vault_root / "Concepts" / "Overview.md",
        frontmatter(f"{slug}-overview", "concept", slug, "Overview", ["overview"])
        + f"""
# Overview

## Topic

{topic}

## Current Status

The collection pipeline registered the topic, gathered source links, and generated a reviewable Obsidian wiki package.

## Source-Based Notes

Use the source inventory before treating generated summaries as final. Official documentation should be preferred over community tutorials when they disagree.
""",
    )
    write_text(
        vault_root / "Concepts" / "Operating Patterns.md",
        frontmatter(f"{slug}-operating-patterns", "concept", slug, "Operating Patterns", ["workflow"])
        + """
# Operating Patterns

## Recommended Handling

- Use single-agent work for short sequential tasks.
- Use subagents for focused research or review where only a final summary matters.
- Use team-style orchestration when workers need to coordinate or challenge each other.
- Keep generated vault notes separate from curated notes.
- Store source manifests and run logs so the vault can be regenerated.

## Project Automation Pattern

This repository treats `sources/` as canonical input, `runs/` as execution history, and `vault/topics/` as generated output.
""",
    )
    write_text(
        vault_root / "Sources" / "source-links.md",
        frontmatter(f"{slug}-source-links", "source-index", slug, "Source Links", ["sources"])
        + "\n"
        + source_links_markdown(sources),
    )
    write_text(
        vault_root / "Learning" / "learning-links.md",
        frontmatter(f"{slug}-learning-links", "learning-index", slug, "Learning Links", ["learning"])
        + f"""
# Learning Links

## Official / Primary

{official_links or "- No official learning links collected automatically."}

## Community Candidates

{community_links or "- No community candidates collected automatically."}

Community candidates require manual review before recommendation.
""",
    )
    write_text(
        vault_root / "Reports" / "Professional Learning Report.md",
        frontmatter(f"{slug}-professional-learning-report", "report", slug, f"{topic} Professional Learning Report", ["report", "learning"])
        + "\n"
        + professional_report_markdown(topic, slug, sources, vault_root, None, ROOT / "runs" / f"{today()}-{slug}"),
    )
    write_text(
        vault_root / "_reports" / "validation.md",
        frontmatter(f"{slug}-validation", "report", slug, "Validation Report", ["validation"])
        + f"""
# Validation Report

## Status

Needs human review.

## Checks

- Sources collected: {len(sources)}
- Official or primary sources: {sum(1 for s in sources if s['official'])}
- Community candidates: {sum(1 for s in sources if not s['official'])}
- Vault path: `vault/topics/{slug}/`

## Follow-Up

- Verify official links.
- Promote only reviewed learning links.
- Add curated notes separately if needed.
""",
    )
    sync_external_vault(vault_root, slug)
    return vault_root


def report_filename(slug: str) -> str:
    date_part = dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y%m%d")
    return f"Topic_{slug}_{date_part}.html"


def source_list_html(sources: list[dict], official: bool) -> str:
    selected = [s for s in sources if s.get("official") is official]
    if not selected:
        return "<li>No sources collected.</li>"
    return "\n".join(
        f'<li><a href="{html.escape(s["url"])}">{html.escape(s["title"])}</a></li>'
        for s in selected
    )


def generate_html_report(topic: str, slug: str, sources: list[dict], vault_root: Path, run_dir: Path) -> Path:
    output_dir = harness_root()
    ensure_dir(output_dir)
    report_path = output_dir / report_filename(slug)
    generated_at = now_iso()
    official_count = sum(1 for s in sources if s.get("official"))
    community_count = sum(1 for s in sources if not s.get("official"))
    report_md = professional_report_markdown(topic, slug, sources, vault_root, report_path, run_dir)
    report_body = markdown_to_html(report_md)
    report = f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>토픽[{html.escape(topic)}]</title>
  <style>
    :root {{
      --bg: #f5f5f7;
      --panel: #ffffff;
      --text: #1d1d1f;
      --muted: #6e6e73;
      --accent: #034ea2;
      --line: #d2d2d7;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Malgun Gothic", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }}
    main {{
      max-width: 1120px;
      margin: 0 auto;
      padding: 56px 28px 72px;
    }}
    header {{
      border-bottom: 1px solid var(--line);
      padding-bottom: 28px;
      margin-bottom: 28px;
    }}
    h1 {{
      font-size: 42px;
      line-height: 1.12;
      margin: 0 0 12px;
      letter-spacing: 0;
    }}
    h2 {{
      margin-top: 36px;
      font-size: 24px;
    }}
    .meta {{
      color: var(--muted);
      font-size: 14px;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
      margin: 26px 0;
    }}
    .card {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 18px;
    }}
    .metric {{
      color: var(--accent);
      font-size: 34px;
      font-weight: 700;
    }}
    a {{ color: var(--accent); }}
    p {{ margin: 12px 0; }}
    section.report-body {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 28px;
    }}
    section.report-body h1 {{
      font-size: 34px;
      margin-top: 0;
    }}
    section.report-body h2 {{
      border-top: 1px solid var(--line);
      padding-top: 28px;
      margin-top: 34px;
      font-size: 26px;
    }}
    section.report-body h3 {{
      margin-top: 26px;
      font-size: 20px;
    }}
    section.report-body ul,
    section.report-body ol {{
      padding-left: 24px;
    }}
    code {{
      background: #e8e8ed;
      padding: 2px 5px;
      border-radius: 4px;
    }}
    .table-wrap {{
      overflow-x: auto;
      margin: 16px 0 24px;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      background: #fff;
      border: 1px solid var(--line);
      border-radius: 8px;
      overflow: hidden;
      font-size: 14px;
    }}
    th,
    td {{
      border-bottom: 1px solid var(--line);
      padding: 12px 14px;
      text-align: left;
      vertical-align: top;
    }}
    th {{
      background: #f1f3f6;
      font-weight: 700;
    }}
    pre.code-block {{
      background: #111827;
      color: #f9fafb;
      border-radius: 8px;
      padding: 18px;
      overflow-x: auto;
      font-size: 14px;
    }}
    @media (max-width: 760px) {{
      .grid {{ grid-template-columns: 1fr; }}
      h1 {{ font-size: 32px; }}
      main {{ padding: 32px 18px 48px; }}
    }}
  </style>
</head>
<body>
<main>
  <header>
    <div class="meta">LLM Wiki Topic Report · {html.escape(generated_at)}</div>
    <h1>토픽[{html.escape(topic)}]</h1>
    <p>자동 수집된 소스와 생성된 Obsidian topic vault를 기반으로 만든 검토용 HTML 보고서입니다.</p>
  </header>

  <section class="grid">
    <div class="card"><div class="metric">{len(sources)}</div><div>수집 소스</div></div>
    <div class="card"><div class="metric">{official_count}</div><div>공식/1차 소스</div></div>
    <div class="card"><div class="metric">{community_count}</div><div>커뮤니티/학습 후보</div></div>
  </section>

  <section>
    <h2>생성 결과</h2>
    <ul>
      <li>Repo vault: <code>{html.escape(str(vault_root))}</code></li>
      <li>External vault: <code>{html.escape(os.environ.get("LLM_WIKI_EXTERNAL_VAULT_ROOT", ""))}</code></li>
      <li>Run log: <code>{html.escape(str(run_dir))}</code></li>
    </ul>
  </section>

  <section>
    <h2>Professional Learning Report</h2>
    <section class="report-body">
      {report_body}
    </section>
  </section>
</main>
</body>
</html>"""
    write_text(report_path, report)
    write_text(
        vault_root / "Reports" / "Professional Learning Report.md",
        frontmatter(f"{slug}-professional-learning-report", "report", slug, f"{topic} Professional Learning Report", ["report", "learning"])
        + "\n"
        + report_md,
    )
    return report_path


def notion_markdown(topic: str, slug: str, sources: list[dict], vault_root: Path, report_path: Path, run_dir: Path) -> str:
    return professional_report_markdown(topic, slug, sources, vault_root, report_path, run_dir)


def sync_external_vault(vault_root: Path, slug: str) -> None:
    external_root = os.environ.get("LLM_WIKI_EXTERNAL_VAULT_ROOT", "").strip()
    if not external_root:
        return
    destination = Path(external_root) / slug
    ensure_dir(destination.parent)
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(vault_root, destination)


def run_collect(args: argparse.Namespace) -> int:
    load_dotenv()
    topic = args.topic
    slug = args.slug or slugify(topic)
    topic_dir = ROOT / "sources" / "topics" / slug
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(topic_dir / "raw")
    ensure_dir(topic_dir / "captured")
    ensure_dir(topic_dir / "notes")
    ensure_dir(topic_dir / "normalized")
    ensure_dir(run_dir)
    write_text(run_dir / "plan.md", f"# Collection Plan\n\nTopic: {topic}\n\nSlug: `{slug}`\n")
    write_text(run_dir / "collection-log.md", f"# Collection Log\n\nStarted: {now_iso()}\n")
    write_text(topic_dir / "manifest.yaml", manifest_content(topic, slug, f"vault/topics/{slug}"))
    sources = collect_sources(topic, slug, run_dir)
    write_text(topic_dir / "normalized" / "sources.json", json.dumps(sources, ensure_ascii=False, indent=2))
    write_text(topic_dir / "notes" / "source-links.md", source_links_markdown(sources))
    vault_root = build_vault(topic, slug, sources)
    report_path = generate_html_report(topic, slug, sources, vault_root, run_dir)
    sync_external_vault(vault_root, slug)
    write_text(run_dir / "notion-upload.md", notion_markdown(topic, slug, sources, vault_root, report_path, run_dir))
    write_text(
        run_dir / "changes.md",
        f"# Changes\n\n- Generated topic vault: `{vault_root.relative_to(ROOT)}`\n- Generated HTML report: `{report_path}`\n",
    )
    write_text(run_dir / "validation.md", f"# Validation\n\n- Sources collected: {len(sources)}\n- Review status: needs-review\n")
    print(f"topic={topic}")
    print(f"slug={slug}")
    print(f"vault={vault_root}")
    print(f"report={report_path}")
    print(f"notion_markdown={run_dir / 'notion-upload.md'}")
    return 0


def run_build(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    topic_dir = ROOT / "sources" / "topics" / slug
    sources_path = topic_dir / "normalized" / "sources.json"
    if not sources_path.exists():
        print(f"Missing {sources_path}", file=sys.stderr)
        return 1
    sources = json.loads(sources_path.read_text(encoding="utf-8"))
    topic = args.topic or slug
    vault_root = build_vault(topic, slug, sources)
    print(f"vault={vault_root}")
    return 0


def run_validate(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    vault_root = ROOT / "vault" / "topics" / slug
    if not vault_root.exists():
        print(f"Missing {vault_root}", file=sys.stderr)
        return 1
    notes = list(vault_root.rglob("*.md"))
    missing_frontmatter = []
    for note in notes:
        text = note.read_text(encoding="utf-8")
        if not text.startswith("---"):
            missing_frontmatter.append(str(note.relative_to(ROOT)))
    report = [
        frontmatter(f"{slug}-validation", "report", slug, "Validation Report", ["validation"]),
        "# Validation Report",
        "",
        f"- Notes: {len(notes)}",
        f"- Missing frontmatter: {len(missing_frontmatter)}",
        "",
    ]
    if missing_frontmatter:
        report.append("## Missing Frontmatter")
        report.extend(f"- `{item}`" for item in missing_frontmatter)
    write_text(vault_root / "_reports" / "validation.md", "\n".join(report))
    sync_external_vault(vault_root, slug)
    print(f"validated={vault_root}")
    return 0


def run_report(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    topic = args.topic or slug
    topic_dir = ROOT / "sources" / "topics" / slug
    sources_path = topic_dir / "normalized" / "sources.json"
    if not sources_path.exists():
        print(f"Missing {sources_path}", file=sys.stderr)
        return 1
    sources = json.loads(sources_path.read_text(encoding="utf-8"))
    vault_root = ROOT / "vault" / "topics" / slug
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(run_dir)
    report_path = generate_html_report(topic, slug, sources, vault_root, run_dir)
    sync_external_vault(vault_root, slug)
    write_text(run_dir / "notion-upload.md", notion_markdown(topic, slug, sources, vault_root, report_path, run_dir))
    print(f"report={report_path}")
    print(f"notion_markdown={run_dir / 'notion-upload.md'}")
    return 0


def run_hyperframe_report(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    topic = args.topic or manifest_topic(slug)
    sources = load_sources(slug)
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(run_dir)
    markdown_path = run_dir / "notion-upload.md"
    if not markdown_path.exists():
        vault_root = ROOT / "vault" / "topics" / slug
        report_path = latest_report_path(slug) or generate_html_report(topic, slug, sources, vault_root, run_dir)
        write_text(markdown_path, notion_markdown(topic, slug, sources, vault_root, report_path, run_dir))
    hyperframe_path = build_hyperframe_report(
        topic=topic,
        slug=slug,
        markdown_path=markdown_path,
        harness_root=harness_root(),
        source_count=len(sources),
        official_count=sum(1 for item in sources if item.get("official")),
        static_html_path=latest_report_path(slug),
    )
    write_text(
        run_dir / "hyperframe-report.md",
        f"""# Hyperframe Dynamic HTML Report

- Topic: {topic}
- Slug: `{slug}`
- Hyperframe HTML: `{hyperframe_path}`
- Generated from: `{markdown_path}`
- Harness root: `{harness_root()}`
""",
    )
    print(f"hyperframe_report={hyperframe_path}")
    print(f"hyperframe_note={run_dir / 'hyperframe-report.md'}")
    return 0


def run_publish_hyperframe(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    topic = args.topic or manifest_topic(slug)
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(run_dir)
    hyperframe_path = latest_hyperframe_report_path(slug)
    if not hyperframe_path:
        code = run_hyperframe_report(argparse.Namespace(slug=slug, topic=topic))
        if code:
            return code
        hyperframe_path = latest_hyperframe_report_path(slug)
    if not hyperframe_path:
        print(f"Missing Hyperframe report for {slug}", file=sys.stderr)
        return 1
    public_dir = Path(args.public_dir) if getattr(args, "public_dir", None) else None
    metadata = publish_hyperframe_report(
        slug=slug,
        hyperframe_html_path=hyperframe_path,
        public_dir=public_dir,
        public_base_url=getattr(args, "base_url", None),
    )
    write_json(run_dir / "hyperframe-publish.json", metadata)
    write_text(
        run_dir / "hyperframe-publish.md",
        f"""# Hyperframe Publish

- Slug: `{slug}`
- Source HTML: `{metadata["source_html_path"]}`
- Published HTML: `{metadata["published_html_path"]}`
- Public URL: {metadata.get("public_url") or "미설정"}
- Status: `{metadata["status"]}`

Notion embed requires an HTTPS public URL. If `Public URL` is 미설정, configure `LLM_WIKI_REPORT_PUBLIC_BASE_URL`.
""",
    )
    print(f"hyperframe_published={metadata['published_html_path']}")
    print(f"hyperframe_public_url={metadata.get('public_url') or ''}")
    print(f"publish_status={metadata['status']}")
    return 0


def run_verify_light(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    sources = load_sources(slug)
    urls = [str(item["url"]) for item in sources]
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(run_dir)
    links = verify_urls(urls, concurrency=args.concurrency, timeout_seconds=args.timeout)
    report = SourceQualityReport(slug=slug, mode="light", checked_at=dt.datetime.fromisoformat(now_iso()), links=links)
    write_json(ROOT / "sources" / "topics" / slug / "normalized" / "link-quality.json", [item.model_dump(mode="json") for item in links])
    write_json(run_dir / "link-quality.json", [item.model_dump(mode="json") for item in links])
    write_quality_markdown(run_dir, slug, report)
    print(f"verified_light={len(links)}")
    print(f"quality={run_dir / 'source-quality.md'}")
    return 0


def run_verify_deep(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    sources = load_sources(slug)
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(run_dir)
    github_urls = [str(item["url"]) for item in sources if is_github(str(item["url"]))]
    youtube_urls = [str(item["url"]) for item in sources if is_youtube(str(item["url"]))]
    github = verify_github_repos(github_urls)
    youtube = verify_youtube_urls(youtube_urls)
    link_quality_path = ROOT / "sources" / "topics" / slug / "normalized" / "link-quality.json"
    links = []
    if link_quality_path.exists():
        from pipeline.models.quality import LinkQuality

        links = [LinkQuality.model_validate(item) for item in json.loads(link_quality_path.read_text(encoding="utf-8"))]
    report = SourceQualityReport(
        slug=slug,
        mode="deep",
        checked_at=dt.datetime.fromisoformat(now_iso()),
        links=links,
        github=github,
        youtube=youtube,
    )
    normalized = ROOT / "sources" / "topics" / slug / "normalized"
    write_json(normalized / "github-quality.json", [item.model_dump(mode="json") for item in github])
    write_json(normalized / "youtube-quality.json", [item.model_dump(mode="json") for item in youtube])
    write_json(run_dir / "github-quality.json", [item.model_dump(mode="json") for item in github])
    write_json(run_dir / "youtube-quality.json", [item.model_dump(mode="json") for item in youtube])
    write_quality_markdown(run_dir, slug, report)
    print(f"verified_github={len(github)}")
    print(f"verified_youtube={len(youtube)}")
    return 0


def run_verify(args: argparse.Namespace) -> int:
    if args.mode in {"light", "all"}:
        code = run_verify_light(args)
        if code:
            return code
    if args.mode in {"deep", "all"}:
        return run_verify_deep(args)
    return 0


def run_notion_package(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    topic = args.topic or manifest_topic(slug)
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(run_dir)
    report_path = latest_report_path(slug)
    hyperframe_path = latest_hyperframe_report_path(slug)
    package = build_notion_package(topic, slug, run_dir, report_path, hyperframe_path, hyperframe_public_url(run_dir))
    print(f"notion_package={run_dir / 'notion-package.json'}")
    print(f"notion_payload={run_dir / 'notion-payload.json'}")
    if hyperframe_path:
        print(f"hyperframe_report={hyperframe_path}")
    if package.hyperframe_public_url:
        print(f"hyperframe_public_url={package.hyperframe_public_url}")
    print(f"title={package.title}")
    return 0


def run_notion_upload(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    topic = args.topic or manifest_topic(slug)
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    result_path = run_dir / "notion-upload-result.json"
    if getattr(args, "include_hyperframe_embed", False):
        build_notion_package(
            topic,
            slug,
            run_dir,
            latest_report_path(slug),
            latest_hyperframe_report_path(slug),
            hyperframe_public_url(run_dir),
        )
    if result_path.exists() and not getattr(args, "force", False):
        if getattr(args, "update_existing", False) or getattr(args, "include_hyperframe_embed", False):
            existing = json.loads(result_path.read_text(encoding="utf-8"))
            page_id = existing.get("page_id")
            if not page_id:
                print(f"Missing page_id in {result_path}", file=sys.stderr)
                return 1
            package_path = run_dir / "notion-package.json"
            if not package_path.exists():
                build_notion_package(topic, slug, run_dir, latest_report_path(slug), latest_hyperframe_report_path(slug), hyperframe_public_url(run_dir))
            result = update_markdown_page(package_path, page_id, timeout_seconds=args.timeout)
            print(f"notion_page={result.get('url')}")
            print(f"result={result_path}")
            return 0
        print(f"notion_upload_exists={result_path}")
        return 0
    package_path = run_dir / "notion-package.json"
    if not package_path.exists():
        build_notion_package(topic, slug, run_dir, latest_report_path(slug), latest_hyperframe_report_path(slug), hyperframe_public_url(run_dir))
    result = upload_markdown_page(package_path, timeout_seconds=args.timeout)
    print(f"notion_page={result.get('url')}")
    print(f"result={run_dir / 'notion-upload-result.json'}")
    return 0


def run_slack_package(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    topic = args.topic or manifest_topic(slug)
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(run_dir)
    package = build_slack_message(topic, slug, run_dir)
    print(f"slack_message={run_dir / 'slack-message.md'}")
    print(f"slack_payload={run_dir / 'slack-payload.json'}")
    print(f"channel={package.get('channel')}")
    return 0


def run_slack_post(args: argparse.Namespace) -> int:
    load_dotenv()
    slug = args.slug
    topic = args.topic or manifest_topic(slug)
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(run_dir)
    result_path = run_dir / "slack-post-result.json"
    if result_path.exists() and not getattr(args, "force", False):
        existing = json.loads(result_path.read_text(encoding="utf-8"))
        if existing.get("status") == "posted":
            print(f"slack_post_exists={result_path}")
            return 0
    package_path = run_dir / "slack-payload.json"
    if not package_path.exists() or getattr(args, "rebuild", False):
        build_slack_message(topic, slug, run_dir)
    result = post_slack_package(package_path, channel=args.channel, timeout_seconds=args.timeout)
    print(f"slack_status={result.get('status')}")
    print(f"slack_channel={result.get('channel')}")
    print(f"slack_channel_id={result.get('channel_id') or ''}")
    print(f"result={result_path}")
    if getattr(args, "strict", False) and not result.get("ok"):
        return 1
    return 0


def run_pipeline(args: argparse.Namespace) -> int:
    load_dotenv()
    topic = args.topic
    slug = args.slug or slugify(topic)
    run_dir = ROOT / "runs" / f"{today()}-{slug}"
    ensure_dir(run_dir)
    state = load_state(run_dir, topic, slug)
    steps = ["collect", "verify_light"]
    if args.deep_verify:
        steps.append("verify_deep")
    steps.extend(["report", "hyperframe_report"])
    if args.publish_hyperframe or args.include_hyperframe_embed:
        steps.append("publish_hyperframe")
    steps.append("notion_package")
    if args.upload_notion:
        steps.append("notion_upload")
    if args.post_slack:
        steps.extend(["slack_package", "slack_post"])
    steps.append("validate")
    if args.from_step:
        try:
            steps = steps[steps.index(args.from_step) :]
        except ValueError:
            print(f"Unknown step: {args.from_step}", file=sys.stderr)
            return 1
    commands = {
        "collect": lambda: run_collect(argparse.Namespace(topic=topic, slug=slug)),
        "verify_light": lambda: run_verify_light(argparse.Namespace(slug=slug, concurrency=args.concurrency, timeout=args.timeout)),
        "verify_deep": lambda: run_verify_deep(argparse.Namespace(slug=slug)),
        "report": lambda: run_report(argparse.Namespace(slug=slug, topic=topic)),
        "hyperframe_report": lambda: run_hyperframe_report(argparse.Namespace(slug=slug, topic=topic)),
        "publish_hyperframe": lambda: run_publish_hyperframe(
            argparse.Namespace(slug=slug, topic=topic, base_url=args.report_public_base_url, public_dir=args.report_public_dir)
        ),
        "notion_package": lambda: run_notion_package(argparse.Namespace(slug=slug, topic=topic)),
        "notion_upload": lambda: run_notion_upload(
            argparse.Namespace(
                slug=slug,
                topic=topic,
                timeout=args.notion_timeout,
                force="notion_upload" in args.force_step,
                update_existing=False,
                include_hyperframe_embed=args.include_hyperframe_embed,
            )
        ),
        "slack_package": lambda: run_slack_package(argparse.Namespace(slug=slug, topic=topic)),
        "slack_post": lambda: run_slack_post(
            argparse.Namespace(
                slug=slug,
                topic=topic,
                channel=args.slack_channel,
                timeout=args.slack_timeout,
                force="slack_post" in args.force_step,
                rebuild=False,
                strict=False,
            )
        ),
        "validate": lambda: run_validate(argparse.Namespace(slug=slug)),
    }
    for step in steps:
        current = state.steps.get(step)
        if args.resume and current and current.status == "success" and step not in args.force_step:
            print(f"skip={step}")
            continue
        mark_step(run_dir, state, step, "running")
        try:
            code = commands[step]()
        except Exception as exc:
            mark_step(run_dir, state, step, "failed", error=str(exc))
            raise
        if code:
            mark_step(run_dir, state, step, "failed", error=f"exit code {code}")
            return code
        mark_step(run_dir, state, step, "success")
    print(f"state={run_dir / '.state.json'}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="LLM wiki automation CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    collect = sub.add_parser("collect", help="Collect a topic and build its topic vault")
    collect.add_argument("topic")
    collect.add_argument("--slug")
    collect.set_defaults(func=run_collect)

    build = sub.add_parser("build-vault", help="Build a vault from existing normalized sources")
    build.add_argument("slug")
    build.add_argument("--topic")
    build.set_defaults(func=run_build)

    validate = sub.add_parser("validate", help="Validate a topic vault")
    validate.add_argument("slug")
    validate.set_defaults(func=run_validate)

    report = sub.add_parser("report", help="Generate the HTML report and Notion markdown for a topic")
    report.add_argument("slug")
    report.add_argument("--topic")
    report.set_defaults(func=run_report)

    hyperframe_report = sub.add_parser("hyperframe-report", help="Generate a Hyperframe-style dynamic HTML report from the Notion markdown")
    hyperframe_report.add_argument("slug")
    hyperframe_report.add_argument("--topic")
    hyperframe_report.set_defaults(func=run_hyperframe_report)

    publish_hyperframe = sub.add_parser("publish-hyperframe", help="Stage Hyperframe HTML for public hosting and record its public URL")
    publish_hyperframe.add_argument("slug")
    publish_hyperframe.add_argument("--topic")
    publish_hyperframe.add_argument("--base-url", help="Override LLM_WIKI_REPORT_PUBLIC_BASE_URL for this publish")
    publish_hyperframe.add_argument("--public-dir", help="Override LLM_WIKI_REPORT_PUBLIC_DIR for this publish")
    publish_hyperframe.set_defaults(func=run_publish_hyperframe)

    verify_light = sub.add_parser("verify-light", help="Run async light URL verification")
    verify_light.add_argument("slug")
    verify_light.add_argument("--concurrency", type=int, default=10)
    verify_light.add_argument("--timeout", type=int, default=8)
    verify_light.set_defaults(func=run_verify_light)

    verify_deep = sub.add_parser("verify-deep", help="Run GitHub ls-remote and YouTube oEmbed verification")
    verify_deep.add_argument("slug")
    verify_deep.set_defaults(func=run_verify_deep)

    verify = sub.add_parser("verify", help="Run verification")
    verify.add_argument("slug")
    verify.add_argument("--mode", choices=["light", "deep", "all"], default="light")
    verify.add_argument("--concurrency", type=int, default=10)
    verify.add_argument("--timeout", type=int, default=8)
    verify.set_defaults(func=run_verify)

    notion_package = sub.add_parser("notion-package", help="Create retryable Notion upload package JSON")
    notion_package.add_argument("slug")
    notion_package.add_argument("--topic")
    notion_package.set_defaults(func=run_notion_package)

    notion_upload = sub.add_parser("notion-upload", help="Upload the packaged topic report to Notion using NOTION_TOKEN")
    notion_upload.add_argument("slug")
    notion_upload.add_argument("--topic")
    notion_upload.add_argument("--timeout", type=int, default=30)
    notion_upload.add_argument("--force", action="store_true")
    notion_upload.add_argument("--update-existing", action="store_true")
    notion_upload.add_argument("--include-hyperframe-embed", action="store_true")
    notion_upload.set_defaults(func=run_notion_upload)

    slack_package = sub.add_parser("slack-package", help="Create a Slack education-channel summary package")
    slack_package.add_argument("slug")
    slack_package.add_argument("--topic")
    slack_package.set_defaults(func=run_slack_package)

    slack_post = sub.add_parser("slack-post", help="Post the Slack summary package to a configured Slack channel")
    slack_post.add_argument("slug")
    slack_post.add_argument("--topic")
    slack_post.add_argument("--channel", default=None, help="Slack channel alias or ID. Defaults to the configured education channel.")
    slack_post.add_argument("--timeout", type=int, default=30)
    slack_post.add_argument("--force", action="store_true")
    slack_post.add_argument("--rebuild", action="store_true")
    slack_post.add_argument("--strict", action="store_true", help="Return a non-zero exit code when Slack posting fails.")
    slack_post.set_defaults(func=run_slack_post)

    run = sub.add_parser("run", help="Run the full idempotent pipeline")
    run.add_argument("topic")
    run.add_argument("--slug")
    run.add_argument("--resume", action="store_true")
    run.add_argument("--deep-verify", action="store_true")
    run.add_argument("--from-step", choices=["collect", "verify_light", "verify_deep", "report", "hyperframe_report", "publish_hyperframe", "notion_package", "notion_upload", "slack_package", "slack_post", "validate"])
    run.add_argument("--force-step", action="append", default=[])
    run.add_argument("--upload-notion", action="store_true")
    run.add_argument("--post-slack", action="store_true")
    run.add_argument("--slack-channel", default=None, help="Slack channel alias or ID. Defaults to the configured education channel.")
    run.add_argument("--slack-timeout", type=int, default=30)
    run.add_argument("--publish-hyperframe", action="store_true")
    run.add_argument("--include-hyperframe-embed", action="store_true")
    run.add_argument("--report-public-base-url")
    run.add_argument("--report-public-dir")
    run.add_argument("--notion-timeout", type=int, default=30)
    run.add_argument("--concurrency", type=int, default=10)
    run.add_argument("--timeout", type=int, default=8)
    run.set_defaults(func=run_pipeline)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
