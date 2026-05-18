---
id: fullstack-framework-package-map-package-db
type: database
topic: fullstack-framework-package-map
title: "패키지 조합 DB"
aliases: []
tags:
  - "db"
  - "fullstack"
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T20:21:51+09:00
---

<!-- generated: package-level fullstack framework map -->

# 패키지 조합 DB

| 분류 | 패키지 | 추천 상황 | 핵심 장점 | 주의점 |
| --- | --- | --- | --- | --- |
| 기준 조합 | Next.js + TypeScript + Tailwind CSS + shadcn/ui + Supabase + Prisma + Vercel | SaaS, 관리자, AI 웹앱 | 가장 범용적이고 학습 투자 대비 재사용성이 높음 | App Router/RSC/Server Actions 개념이 필요 |
| 빠른 MVP | Next.js + Supabase SDK + Vercel | 로그인, CRUD, 파일 업로드 | Prisma 없이 빠르게 구현 가능 | 복잡한 DB 모델링에는 약함 |
| 모바일/실시간 | Next.js + Firebase + Vercel | 채팅, 알림, 모바일 앱 연동 | Auth/Firestore/Storage 진입이 빠름 | 관계형 데이터에는 부적합 |
| DB 중심 SQL | Next.js + Neon/PlanetScale + Prisma + Vercel | 주문, 재고, 결제, 권한 | DB branching/migration workflow에 강함 | Auth/Storage는 별도 설계 |
| 타입 안정 API | Next.js + tRPC + Prisma + PostgreSQL | 내부 관리자, BFF, 팀 생산성 | 프론트/백엔드 타입 공유가 강함 | 외부 공개 REST API에는 덜 자연스러움 |
| 대형 백엔드 | Next.js + NestJS + PostgreSQL | 엔터프라이즈, 복잡한 권한/API | 백엔드 구조와 책임 분리가 명확함 | 초기 개발량이 큼 |
| Vue 풀스택 | Nuxt + Supabase + Prisma | Vue 팀, Vue 기반 서비스 | Nuxt/Nitro로 풀스택 구성이 가능 | React 생태계 자료와는 분리 |
| 경량 앱 | SvelteKit + Supabase | 작은 앱, 개인 프로젝트 | 코드량이 적고 빠름 | 기업 채택과 자료량은 React보다 적음 |
| 콘텐츠 사이트 | Astro + CMS/Markdown + Supabase | 블로그, 문서, 랜딩 | Island Architecture로 빠른 정적 사이트에 강함 | 복잡한 앱 상태에는 별도 설계 필요 |
| 웹 표준 폼 | Remix/React Router + Prisma | 폼/액션 중심 앱 | loader/action 흐름이 명확함 | Next.js 대비 국내 자료가 적음 |
| 백엔드 중심 업무 | Laravel + Inertia + Vue/React | ERP, 관리자, 업무 시스템 | 서버 중심 권한/CRUD에 강함 | JS 풀스택 일관성은 낮음 |

## Dataview 사용 메모

이 파일은 Obsidian에서 표 기반 DB처럼 읽기 위한 generated note입니다. 패키지 조합을 실제 프로젝트에 적용한 뒤에는 별도 hand-authored note로 결정 기록을 남기세요.
