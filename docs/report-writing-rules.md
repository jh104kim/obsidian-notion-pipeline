# Report Writing Rules

## Language and Style

- Write reports in Korean.
- Include English technical terms with Korean explanations.
- Structure the learning flow from beginner to intermediate to advanced.
- Prioritize practical judgment criteria over simple conceptual explanation.
- Use tables, checklists, and Mermaid diagrams.
- Clearly mark uncertain content as an assumption.
- Mark old or unverifiable materials as `구버전 기준 가능성 있음` or `최신성 검토 필요`.
- Never invent fake links.
- End with a clear execution priority list.

## Source Rules

- Prioritize official documentation as reference material.
- Search for real YouTube learning links before adding them.
- Prioritize Korean YouTube videos when available.
- If Korean videos are insufficient, include English official, conference, or hands-on videos.
- Check whether GitHub examples are actively maintained when possible.
- If GitHub maintenance cannot be verified automatically, write `assumption: 추가 검토 필요`.

## Required Report Structure

Every topic report must be titled:

```text
{{TOPIC}} Professional Learning Report
```

Required sections:

1. `0. Executive Summary`
2. `1. 주제 개요`
3. `2. 핵심 개념 정리`
4. `3. 아키텍처 / 구조 분석`
5. `4. 방식별 비교`
6. `5. 실무 적용 관점`
7. `6. 비교 매트릭스`
8. `7. 추천 아키텍처`
9. `8. 구현 체크리스트`
10. `9. 단계별 학습 로드맵`
11. `10. YouTube 학습 링크`
12. `11. 참고 자료`
13. `12. 실습 과제`
14. `13. 자동화 적용 아이디어`
15. `14. 최종 요약`
16. `Quality Checklist`

## Required Elements

- Executive summary table with one-line conclusion, importance, practical applicability, difficulty, prerequisites, and learning direction.
- Definition, background, problem, difference from previous approaches, related frameworks, 5-10 keywords, and reason the technology is needed.
- Core concept table, component table, beginner analogy, and glossary.
- Mermaid diagram covering data flow and control flow.
- Comparison of 2-4 approaches with benefits, drawbacks, risks, suitable cases, and cases to avoid.
- Personal learning, PoC, enterprise, and internal-work application perspectives.
- Comparison matrix and recommendations for beginner, PoC, long-term operation, and methods to avoid.
- Personal, PoC, and production architecture recommendations.
- Required, advanced, and failure-prevention checklists.
- Step-by-step learning roadmap.
- Real YouTube learning links table.
- Official docs, GitHub examples, technical blogs, and papers/whitepapers sections.
- Beginner, intermediate, advanced, and practical work assignments.
- Automation application idea table.
- Final 5-line summary, top 3 concepts, first practice, 3 cautions, 3 next topics, and execution priorities.

## Automation Mapping

The pipeline must reuse the same professional learning report Markdown for:

- `vault/topics/{topic-slug}/Reports/Professional Learning Report.md`
- `F:\ai-app-dev\01-harness\Topic_{topic-slug}_{yyyymmdd}.html`
- `runs/{date}-{topic-slug}/notion-upload.md`

This keeps the Obsidian, HTML, and Notion outputs structurally consistent.
