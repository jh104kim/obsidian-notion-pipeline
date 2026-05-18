---
id: fullstack-framework-package-map-decision-db
type: database
topic: fullstack-framework-package-map
title: "상황별 선택 DB"
aliases: []
tags:
  - "db"
  - "decision"
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T20:21:51+09:00
---

<!-- generated: package-level fullstack framework map -->

# 상황별 선택 DB

| 판단 축 | 추천 조합 | 초기 속도 | 확장성 | 운영 복잡도 |
| --- | --- | --- | --- | --- |
| MVP 속도 | Next.js + Supabase SDK + Vercel | 높음 | 낮음 | 낮음 |
| SaaS 균형 | Next.js + Supabase + Prisma + Vercel | 높음 | 중간 | 중간 |
| AI/RAG | Next.js + FastAPI + PostgreSQL + Vector DB | 중간 | 높음 | 중간 |
| 대형 백엔드 | Next.js + NestJS + PostgreSQL | 중간 | 높음 | 높음 |
| 콘텐츠 | Astro + CMS/Markdown | 높음 | 낮음 | 낮음 |
| 백엔드 중심 | Laravel + Inertia | 중간 | 중간 | 중간 |
