from __future__ import annotations

import datetime as dt
import json
import os
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SLUG = "fullstack-framework-package-map"
TOPIC = "풀스택 개발 Framework 패키지 조합 지도"
EXTERNAL_ROOT = Path(os.environ.get("LLM_WIKI_EXTERNAL_VAULT_ROOT", r"F:\ai-obsidian\지식창고"))


SOURCES = [
    {
        "title": "Next.js Docs: App Router",
        "url": "https://nextjs.org/docs/app",
        "source_type": "official",
        "official": True,
        "notes": "App Router는 파일 기반 라우팅과 React Server Components, Suspense, Server Functions를 중심으로 동작한다.",
    },
    {
        "title": "Next.js Docs: Server and Client Components",
        "url": "https://nextjs.org/docs/app/getting-started/server-and-client-components",
        "source_type": "official",
        "official": True,
        "notes": "layouts/pages는 기본적으로 Server Component이며, state/event/browser API가 필요할 때 Client Component를 사용한다.",
    },
    {
        "title": "Next.js Docs: Mutating Data",
        "url": "https://nextjs.org/docs/app/getting-started/mutating-data",
        "source_type": "official",
        "official": True,
        "notes": "Server Actions는 폼 제출과 데이터 변경에 사용할 수 있고 progressive enhancement를 지원한다.",
    },
    {
        "title": "Supabase Documentation",
        "url": "https://supabase.com/docs",
        "source_type": "official",
        "official": True,
        "notes": "Supabase는 Database, Auth, Storage, Realtime, Edge Functions를 제공한다.",
    },
    {
        "title": "Supabase Architecture",
        "url": "https://supabase.com/docs/architecture",
        "source_type": "official",
        "official": True,
        "notes": "Supabase는 GoTrue, PostgREST, Realtime, Storage, Functions 등 여러 서비스를 API gateway 뒤에 둔다.",
    },
    {
        "title": "Prisma ORM with Next.js and Vercel",
        "url": "https://docs.prisma.io/docs/guides/frameworks/nextjs",
        "source_type": "official",
        "official": True,
        "notes": "Prisma ORM을 Next.js 앱에서 사용하고 Vercel에 배포하는 흐름을 다룬다.",
    },
    {
        "title": "Vercel Next.js Knowledge Base",
        "url": "https://docs.vercel.com/kb/nextjs",
        "source_type": "official",
        "official": True,
        "notes": "Vercel은 Next.js 배포와 운영에 특화된 문서와 가이드를 제공한다.",
    },
    {
        "title": "Tailwind CSS Utility-First",
        "url": "https://tailwindcss.com/docs/utility-first",
        "source_type": "official",
        "official": True,
        "notes": "Tailwind CSS는 utility class 중심으로 빠르게 UI를 작성하는 접근을 제공한다.",
    },
    {
        "title": "shadcn/ui Components",
        "url": "https://ui.shadcn.com/docs/components",
        "source_type": "official",
        "official": True,
        "notes": "shadcn/ui는 React UI 컴포넌트를 프로젝트에 복사해 수정하는 방식으로 사용한다.",
    },
    {
        "title": "TypeScript Handbook",
        "url": "https://www.typescriptlang.org/docs/handbook/intro.html",
        "source_type": "official",
        "official": True,
        "notes": "TypeScript는 JavaScript에 정적 타입을 더해 실무 안정성을 높인다.",
    },
    {
        "title": "tRPC Documentation",
        "url": "https://trpc.io/",
        "source_type": "official",
        "official": True,
        "notes": "tRPC는 백엔드 router 타입을 프론트엔드 client에서 공유해 end-to-end type safe API를 만든다.",
    },
    {
        "title": "Nuxt Server / Nitro",
        "url": "https://nuxt.com/docs/getting-started/server",
        "source_type": "official",
        "official": True,
        "notes": "Nuxt는 Nitro server engine으로 API endpoint, middleware, hybrid rendering을 지원한다.",
    },
    {
        "title": "Astro Islands Architecture",
        "url": "https://docs.astro.build/en/concepts/islands/",
        "source_type": "official",
        "official": True,
        "notes": "Astro는 대부분을 정적 HTML로 렌더링하고 필요한 부분만 JavaScript island로 hydrate한다.",
    },
    {
        "title": "Firebase Authentication",
        "url": "https://firebase.google.com/docs/auth/",
        "source_type": "official",
        "official": True,
        "notes": "Firebase Authentication은 Google, Facebook, GitHub 등 다양한 sign-in provider를 지원한다.",
    },
    {
        "title": "Firebase Cloud Firestore",
        "url": "https://firebase.google.com/docs/firestore/quickstart",
        "source_type": "official",
        "official": True,
        "notes": "Firestore는 Firebase 앱의 NoSQL 문서 데이터베이스로 보안 규칙과 연동한다.",
    },
    {
        "title": "Neon Serverless Postgres",
        "url": "https://neon.com/docs/introduction",
        "source_type": "official",
        "official": True,
        "notes": "Neon은 compute/storage 분리, autoscaling, branching을 제공하는 serverless Postgres이다.",
    },
    {
        "title": "PlanetScale Branching",
        "url": "https://planetscale.com/docs/concepts/branching",
        "source_type": "official",
        "official": True,
        "notes": "PlanetScale은 코드 브랜치처럼 DB schema branch를 만들어 안전한 migration workflow를 지원한다.",
    },
    {
        "title": "React Router Actions",
        "url": "https://reactrouter.com/start/framework/actions",
        "source_type": "official",
        "official": True,
        "notes": "React Router framework mode는 action 완료 후 loader data를 revalidate해 UI를 동기화한다.",
    },
    {
        "title": "Remix Action",
        "url": "https://v2.remix.run/docs/route/action/",
        "source_type": "official",
        "official": True,
        "notes": "Remix action은 data mutation을 처리하는 server-only 함수다.",
    },
    {
        "title": "Laravel Documentation",
        "url": "https://laravel.com/docs",
        "source_type": "official",
        "official": True,
        "notes": "Laravel은 백엔드 중심 CRUD와 업무 시스템에 강한 PHP framework다.",
    },
    {
        "title": "Inertia.js Documentation",
        "url": "https://inertiajs.com/",
        "source_type": "official",
        "official": True,
        "notes": "Inertia는 Laravel 같은 서버 framework와 React/Vue/Svelte page를 연결한다.",
    },
    {
        "title": "Next.js prisma와 supabase 연동 기초 설정 - RecodeLog",
        "url": "https://www.recodelog.com/blog/prisma/prisma-supabase",
        "source_type": "blog_ko",
        "official": False,
        "notes": "한국어 Next.js + Prisma + Supabase 연동 블로그 후보.",
    },
    {
        "title": "풀스택 웹 프레임웍 Next.JS / 헬로월드",
        "url": "https://www.youtube.com/watch?v=pbILHuENbDI",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "Next.js 입문용 한국어 YouTube 후보.",
    },
    {
        "title": "11강 NextJs 기본 Tutorials",
        "url": "https://www.youtube.com/watch?v=psxwzOrH8uQ",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "Next.js 기본 개념과 튜토리얼 한국어 YouTube 후보.",
    },
    {
        "title": "Next.js 시작해보기 | 공식 튜토리얼",
        "url": "https://www.youtube.com/watch?v=5mS_lL3KYlo",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "Next.js 공식 튜토리얼 기반 한국어 학습 후보.",
    },
    {
        "title": "Supabase, Next 풀 스택 시작하기",
        "url": "https://www.youtube.com/watch?v=JXYgoWfMq-g",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "Next.js와 Supabase를 함께 다루는 한국어 풀스택 학습 후보.",
    },
    {
        "title": "바이브코딩, 초보 개발자도 할 수 있는 Supabase 데이터베이스 완벽 가이드",
        "url": "https://www.youtube.com/watch?v=v-chwgvrt5M",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "Supabase 데이터베이스 입문용 한국어 YouTube 후보.",
    },
    {
        "title": "[Supabase] Supabase 사용하기",
        "url": "https://rlawo32.tistory.com/entry/SUPABASE-SUPABASE-%EC%82%AC%EC%9A%A9%ED%95%98%EA%B8%B0",
        "source_type": "blog_ko",
        "official": False,
        "notes": "Supabase 사용 흐름을 다루는 한국어 블로그 후보.",
    },
    {
        "title": "실용적인 Prisma 예제 소개 - Prisma Day 2021",
        "url": "https://www.youtube.com/watch?v=ndCFk6SlNWg",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "Prisma 실습 감각을 잡기 위한 한국어 발표/학습 후보.",
    },
    {
        "title": "prisma ORM",
        "url": "https://velog.io/@kwontae1313/prisma-ORM",
        "source_type": "blog_ko",
        "official": False,
        "notes": "TypeScript 환경에서 Prisma ORM 입문을 다루는 한국어 블로그 후보.",
    },
    {
        "title": "FastAPI 첫걸음",
        "url": "https://www.youtube.com/playlist?list=PL8kmk2VivDmQyPLmc4zF6yLEl-Rc6D9lg",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "AI/RAG 백엔드 분리 조합을 위한 FastAPI 한국어 학습 후보.",
    },
    {
        "title": "자습서 - 사용자 안내서 - FastAPI",
        "url": "https://fastapi.tiangolo.com/ko/tutorial/",
        "source_type": "docs_ko",
        "official": False,
        "notes": "FastAPI 공식 한국어 튜토리얼. AI/RAG 백엔드 후보 학습에 적합.",
    },
    {
        "title": "Nest.js - 프로젝트 시작과 기본 구조 이해",
        "url": "https://www.youtube.com/watch?v=myL2N9Kre0U",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "대형 백엔드 조합을 위한 NestJS 한국어 입문 후보.",
    },
    {
        "title": "NestJS 정리 및 실습 그리고 끄적임",
        "url": "https://velog.io/@bighaeil/NestJS-%EC%A0%95%EB%A6%AC-%EB%B0%8F-%EC%8B%A4%EC%8A%B5-%EA%B7%B8%EB%A6%AC%EA%B3%A0-%EB%81%84%EC%A0%81%EC%9E%84-%EC%8B%A4%EB%AC%B4-%EC%A0%95%EB%A6%AC-%EC%8B%9C%EB%A6%AC%EC%A6%88-1",
        "source_type": "blog_ko",
        "official": False,
        "notes": "NestJS 구조와 실습을 정리한 한국어 블로그 후보.",
    },
    {
        "title": "Next js 강의 - 배포(feat.Vercel)",
        "url": "https://www.youtube.com/watch?v=HFCowNTMjKU",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "Next.js와 Vercel 배포 흐름을 확인하기 위한 한국어 YouTube 후보.",
    },
    {
        "title": "[Vercel] Vercel로 Next.js 14 프로젝트를 배포해 보자",
        "url": "https://velog.io/@cconac/Vercel-Vercel%EB%A1%9C-Next.js-14-%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8%EB%A5%BC-%EB%B0%B0%ED%8F%AC%ED%95%B4-%EB%B3%B4%EC%9E%90",
        "source_type": "blog_ko",
        "official": False,
        "notes": "Vercel 배포 실습 한국어 블로그 후보.",
    },
    {
        "title": "PostgreSQL을 처음 접하는 분을 위한 수업",
        "url": "https://www.youtube.com/watch?v=dKuLA5BGPTY",
        "source_type": "youtube_ko",
        "official": False,
        "notes": "PostgreSQL 기초 학습용 한국어 YouTube 후보.",
    },
    {
        "title": "Cloudflare 한국어 블로그: Full-stack development on Workers",
        "url": "https://blog.cloudflare.com/ko-kr/full-stack-development-on-cloudflare-workers/",
        "source_type": "blog_ko",
        "official": False,
        "notes": "Hono/Cloudflare Workers 조합을 이해하기 위한 한국어 공식 블로그 후보.",
    },
]


PACKAGES = [
    ["기준 조합", "Next.js + TypeScript + Tailwind CSS + shadcn/ui + Supabase + Prisma + Vercel", "SaaS, 관리자, AI 웹앱", "가장 범용적이고 학습 투자 대비 재사용성이 높음", "App Router/RSC/Server Actions 개념이 필요"],
    ["빠른 MVP", "Next.js + Supabase SDK + Vercel", "로그인, CRUD, 파일 업로드", "Prisma 없이 빠르게 구현 가능", "복잡한 DB 모델링에는 약함"],
    ["모바일/실시간", "Next.js + Firebase + Vercel", "채팅, 알림, 모바일 앱 연동", "Auth/Firestore/Storage 진입이 빠름", "관계형 데이터에는 부적합"],
    ["DB 중심 SQL", "Next.js + Neon/PlanetScale + Prisma + Vercel", "주문, 재고, 결제, 권한", "DB branching/migration workflow에 강함", "Auth/Storage는 별도 설계"],
    ["타입 안정 API", "Next.js + tRPC + Prisma + PostgreSQL", "내부 관리자, BFF, 팀 생산성", "프론트/백엔드 타입 공유가 강함", "외부 공개 REST API에는 덜 자연스러움"],
    ["대형 백엔드", "Next.js + NestJS + PostgreSQL", "엔터프라이즈, 복잡한 권한/API", "백엔드 구조와 책임 분리가 명확함", "초기 개발량이 큼"],
    ["Vue 풀스택", "Nuxt + Supabase + Prisma", "Vue 팀, Vue 기반 서비스", "Nuxt/Nitro로 풀스택 구성이 가능", "React 생태계 자료와는 분리"],
    ["경량 앱", "SvelteKit + Supabase", "작은 앱, 개인 프로젝트", "코드량이 적고 빠름", "기업 채택과 자료량은 React보다 적음"],
    ["콘텐츠 사이트", "Astro + CMS/Markdown + Supabase", "블로그, 문서, 랜딩", "Island Architecture로 빠른 정적 사이트에 강함", "복잡한 앱 상태에는 별도 설계 필요"],
    ["웹 표준 폼", "Remix/React Router + Prisma", "폼/액션 중심 앱", "loader/action 흐름이 명확함", "Next.js 대비 국내 자료가 적음"],
    ["백엔드 중심 업무", "Laravel + Inertia + Vue/React", "ERP, 관리자, 업무 시스템", "서버 중심 권한/CRUD에 강함", "JS 풀스택 일관성은 낮음"],
]


def now_iso() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0).isoformat()


def today() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y-%m-%d")


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, content: str) -> None:
    ensure_dir(path.parent)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def write_json(path: Path, data) -> None:
    ensure_dir(path.parent)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def table(headers: list[str], rows: list[list[str]]) -> str:
    return "\n".join(
        [
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
            *["| " + " | ".join(str(cell).replace("|", "/") for cell in row) + " |" for row in rows],
        ]
    )


def fm(note_id: str, note_type: str, title: str, tags: list[str]) -> str:
    return f"""---
id: {note_id}
type: {note_type}
topic: {SLUG}
title: "{title}"
aliases: []
tags:
{chr(10).join(f'  - "{tag}"' for tag in tags)}
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: {now_iso()}
---

<!-- generated: package-level fullstack framework map -->
"""


def package_flow() -> str:
    return """```mermaid
flowchart TD
  U[사용자] --> N[Next.js App Router]
  N --> RSC[Server Component / Client Component]
  RSC --> SA[Server Action / Route Handler]
  SA --> P[Prisma Client]
  P --> DB[(Supabase PostgreSQL)]
  DB --> RES[응답 반환]
  RES --> UI[Tailwind CSS + shadcn/ui]
  UI --> V[Vercel 배포]
```"""


def report() -> str:
    role_rows = [
        ["Next.js", "라우팅, SSR/SSG, RSC, Server Actions, Route Handler", "앱의 중심"],
        ["Tailwind CSS", "utility-first CSS", "빠른 UI 작성"],
        ["shadcn/ui", "복사해 수정하는 React UI 컴포넌트", "대시보드/폼/테이블 UI 가속"],
        ["TypeScript", "정적 타입", "실무 안정성"],
        ["Supabase", "Postgres, Auth, Storage, Realtime, Edge Functions", "MVP 백엔드"],
        ["Prisma", "schema, migration, type-safe query", "DB 모델링"],
        ["Vercel", "Next.js preview/deploy/serverless/edge", "배포 기본값"],
    ]
    decision_rows = [
        ["빠른 MVP", "Next.js + Supabase SDK + Vercel", "Prisma 생략", "DB 관계가 단순할 때"],
        ["실무형 SaaS", "Next.js + Supabase + Prisma + Vercel", "기준 조합", "대부분의 AI 웹앱"],
        ["AI/RAG", "Next.js + FastAPI + PostgreSQL + Vector DB", "Python 백엔드 분리", "PDF/RAG/ML 처리"],
        ["대형 API", "Next.js + NestJS + PostgreSQL", "백엔드 분리", "권한/API가 복잡할 때"],
        ["콘텐츠", "Astro + CMS/Markdown", "정적 HTML 중심", "블로그/문서/랜딩"],
        ["Vue 팀", "Nuxt + Supabase", "Vue 풀스택", "Vue 선호 조직"],
    ]
    source_rows = [[s["title"], f"[링크]({s['url']})", "공식" if s["official"] else s["source_type"], s["notes"]] for s in SOURCES]
    return f"""{fm(f"{SLUG}-report", "report", "풀스택 개발 Framework 패키지 조합 한국어 심화 보고서", ["report", "fullstack", "korean"])}
# 풀스택 개발 Framework 패키지 조합 한국어 심화 보고서

## 0. 요약

| 항목 | 내용 |
| --- | --- |
| 한 줄 결론 | 기본값은 `Next.js + TypeScript + Tailwind CSS + shadcn/ui + Supabase + Prisma + Vercel`입니다. |
| 왜 중요한가 | 프론트, 서버 기능, 인증, DB, UI, 타입, 배포를 한 흐름으로 연결해 AI 웹앱과 업무 대시보드를 빠르게 만들 수 있습니다. |
| 중복 제외 방식 | 기존 개별 토픽은 재생성하지 않고, 패키지 조합 기준의 묶음 vault로 정리했습니다. |
| 실무 판단 | MVP는 단순하게, 운영은 DB 모델/권한/로그/배포/비용 기준을 추가합니다. |
| 검토 상태 | 공식 문서 우선, 한국어 YouTube/블로그는 보조 자료로 `needs-review`입니다. |

## 1. 기준 조합

{package_flow()}

## 2. 각 도구의 역할

{table(["도구", "역할", "판단"], role_rows)}

## 3. 기준 조합을 선택하는 이유

- Next.js App Router는 파일 기반 라우팅과 Server Components, Suspense, Server Functions를 중심으로 앱 구조를 잡을 수 있습니다.
- Supabase는 PostgreSQL, Auth, Storage, Realtime, Edge Functions를 묶어서 제공하므로 초기 백엔드 구축 부담이 작습니다.
- Prisma는 schema와 migration, type-safe query를 제공해 TypeScript 앱의 DB 접근 안정성을 높입니다.
- Vercel은 Next.js preview deploy와 serverless/edge 배포 흐름이 자연스럽습니다.
- Tailwind CSS와 shadcn/ui는 대시보드, 관리자, AI 앱 UI를 빠르게 구성하기 좋습니다.

## 4. 패키지 조합 DB

{table(["분류", "패키지", "추천 상황", "핵심 장점", "주의점"], PACKAGES)}

## 5. 상황별 선택 기준

{table(["상황", "추천 조합", "왜"], decision_rows)}

## 6. 깊게 봐야 할 설계 포인트

### 6.1 Server Component / Client Component 경계

- 데이터 조회와 렌더링은 Server Component를 기본으로 둡니다.
- 이벤트, 상태, 브라우저 API가 필요한 부분만 Client Component로 내립니다.
- Client Component를 너무 크게 잡으면 Next.js의 서버 중심 장점이 줄어듭니다.

### 6.2 Server Action / Route Handler 선택

- 폼 제출과 내부 mutation은 Server Action이 간결합니다.
- 외부 공개 API, webhook, 모바일 앱 호출, third-party integration은 Route Handler가 더 명확합니다.
- 복잡한 workflow는 별도 FastAPI/NestJS 백엔드로 분리하는 편이 유지보수에 유리합니다.

### 6.3 Supabase SDK / Prisma 선택

- 단순 CRUD와 Auth 중심이면 Supabase SDK만으로 시작할 수 있습니다.
- 관계형 모델, migration, 타입 안전 쿼리가 중요하면 Prisma를 붙입니다.
- Supabase RLS를 쓰는 경우 service role key와 client key 경계를 문서화해야 합니다.

### 6.4 shadcn/ui 운영 기준

- shadcn/ui는 전통적인 npm component library라기보다 소스 코드를 프로젝트에 가져와 소유하는 방식입니다.
- 장점은 커스터마이징 자유도이고, 단점은 upstream 변경을 직접 따라가야 한다는 점입니다.
- 디자인 시스템으로 쓰려면 `components/ui` 원본과 업무용 확장 컴포넌트를 분리합니다.

## 7. 프로젝트 유형별 추천

{table(["프로젝트", "추천 조합", "보강 도구"], [
    ["AI 챗봇 SaaS", "Next.js + Supabase + Vercel", "Vercel AI SDK, LangGraph"],
    ["RAG 검색 시스템", "Next.js + FastAPI + PostgreSQL + Qdrant/Chroma", "LlamaIndex, LangSmith/Langfuse"],
    ["관리자 대시보드", "Next.js + shadcn/ui + Prisma + PostgreSQL", "TanStack Table, zod"],
    ["사내 업무 시스템", "Next.js + Supabase + Prisma 또는 Laravel + Inertia", "권한/RLS/감사 로그"],
    ["문서/블로그", "Astro + Markdown/MDX + Tailwind", "Content Collections"],
    ["대형 API", "Next.js Front + NestJS Backend + PostgreSQL", "Redis, queue, OpenAPI"],
])}

## 8. 학습 순서

1. Next.js App Router, Server Component, Server Action을 먼저 실습합니다.
2. Tailwind CSS와 shadcn/ui로 관리자 화면을 만듭니다.
3. Supabase Auth와 PostgreSQL을 붙입니다.
4. Prisma schema와 migration을 도입합니다.
5. Vercel에 배포하고 preview URL, 환경변수, 로그를 확인합니다.
6. AI/RAG가 필요하면 FastAPI와 vector DB를 별도 백엔드로 분리합니다.

## 9. 한국어 학습 링크

{table(["구분", "자료", "링크", "메모"], [
    ["YouTube", "풀스택 웹 프레임웍 Next.JS / 헬로월드", "[링크](https://www.youtube.com/watch?v=pbILHuENbDI)", "Next.js 입문"],
    ["YouTube", "11강 NextJs 기본 Tutorials", "[링크](https://www.youtube.com/watch?v=psxwzOrH8uQ)", "Next.js 기본 흐름"],
    ["블로그", "Next.js prisma와 supabase 연동 기초 설정", "[링크](https://www.recodelog.com/blog/prisma/prisma-supabase)", "기준 조합에 가까운 한국어 글"],
    ["강의", "Next.js 15 실전 YouTube 클론 개발 강의", "[링크](https://www.inflearn.com/course/nextjs15-%EC%8B%A4%EC%A0%84-youtube-%ED%81%B4%EB%A1%A0%EA%B0%9C%EB%B0%9C)", "한국어 더빙/풀스택 실습 후보"],
])}

## 10. 공식 참조 링크

{table(["자료", "링크", "구분", "메모"], source_rows)}

## 11. 실습 과제

### 초급

- Next.js App Router로 `/dashboard` 페이지를 만듭니다.
- Tailwind CSS와 shadcn/ui `Button`, `Card`, `Table`을 붙입니다.
- Supabase 프로젝트를 만들고 `profiles` 테이블을 생성합니다.

### 중급

- Prisma schema로 `User`, `Project`, `Task` 모델을 만듭니다.
- Server Action으로 task 생성/수정 폼을 구현합니다.
- Vercel preview deploy에서 환경변수를 설정합니다.

### 고급

- Supabase RLS와 service role key 경계를 문서화합니다.
- Route Handler로 webhook endpoint를 만듭니다.
- FastAPI + vector DB를 붙여 RAG 검색 API를 분리합니다.

## 12. 최종 선택 공식

```text
빠른 MVP -> Next.js + Supabase SDK + Vercel
실무형 SaaS -> Next.js + Supabase + Prisma + Vercel
AI/RAG -> Next.js + FastAPI + PostgreSQL + Vector DB
복잡한 백엔드 -> Next.js + NestJS + PostgreSQL
콘텐츠 사이트 -> Astro + CMS/Markdown
Vue 팀 -> Nuxt + Supabase
모바일 중심 -> Firebase
DB 설계 중심 -> Prisma + PostgreSQL
```

## 13. 실행 우선순위

1. 기준 조합으로 작은 관리자 대시보드 만들기
2. Supabase Auth와 RLS 적용
3. Prisma migration과 seed 작성
4. Vercel preview deploy와 환경변수 검증
5. RAG가 필요할 때 FastAPI/vector DB 분리

## 품질 체크리스트

| 항목 | 상태 |
| --- | --- |
| 한국어 보고서 | 완료 |
| 패키지 기준 중복 제거 | 완료 |
| 공식 문서 참조 | 완료 |
| 한국어 YouTube/블로그 링크 | 포함 |
| Mermaid 플로우 | 포함 |
| Obsidian DB 표 | 포함 |
| 검토 상태 | needs-review |
"""


def source_links() -> str:
    official = [s for s in SOURCES if s["official"]]
    learning = [s for s in SOURCES if not s["official"]]
    lines = [fm(f"{SLUG}-sources", "source", "풀스택 패키지 조합 출처", ["sources"]), "# 풀스택 패키지 조합 출처", ""]
    lines += ["## 공식 문서", "", *[f"- [{s['title']}]({s['url']}) - {s['notes']}" for s in official], ""]
    lines += ["## 한국어 학습 후보", "", *[f"- [{s['title']}]({s['url']}) - {s['notes']}" for s in learning]]
    return "\n".join(lines)


def package_db() -> str:
    return f"""{fm(f"{SLUG}-package-db", "database", "패키지 조합 DB", ["db", "fullstack"])}
# 패키지 조합 DB

{table(["분류", "패키지", "추천 상황", "핵심 장점", "주의점"], PACKAGES)}

## Dataview 사용 메모

이 파일은 Obsidian에서 표 기반 DB처럼 읽기 위한 generated note입니다. 패키지 조합을 실제 프로젝트에 적용한 뒤에는 별도 hand-authored note로 결정 기록을 남기세요.
"""


def decision_db() -> str:
    rows = [
        ["MVP 속도", "Next.js + Supabase SDK + Vercel", "높음", "낮음", "낮음"],
        ["SaaS 균형", "Next.js + Supabase + Prisma + Vercel", "높음", "중간", "중간"],
        ["AI/RAG", "Next.js + FastAPI + PostgreSQL + Vector DB", "중간", "높음", "중간"],
        ["대형 백엔드", "Next.js + NestJS + PostgreSQL", "중간", "높음", "높음"],
        ["콘텐츠", "Astro + CMS/Markdown", "높음", "낮음", "낮음"],
        ["백엔드 중심", "Laravel + Inertia", "중간", "중간", "중간"],
    ]
    return f"""{fm(f"{SLUG}-decision-db", "database", "상황별 선택 DB", ["db", "decision"])}
# 상황별 선택 DB

{table(["판단 축", "추천 조합", "초기 속도", "확장성", "운영 복잡도"], rows)}
"""


def learning_db() -> str:
    rows = [[s["source_type"], s["title"], f"[링크]({s['url']})", s["notes"]] for s in SOURCES if not s["official"]]
    return f"""{fm(f"{SLUG}-learning-db", "learning", "한국어 학습 링크 DB", ["learning", "korean"])}
# 한국어 학습 링크 DB

{table(["구분", "자료", "링크", "메모"], rows)}
"""


def index() -> str:
    return f"""{fm(f"{SLUG}-index", "map", TOPIC, ["fullstack", "map"])}
# {TOPIC}

## 시작 위치

- [[Reports/Professional Learning Report|한국어 심화 보고서]]
- [[DB/package-combinations|패키지 조합 DB]]
- [[DB/decision-matrix|상황별 선택 DB]]
- [[Learning/korean-learning-links|한국어 학습 링크]]
- [[Sources/source-links|출처]]

## 요약

기준 조합은 `Next.js + TypeScript + Tailwind CSS + shadcn/ui + Supabase + Prisma + Vercel`입니다. 중복된 개별 토픽은 다시 만들지 않고, 패키지 조합과 선택 기준만 묶음 vault로 정리했습니다.
"""


def validation() -> str:
    return f"""{fm(f"{SLUG}-validation", "report", "검증 결과", ["validation"])}
# 검증 결과

- 공식 참조: {sum(1 for s in SOURCES if s["official"])}개
- 한국어 학습 후보: {sum(1 for s in SOURCES if not s["official"])}개
- 외부 vault: `{EXTERNAL_ROOT / SLUG}`
- review_status: needs-review

## 주의

- 한국어 YouTube/블로그는 자동 후보이므로 직접 열람 후 최종 추천 여부를 결정하세요.
- 버전 변화가 빠른 Next.js, shadcn/ui, Supabase, Prisma는 공식 문서 최신 기준을 우선합니다.
"""


def manifest() -> str:
    return f"""topic: "{TOPIC}"
slug: "{SLUG}"
status: "collected"
created_at: "{now_iso()}"
updated_at: "{now_iso()}"
scope:
  include:
    - "fullstack framework package combinations"
    - "official documentation"
    - "Korean learning links"
    - "decision matrix"
  exclude:
    - "duplicate individual topic vault regeneration"
review_status: "needs-review"
confidence: "medium"
vault_path: "vault/topics/{SLUG}"
"""


def run() -> None:
    topic_dir = ROOT / "sources" / "topics" / SLUG
    vault_dir = ROOT / "vault" / "topics" / SLUG
    run_dir = ROOT / "runs" / f"{today()}-{SLUG}"
    records = [
        {
            "source_id": f"fullstack-{i:02d}",
            "topic": SLUG,
            "title": s["title"],
            "url": s["url"],
            "source_type": s["source_type"],
            "publisher": "",
            "official": s["official"],
            "captured_at": now_iso(),
            "notes": s["notes"],
        }
        for i, s in enumerate(SOURCES, 1)
    ]
    write_text(topic_dir / "manifest.yaml", manifest())
    write_json(topic_dir / "normalized" / "sources.json", records)
    write_text(topic_dir / "notes" / "source-links.md", source_links())
    write_text(vault_dir / "_index.md", index())
    write_text(vault_dir / "Reports" / "Professional Learning Report.md", report())
    write_text(vault_dir / "Sources" / "source-links.md", source_links())
    write_text(vault_dir / "DB" / "package-combinations.md", package_db())
    write_text(vault_dir / "DB" / "decision-matrix.md", decision_db())
    write_text(vault_dir / "Learning" / "korean-learning-links.md", learning_db())
    write_text(vault_dir / "_reports" / "validation.md", validation())
    write_text(run_dir / "collection-log.md", f"# Collection Log\n\n- Topic: {TOPIC}\n- Generated: {now_iso()}\n- Sources: {len(records)}")
    write_text(run_dir / "validation.md", f"# Validation\n\n- Sources: {len(records)}\n- Review status: needs-review")
    write_text(run_dir / "changes.md", f"# Changes\n\n- Generated package-level vault: `vault/topics/{SLUG}`\n- Synced external vault: `{EXTERNAL_ROOT / SLUG}`")
    dst = EXTERNAL_ROOT / SLUG
    if dst.exists():
        shutil.rmtree(dst)
    ensure_dir(dst.parent)
    shutil.copytree(vault_dir, dst)
    print(f"vault={vault_dir}")
    print(f"external={dst}")
    print(f"sources={len(records)}")


if __name__ == "__main__":
    run()
