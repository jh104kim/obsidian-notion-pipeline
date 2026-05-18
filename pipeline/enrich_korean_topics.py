from __future__ import annotations

import datetime as dt
import json
import os
import re
import shutil
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
EXTERNAL_ROOT = Path(os.environ.get("LLM_WIKI_EXTERNAL_VAULT_ROOT", r"F:\ai-obsidian\지식창고"))
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY", "").strip()


TOPICS = [
    {
        "slug": "langgraph",
        "title": "LangGraph",
        "ko_title": "LangGraph 그래프 기반 에이전트 워크플로우",
        "why": "복잡한 RAG, 자동화, 멀티스텝 에이전트를 노드와 엣지로 제어해 실패 지점을 추적하기 좋습니다.",
        "focus": ["StateGraph", "노드/엣지", "checkpoint", "human-in-the-loop", "LangSmith 관측"],
        "practice": ["검색-요약-검증 그래프 만들기", "조건 분기와 재시도 노드 추가", "실행 로그로 실패 노드 분석"],
    },
    {
        "slug": "google-adk",
        "title": "Google ADK",
        "ko_title": "Google ADK와 Gemini 에이전트 개발",
        "why": "Gemini 기반 에이전트를 MCP, A2A, Function Tool과 연결해 Google 생태계 자동화로 확장하기 좋습니다.",
        "focus": ["Agent Development Kit", "Gemini", "Function Tool", "MCP", "A2A"],
        "practice": ["간단한 Gemini tool agent 만들기", "외부 검색 도구 연결", "멀티 에이전트 협업 예제 구성"],
    },
    {
        "slug": "openai-agents-sdk",
        "title": "OpenAI Agents SDK",
        "ko_title": "OpenAI Agents SDK 경량 에이전트 구성",
        "why": "OpenAI 모델 기반 에이전트를 빠르게 구성하고 tool calling, handoff, tracing을 실습하기 좋습니다.",
        "focus": ["agent", "tool", "handoff", "guardrail", "tracing"],
        "practice": ["단일 도구 에이전트 작성", "handoff로 역할 분리", "tracing으로 실행 경로 확인"],
    },
    {
        "slug": "pydantic-ai",
        "title": "Pydantic AI",
        "ko_title": "Pydantic AI와 구조화 출력 안정화",
        "why": "LLM 결과를 Pydantic 모델로 검증해 JSON, 검색 메타데이터, RAG 추출 결과를 안정화할 수 있습니다.",
        "focus": ["Pydantic model", "structured output", "type validation", "retry", "schema"],
        "practice": ["검색 결과를 JSON 스키마로 추출", "검증 실패 재시도 설계", "RAG 문서 메타데이터 모델링"],
    },
    {
        "slug": "llamaindex",
        "title": "LlamaIndex",
        "ko_title": "LlamaIndex 문서 기반 RAG",
        "why": "PDF, 논문, 카탈로그, 기술문서 기반 RAG에서 로더, 인덱스, retriever, query engine을 빠르게 구성할 수 있습니다.",
        "focus": ["document loader", "index", "retriever", "query engine", "evaluation"],
        "practice": ["PDF 문서 인덱싱", "metadata filter 검색", "응답 근거와 citation 확인"],
    },
    {
        "slug": "mcp",
        "title": "MCP",
        "ko_title": "MCP 외부 도구 연결 표준",
        "why": "Obsidian, Slack, 검색, 파일, DB를 에이전트 도구로 연결하는 표준 인터페이스라 Codex, Claude, Gemini 도구화에 중요합니다.",
        "focus": ["server", "tool", "resource", "client", "permission"],
        "practice": ["파일 읽기 MCP 서버 연결", "Slack/Notion 도구 권한 점검", "민감 정보 차단 정책 작성"],
    },
    {
        "slug": "crewai",
        "title": "CrewAI",
        "ko_title": "CrewAI 역할 기반 멀티에이전트",
        "why": "조사, 요약, 검토, 보고서 작성처럼 역할이 뚜렷한 작업을 에이전트 팀으로 나눠 실행하기 좋습니다.",
        "focus": ["agent role", "task", "crew", "process", "tool"],
        "practice": ["조사원-분석가-검토자 crew 구성", "보고서 작성 task 연결", "중복 조사와 hallucination 점검"],
    },
    {
        "slug": "langsmith-langfuse-phoenix",
        "title": "LangSmith Langfuse Phoenix",
        "ko_title": "LangSmith Langfuse Phoenix 관측과 평가",
        "why": "에이전트와 RAG의 실행 로그, 실패 원인, 평가 점수를 추적해 품질 개선 루프를 만들 수 있습니다.",
        "focus": ["tracing", "evaluation", "dataset", "prompt version", "feedback"],
        "practice": ["RAG 실행 trace 저장", "정답셋 기반 평가", "실패 케이스를 개선 backlog로 전환"],
    },
    {
        "slug": "dify-n8n",
        "title": "Dify n8n",
        "ko_title": "Dify와 n8n 빠른 자동화 프로토타입",
        "why": "코드 없이 빠르게 AI 워크플로우와 업무 자동화를 검증할 수 있지만, 복잡한 커스텀 RAG는 코드형 구조와 비교해야 합니다.",
        "focus": ["workflow", "node", "LLM app", "webhook", "prototype boundary"],
        "practice": ["Dify 챗봇 PoC", "n8n webhook 자동화", "코드형 전환 기준표 만들기"],
    },
    {
        "slug": "agent-workflow-verification",
        "title": "Agent Workflow Verification",
        "ko_title": "에이전트 워크플로우 검증",
        "why": "에이전트 그래프의 dead-end, human gate 누락, 잘못된 tool 흐름을 사전에 검증해야 운영 리스크를 줄일 수 있습니다.",
        "focus": ["dead-end", "human gate", "state invariant", "tool permission", "test harness"],
        "practice": ["그래프 노드 도달성 검사", "승인 단계 누락 테스트", "실패 재시도와 롤백 경로 검증"],
    },
    {
        "slug": "next-js",
        "title": "Next.js",
        "ko_title": "Next.js 풀스택 앱 개발",
        "why": "App Router, React Server Components, Server Actions를 바탕으로 SaaS, 대시보드, AI 앱 UI를 빠르게 만들 수 있습니다.",
        "focus": ["App Router", "Server Components", "Server Actions", "cache", "Vercel"],
        "practice": ["App Router CRUD 만들기", "Server Action으로 폼 처리", "Vercel preview 배포"],
    },
    {
        "slug": "supabase",
        "title": "Supabase",
        "ko_title": "Supabase PostgreSQL BaaS",
        "why": "Postgres, Auth, Storage, Realtime을 한 번에 제공해 MVP와 AI 앱의 백엔드 부담을 크게 줄입니다.",
        "focus": ["Postgres", "Auth", "RLS", "Storage", "Realtime"],
        "practice": ["Auth 로그인 구현", "RLS 정책 작성", "Next.js와 Supabase 연결"],
    },
    {
        "slug": "fastapi",
        "title": "FastAPI",
        "ko_title": "FastAPI Python AI 백엔드",
        "why": "Python 기반 LLM, RAG, PDF 처리, ML API를 만들 때 타입 힌트와 OpenAPI 문서화가 강력합니다.",
        "focus": ["path operation", "Pydantic", "dependency injection", "async", "OpenAPI"],
        "practice": ["RAG 검색 API 작성", "Pydantic request/response 모델링", "Render에 배포"],
    },
    {
        "slug": "postgresql",
        "title": "PostgreSQL",
        "ko_title": "PostgreSQL 실무 데이터베이스",
        "why": "대부분의 SaaS와 업무 시스템의 기본 DB이며, JSONB, full-text search, pgvector까지 확장성이 좋습니다.",
        "focus": ["schema", "index", "transaction", "JSONB", "pgvector"],
        "practice": ["ERD와 migration 작성", "인덱스 성능 비교", "pgvector 기반 검색 테이블 구성"],
    },
    {
        "slug": "prisma",
        "title": "Prisma",
        "ko_title": "Prisma TypeScript ORM",
        "why": "Next.js와 NestJS에서 타입 안전한 DB 접근, migration, schema 관리를 표준화하기 좋습니다.",
        "focus": ["schema.prisma", "Prisma Client", "migration", "relation", "transaction"],
        "practice": ["PostgreSQL 모델 작성", "migration 실행", "Next.js Server Action에서 Prisma 사용"],
    },
    {
        "slug": "chroma-qdrant",
        "title": "Chroma Qdrant",
        "ko_title": "Chroma와 Qdrant 벡터 검색",
        "why": "RAG에서 문서 임베딩 검색 품질과 운영 난이도를 좌우하는 핵심 저장소 후보입니다.",
        "focus": ["embedding", "collection", "metadata filter", "hybrid search", "payload"],
        "practice": ["문서 chunk 임베딩 저장", "metadata filter 검색", "Qdrant와 Chroma 비교 실험"],
    },
    {
        "slug": "vercel",
        "title": "Vercel",
        "ko_title": "Vercel Next.js 배포",
        "why": "Next.js 앱의 preview deploy, serverless/edge 배포, 환경변수 관리가 가장 자연스럽게 연결됩니다.",
        "focus": ["preview deploy", "serverless", "edge runtime", "environment variable", "log"],
        "practice": ["GitHub 연동 배포", "preview URL 확인", "환경변수와 빌드 로그 점검"],
    },
    {
        "slug": "render-railway",
        "title": "Render Railway",
        "ko_title": "Render와 Railway 백엔드 배포",
        "why": "FastAPI, NestJS 같은 항상 켜진 백엔드와 DB를 빠르게 배포하고 운영하기 좋습니다.",
        "focus": ["web service", "Docker", "environment", "database", "health check"],
        "practice": ["FastAPI Render 배포", "Railway Postgres 연결", "헬스체크와 로그 확인"],
    },
    {
        "slug": "nestjs",
        "title": "NestJS",
        "ko_title": "NestJS 구조화 Node.js 백엔드",
        "why": "모듈, 컨트롤러, 서비스, DI 구조가 분명해 팀 개발과 대형 API에 적합합니다.",
        "focus": ["module", "controller", "provider", "dependency injection", "guard"],
        "practice": ["CRUD 모듈 작성", "Prisma 연결", "JWT guard와 role 권한 구성"],
    },
    {
        "slug": "hono-cloudflare",
        "title": "Hono Cloudflare",
        "ko_title": "Hono와 Cloudflare Edge API",
        "why": "작고 빠른 API, webhook, 검색 프록시를 Cloudflare Workers 같은 edge runtime에 배포하기 좋습니다.",
        "focus": ["Hono route", "Cloudflare Workers", "D1", "KV", "R2"],
        "practice": ["Hono API 작성", "Workers 배포", "D1/KV/R2 연결 실험"],
    },
]


def load_dotenv() -> None:
    for name in (".env", ".env.local"):
        path = ROOT / name
        if not path.exists():
            continue
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def today() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y-%m-%d")


def now_iso() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0).isoformat()


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, content: str) -> None:
    ensure_dir(path.parent)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def write_json(path: Path, data) -> None:
    ensure_dir(path.parent)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def tavily_search(query: str, max_results: int = 6) -> list[dict]:
    if not TAVILY_API_KEY:
        return []
    payload = {
        "api_key": TAVILY_API_KEY,
        "query": query,
        "search_depth": "advanced",
        "max_results": max_results,
        "include_raw_content": False,
    }
    request = urllib.request.Request(
        "https://api.tavily.com/search",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return []
    return data.get("results", [])


def clean(value: str, limit: int = 220) -> str:
    text = re.sub(r"\s+", " ", value or "").strip()
    return text[: limit - 1] + "…" if len(text) > limit else text


def is_youtube(url: str) -> bool:
    host = urlparse(url).netloc.lower()
    return "youtube.com" in host or "youtu.be" in host


def link_status(url: str) -> tuple[bool, str]:
    try:
        request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=12) as response:
            return 200 <= response.status < 400, str(response.status)
    except Exception as exc:
        return False, clean(str(exc), 80)


def collect_korean_links(topic: dict) -> dict:
    cached = ROOT / "sources" / "topics" / topic["slug"] / "normalized" / "korean-learning-links.json"
    if cached.exists():
        try:
            data = json.loads(cached.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            data = {}
        if isinstance(data, dict) and ("youtube_ko" in data or "blog_ko" in data):
            return data
    queries = [
        ("youtube_ko", f'{topic["title"]} {topic["ko_title"]} 한국어 강의 유튜브 튜토리얼'),
        ("blog_ko", f'{topic["title"]} {topic["ko_title"]} 한국어 블로그 튜토리얼 실무 예제'),
    ]
    seen: set[str] = set()
    collected = {"youtube_ko": [], "blog_ko": []}
    for key, query in queries:
        for item in tavily_search(query, max_results=8):
            url = item.get("url") or ""
            if not url or url in seen:
                continue
            if key == "youtube_ko" and not is_youtube(url):
                continue
            if key == "blog_ko" and is_youtube(url):
                continue
            seen.add(url)
            ok, status = link_status(url)
            collected[key].append(
                {
                    "title": item.get("title") or url,
                    "url": url,
                    "note": clean(item.get("content") or item.get("snippet") or "", 240),
                    "ok": ok,
                    "status": status,
                    "captured_at": now_iso(),
                }
            )
            if len(collected[key]) >= 5:
                break
    return collected


def table(headers: list[str], rows: list[list[str]]) -> str:
    return "\n".join(
        [
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
            *["| " + " | ".join(cell.replace("\n", "<br>").replace("|", "/") for cell in row) + " |" for row in rows],
        ]
    )


def links_table(items: list[dict]) -> str:
    if not items:
        return "| 제목 | 링크 | 검증 | 메모 |\n| --- | --- | --- | --- |\n| 추가 수집 필요 | - | - | 한국어 자료가 자동 수집되지 않았습니다. |"
    rows = []
    for item in items:
        rows.append([
            item["title"],
            f"[링크]({item['url']})",
            "OK" if item.get("ok") else f"최신성 검토 필요: {item.get('status', '')}",
            item.get("note", "") or "검색으로 수집한 한국어 학습 후보",
        ])
    return table(["제목", "링크", "검증", "메모"], rows)


def deep_section(topic: dict, links: dict) -> str:
    focus_rows = [[item, f"{topic['title']} 학습 시 반드시 확인할 핵심 판단 기준"] for item in topic["focus"]]
    practice_rows = [[str(i + 1), item, "작게 구현하고 로그/실패 케이스를 남깁니다."] for i, item in enumerate(topic["practice"])]
    return f"""
## 한국어 심화 업데이트

> 이 섹션은 기존 자동 보고서를 한국어 실무 학습용으로 보강한 내용입니다. 공식 문서와 한국어 학습 자료를 함께 보되, 자동 수집 링크는 `needs-review` 기준으로 검토하세요.

### 한국어 주제명

{topic["ko_title"]}

### 왜 배워야 하나

{topic["why"]}

### 핵심 판단 기준

{table(["기준", "실무에서 확인할 것"], focus_rows)}

### 실습 우선순위

{table(["순서", "실습", "완료 기준"], practice_rows)}

### 한국어 YouTube 학습 링크 우선 후보

{links_table(links.get("youtube_ko", []))}

### 한국어 블로그 / 튜토리얼 우선 후보

{links_table(links.get("blog_ko", []))}

### 학습 후 점검 질문

- {topic["title"]}를 언제 쓰고 언제 피해야 하는지 설명할 수 있는가?
- 공식 문서 기준의 최소 예제를 직접 실행했는가?
- 한국어 자료에서 배운 내용을 최신 공식 문서와 대조했는가?
- 실패 로그, 배포 로그, 검증 결과를 Obsidian에 남겼는가?
- 다음 주제와 어떻게 연결되는지 한 문장으로 정리했는가?
"""


def korean_report(topic: dict, links: dict) -> str:
    source_path = ROOT / "sources" / "topics" / topic["slug"] / "normalized" / "sources.json"
    link_quality_path = ROOT / "runs" / f"{today()}-{topic['slug']}" / "link-quality.json"
    sources = read_json(source_path)
    link_quality = read_json(link_quality_path)
    broken = [item for item in link_quality if isinstance(item, dict) and not item.get("ok")]
    focus_rows = [[item, "공식 문서 예제와 직접 연결해서 실습", "운영 적용 전 실패 조건 기록"] for item in topic["focus"]]
    practice_rows = [[str(i + 1), item, "실행 결과와 오류를 Obsidian에 기록"] for i, item in enumerate(topic["practice"])]
    compare_rows = [
        ["빠른 PoC", f"{topic['title']} 최소 예제", "빠르게 감을 잡음", "운영 품질 기준이 약함", "학습 초반"],
        ["실무 적용", "공식 문서 기반 구현", "버전 차이와 제약을 줄임", "초기 시간이 더 듦", "업무 도입"],
        ["운영화", "로그/검증/배포 자동화 포함", "재현성과 유지보수에 강함", "설계 비용이 큼", "반복 업무"],
    ]
    checklist = [[f"- [ ] {item}", "필수"] for item in topic["focus"]] + [[f"- [ ] {item}", "실습"] for item in topic["practice"]]
    youtube = links_table(links.get("youtube_ko", []))
    blogs = links_table(links.get("blog_ko", []))
    return f"""{frontmatter(topic, "report", f"{topic['ko_title']} 한국어 심화 학습 보고서", ["report", "learning", "korean"])}
# {topic["ko_title"]} 한국어 심화 학습 보고서

## 0. 요약

| 항목 | 내용 |
| --- | --- |
| 한 줄 결론 | {topic["why"]} |
| 학습 우선순위 | 먼저 공식 문서의 최소 예제를 실행하고, 한국어 자료는 이해 보조 자료로 사용합니다. |
| 실무 적용 방향 | 작은 PoC -> 실패 조건 기록 -> 배포/로그/권한/비용 기준 추가 순서가 안전합니다. |
| 현재 수집 상태 | 기존 소스 {len(sources)}개, 한국어 YouTube 후보 {len(links.get("youtube_ko", []))}개, 한국어 블로그 후보 {len(links.get("blog_ko", []))}개 |
| 검증 주의 | 실패 링크 {len(broken)}개. 자동 수집 링크는 `needs-review` 기준입니다. |

## 1. 주제 개요

### 한국어 주제명

{topic["ko_title"]}

### 왜 알아야 하나

{topic["why"]}

### 먼저 이해할 용어

{table(["영어 기술 용어", "한국어 설명", "확인 방법"], focus_rows)}

## 2. 핵심 개념 정리

{table(["개념", "핵심 질문", "실무 판단"], [[item, f"{item}이 어떤 문제를 해결하는가?", "공식 예제와 실제 업무 데이터로 검증"] for item in topic["focus"]])}

## 3. 구조 / 아키텍처 관점

```mermaid
flowchart LR
  A[공식 문서 확인] --> B[최소 예제 실행]
  B --> C[한국어 자료로 개념 보강]
  C --> D[업무 PoC 적용]
  D --> E[로그/검증/배포 기준 추가]
  E --> F[Obsidian에 판단 기준 누적]
```

실무에서는 {topic["title"]}를 단독 도구로 외우기보다, 입력 데이터, 실행 흐름, 실패 처리, 로그, 배포 위치를 함께 봐야 합니다.

## 4. 방식별 비교

{table(["방식", "구성", "장점", "주의점", "추천 상황"], compare_rows)}

## 5. 실무 적용 관점

- 개인 학습: 공식 quickstart를 그대로 실행하고, 한국어 영상으로 흐름을 보강합니다.
- PoC: 작은 업무 데이터 하나를 정해 끝까지 연결합니다.
- 팀 적용: 코드 리뷰, 로그, 실패 케이스, 권한 정책을 같이 정합니다.
- 운영 적용: 자동화가 실패했을 때 사람이 개입할 지점을 반드시 둡니다.

## 6. 비교 매트릭스

{table(["평가 항목", "낮은 성숙도", "중간 성숙도", "운영 성숙도"], [
    ["학습", "튜토리얼 따라하기", "공식 문서와 비교", "팀 표준 문서화"],
    ["구현", "단일 예제", "업무 PoC", "테스트/배포 자동화"],
    ["검증", "수동 확인", "로그 확인", "평가셋/체크리스트 운영"],
    ["지식화", "메모", "Obsidian 정리", "재사용 가능한 판단 기준"],
])}

## 7. 추천 아키텍처

```mermaid
flowchart TD
  A[{topic["title"]} 공식 문서] --> B[한국어 보조 자료]
  B --> C[작은 실습]
  C --> D[업무 시나리오 적용]
  D --> E[검증 체크리스트]
  E --> F[Obsidian 한국어 지식 노트]
```

## 8. 구현 체크리스트

{table(["체크리스트", "구분"], checklist)}

## 9. 단계별 학습 로드맵

{table(["단계", "목표", "완료 기준"], [
    ["1단계", "핵심 개념 이해", "5문장으로 설명 가능"],
    ["2단계", "공식 예제 실행", "로컬에서 성공 로그 확보"],
    ["3단계", "한국어 자료로 보강", "헷갈린 개념을 Obsidian에 정리"],
    ["4단계", "업무 PoC 적용", "작은 입력 -> 결과 산출까지 연결"],
    ["5단계", "운영 기준 추가", "로그/검증/권한/비용 기준 작성"],
])}

## 10. 한국어 YouTube 학습 링크

{youtube}

## 11. 한국어 블로그 / 튜토리얼

{blogs}

## 12. 실습 과제

{table(["순서", "실습", "완료 기준"], practice_rows)}

## 13. 자동화 적용 아이디어

{table(["자동화", "입력", "출력"], [
    ["학습 링크 점검", "한국어 YouTube/블로그 URL", "최신성 검토 목록"],
    ["PoC 실행 로그 수집", "실행 명령과 오류", "Obsidian troubleshooting 노트"],
    ["보고서 갱신", "공식 문서 변경/새 링크", "한국어 심화 보고서 업데이트"],
])}

## 14. 최종 요약

1. {topic["ko_title"]}는 {topic["why"]}
2. 한국어 자료는 진입 장벽을 낮추는 보조 자료로 사용합니다.
3. 최종 판단은 공식 문서와 직접 실행 결과로 합니다.
4. 실습은 작은 PoC부터 시작하고 실패 조건을 반드시 기록합니다.
5. 결과는 Obsidian에 누적해 다음 프로젝트의 판단 기준으로 재사용합니다.

### 실행 우선순위

1. 공식 quickstart 실행
2. 한국어 YouTube 1개와 블로그 1개로 개념 보강
3. {topic["practice"][0]}
4. 실패 로그와 해결 과정을 Obsidian에 기록
5. 다음 연관 주제와 연결

## 품질 체크리스트

| 항목 | 상태 |
| --- | --- |
| 한국어 제목/본문 | 완료 |
| 영어 기술 용어 + 한국어 설명 | 완료 |
| 한국어 YouTube 우선 후보 | {len(links.get("youtube_ko", []))}개 |
| 한국어 블로그 우선 후보 | {len(links.get("blog_ko", []))}개 |
| Mermaid 다이어그램 | 포함 |
| 실행 우선순위 | 포함 |
| 검토 상태 | needs-review |
"""


def frontmatter(topic: dict, note_type: str, title: str, tags: list[str]) -> str:
    return f"""---
id: {topic["slug"]}-{note_type}
type: {note_type}
topic: {topic["slug"]}
title: "{title}"
aliases:
  - "{topic["title"]}"
  - "{topic["ko_title"]}"
tags:
{chr(10).join(f'  - "{tag}"' for tag in tags)}
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: {now_iso()}
---

<!-- generated: Korean deepening update -->
"""


def update_report(topic: dict, links: dict) -> None:
    slug = topic["slug"]
    path = ROOT / "vault" / "topics" / slug / "Reports" / "Professional Learning Report.md"
    write_text(path, korean_report(topic, links))


def update_index(topic: dict) -> None:
    slug = topic["slug"]
    path = ROOT / "vault" / "topics" / slug / "_index.md"
    content = frontmatter(topic, "map", topic["ko_title"], ["llm-wiki", "korean", "learning-map"])
    content += f"""
# {topic["ko_title"]}

## 시작 위치

- [[Concepts/Overview|개요]]
- [[Concepts/Operating Patterns|운영 패턴]]
- [[Learning/korean-learning-links|한국어 학습 링크]]
- [[Sources/source-links|수집 출처]]
- [[Reports/Professional Learning Report|한국어 심화 학습 보고서]]
- [[_reports/validation|검증 결과]]

## 요약

{topic["why"]}

## 먼저 볼 것

1. 공식 문서의 getting started 또는 quickstart를 실행합니다.
2. 한국어 YouTube/블로그 후보는 최신성 검토 후 보조 자료로 씁니다.
3. 실습 결과, 오류, 판단 기준을 Obsidian에 계속 누적합니다.
"""
    write_text(path, content)


def update_concepts(topic: dict) -> None:
    slug = topic["slug"]
    base = ROOT / "vault" / "topics" / slug / "Concepts"
    overview = frontmatter(topic, "concept", f"{topic['ko_title']} 개요", ["concept", "korean"])
    overview += f"""
# {topic["ko_title"]} 개요

## 핵심 정의

{topic["title"]}는 다음 이유로 학습 우선순위에 포함됩니다.

{topic["why"]}

## 핵심 구성

{table(["구성", "학습 포인트"], [[item, "공식 문서 예제와 직접 연결해 확인"] for item in topic["focus"]])}

## 연결되는 다음 주제

- 풀스택 앱이면 Next.js, Supabase, PostgreSQL, Vercel과 연결합니다.
- AI/RAG 앱이면 FastAPI, LlamaIndex, LangGraph, MCP, 관측 도구와 연결합니다.
- 운영 단계에서는 검증, 로그, 배포, 권한 정책을 함께 봅니다.
"""
    patterns = frontmatter(topic, "concept", f"{topic['ko_title']} 운영 패턴", ["operating-patterns", "korean"])
    patterns += f"""
# {topic["ko_title"]} 운영 패턴

## 실무 적용 패턴

{table(["패턴", "확인할 점"], [[item, "작은 예제로 검증하고 실패 조건을 기록"] for item in topic["practice"]])}

## 피해야 할 패턴

- 공식 문서 확인 없이 블로그 예제만 따라 하는 방식
- 버전 차이를 확인하지 않고 오래된 튜토리얼을 그대로 적용하는 방식
- 배포/로그/권한/비용 기준 없이 PoC를 운영으로 넘기는 방식

## 완료 기준

- 최소 예제를 실행했다.
- 한국어 보조 자료와 공식 문서의 차이를 확인했다.
- Obsidian 보고서에 판단 기준과 다음 실습을 기록했다.
"""
    write_text(base / "Overview.md", overview)
    write_text(base / "Operating Patterns.md", patterns)


def update_learning(topic: dict, links: dict) -> None:
    slug = topic["slug"]
    path = ROOT / "vault" / "topics" / slug / "Learning" / "korean-learning-links.md"
    content = frontmatter(topic, "learning", f"{topic['ko_title']} 한국어 학습 링크", ["learning", "korean", "youtube", "blog"])
    content += f"""
# {topic["ko_title"]} 한국어 학습 링크

## YouTube 우선 후보

{links_table(links.get("youtube_ko", []))}

## 블로그 / 튜토리얼 우선 후보

{links_table(links.get("blog_ko", []))}

## 사용 기준

- 한국어 자료는 진입 장벽을 낮추는 용도로 우선 사용합니다.
- 실제 구현 기준은 공식 문서와 최신 릴리즈 노트를 다시 확인합니다.
- 오래된 영상/블로그는 `구버전 기준 가능성 있음`으로 표시하고 코드 그대로 복사하지 않습니다.
"""
    write_text(path, content)
    write_text(ROOT / "sources" / "topics" / slug / "notes" / "korean-learning-links.md", content)
    write_json(ROOT / "sources" / "topics" / slug / "normalized" / "korean-learning-links.json", links)


def sync_external(slug: str) -> None:
    src = ROOT / "vault" / "topics" / slug
    dst = EXTERNAL_ROOT / slug
    ensure_dir(dst.parent)
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def main() -> int:
    load_dotenv()
    global TAVILY_API_KEY
    TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY", "").strip()
    selected = set(sys.argv[1:]) if len(sys.argv) > 1 else {topic["slug"] for topic in TOPICS}
    summary = []
    for topic in TOPICS:
        if topic["slug"] not in selected and topic["title"] not in selected:
            continue
        links = collect_korean_links(topic)
        update_report(topic, links)
        update_index(topic)
        update_concepts(topic)
        update_learning(topic, links)
        sync_external(topic["slug"])
        summary.append(
            {
                "slug": topic["slug"],
                "ko_title": topic["ko_title"],
                "youtube_ko": len(links.get("youtube_ko", [])),
                "blog_ko": len(links.get("blog_ko", [])),
                "external_path": str(EXTERNAL_ROOT / topic["slug"]),
            }
        )
        print(f"updated={topic['slug']} youtube={summary[-1]['youtube_ko']} blog={summary[-1]['blog_ko']}")
    write_json(ROOT / "runs" / f"{today()}-korean-deepening-update" / "summary.json", summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
