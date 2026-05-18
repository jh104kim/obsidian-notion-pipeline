from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlparse


def clean_text(value: str, limit: int = 220) -> str:
    text = re.sub(r"\s+", " ", value or "").strip()
    return text[: limit - 1] + "…" if len(text) > limit else text


def load_json(path: Path) -> list[dict]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []
    return data if isinstance(data, list) else []


def domain_name(url: str) -> str:
    return urlparse(url).netloc.lower().removeprefix("www.")


def is_llm_wiki_topic(topic: str, sources: list[dict]) -> bool:
    haystack = " ".join([topic] + [str(item.get("title", "")) + " " + str(item.get("notes", "")) for item in sources]).lower()
    return "llm wiki" in haystack or ("karpathy" in haystack and "obsidian" in haystack)


def source_signal_rows(sources: list[dict], max_rows: int = 8) -> list[list[str]]:
    ranked = sorted(
        sources,
        key=lambda item: (
            0 if item.get("official") else 1,
            0 if "karpathy" in str(item.get("url", "")).lower() else 1,
            str(item.get("source_type", "")),
        ),
    )
    rows: list[list[str]] = []
    for item in ranked[:max_rows]:
        rows.append(
            [
                item.get("title", "Untitled"),
                domain_name(str(item.get("url", ""))),
                "공식/1차" if item.get("official") else item.get("source_type", "community"),
                clean_text(item.get("notes", ""), 180) or "요약 없음",
            ]
        )
    return rows


def quality_summary(run_dir: Path) -> dict:
    github = load_json(run_dir / "github-quality.json")
    youtube = load_json(run_dir / "youtube-quality.json")
    links = load_json(run_dir / "link-quality.json")
    active_repos = [item for item in github if item.get("activity_status") == "active"]
    broken_links = [item for item in links if not item.get("ok")]
    youtube_api = [item for item in youtube if item.get("api_checked")]
    return {
        "link_count": len(links),
        "broken_link_count": len(broken_links),
        "github_count": len(github),
        "active_github_count": len(active_repos),
        "youtube_count": len(youtube),
        "youtube_api_count": len(youtube_api),
        "broken_links": broken_links[:5],
        "github": github[:8],
        "youtube": youtube[:8],
    }


def topic_specific_context(topic: str, slug: str, sources: list[dict], run_dir: Path) -> dict:
    quality = quality_summary(run_dir)
    official_count = sum(1 for item in sources if item.get("official"))
    community_count = len(sources) - official_count
    is_llm_wiki = is_llm_wiki_topic(topic, sources)
    if is_llm_wiki:
        definition = (
            "Andrej Karpathy의 LLM Wiki는 raw sources를 단순 검색 대상으로 두는 것이 아니라, "
            "LLM이 읽고 정리한 결과를 지속적인 Markdown wiki로 누적하는 지식 운영 패턴입니다. "
            "Obsidian은 사람이 탐색하는 IDE, LLM은 wiki를 수정하는 maintainer, AGENTS.md/CLAUDE.md는 운영 schema 역할을 합니다."
        )
        one_liner = "Obsidian LLM Wiki는 RAG 대체물이 아니라 raw -> wiki -> schema -> lint 루프를 갖춘 누적형 지식 컴파일 시스템으로 설계해야 합니다."
        problem = "RAG가 매 질문마다 raw chunk를 다시 조합하는 비용과 맥락 손실을 줄이고, 이미 합성된 지식을 계속 갱신하는 운영 자산으로 바꾸는 것이 핵심입니다."
        recommended = "작게 시작하되 `raw/`, `wiki/`, `schema`, `log`, `lint`를 처음부터 분리하고, 사람이 source와 review를 맡는 human-in-the-loop 구조를 추천합니다."
        concepts = [
            ["Raw sources", "불변 원본 자료 계층", "LLM 생성물이 흔들릴 때 되돌아갈 source of truth"],
            ["Wiki layer", "LLM이 생성/갱신하는 Markdown 지식 계층", "Obsidian에서 탐색하고 LLM query의 주 입력으로 사용"],
            ["Schema file", "AGENTS.md/CLAUDE.md 같은 운영 규칙", "page type, ingest/query/lint 방식을 고정해 drift를 줄임"],
            ["Ingest", "새 source를 읽고 관련 wiki page를 업데이트", "한 번의 읽기가 여러 concept/entity page에 반영됨"],
            ["Lint", "모순, stale claim, orphan link, 누락 개념 점검", "운영 신뢰도를 지키는 필수 health check"],
        ]
        components = [
            ["Obsidian Web Clipper", "웹 원문을 Markdown raw source로 저장", "웹 문서/영상 페이지", "raw/*.md"],
            ["LLM agent", "source를 읽고 wiki page를 생성/수정", "raw, schema, index", "concept/entity/synthesis pages"],
            ["Obsidian vault", "사람이 읽고 그래프로 탐색하는 wiki IDE", "Markdown wiki", "탐색/검토/연결"],
            ["Quality loop", "link, GitHub, YouTube, lint 결과 검증", "source-quality, wiki", "수정 후보와 review queue"],
        ]
    else:
        definition = f"`{topic}`은 수집한 자료를 공식 문서와 검증 가능한 학습 자료 중심으로 정리해 실무 적용 기준까지 만드는 학습/운영 단위입니다."
        one_liner = f"{topic}은 공식 자료와 검증된 예제를 먼저 보고, 작은 PoC로 판단 기준을 만든 뒤 운영화하는 방식이 안전합니다."
        problem = "흩어진 문서, 영상, 예제, 블로그를 한곳에 모아 신뢰도와 실행 우선순위를 판단하기 어렵다는 문제를 해결합니다."
        recommended = "공식 문서 우선, 커뮤니티 자료 분리, GitHub/YouTube 품질 검증 후 실무 적용을 추천합니다."
        concepts = [
            ["Source Provenance", "출처와 근거 기록", "보고서 신뢰도와 검토 가능성을 보장"],
            ["Vault", "Obsidian 지식 저장소", "주제별 자료를 독립적으로 관리"],
            ["Quality Gate", "링크/최신성/유지보수 검증", "자동 보고서의 과신을 줄임"],
            ["Report Package", "Markdown/HTML/Notion 산출물 묶음", "재실행과 재업로드를 쉽게 함"],
        ]
        components = [
            ["수집기", "공식 문서/영상/예제 검색", "주제, 검색 정책", "source records"],
            ["정규화기", "자료를 공통 스키마로 정리", "source records", "quality JSON"],
            ["Vault Builder", "Obsidian Markdown 생성", "sources, templates", "topic vault"],
            ["Publisher", "HTML/Notion 산출물 생성", "report markdown", "HTML, Notion page"],
        ]
    return {
        "one_liner": one_liner,
        "definition": definition,
        "problem": problem,
        "recommended": recommended,
        "concepts": concepts,
        "components": components,
        "quality": quality,
        "source_signal_rows": source_signal_rows(sources),
        "official_count": official_count,
        "community_count": community_count,
        "is_llm_wiki": is_llm_wiki,
        "slug": slug,
    }
