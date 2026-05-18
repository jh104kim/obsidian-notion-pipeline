---
id: langsmith-langfuse-phoenix-concept
type: concept
topic: langsmith-langfuse-phoenix
title: "LangSmith Langfuse Phoenix 관측과 평가 운영 패턴"
aliases:
  - "LangSmith Langfuse Phoenix"
  - "LangSmith Langfuse Phoenix 관측과 평가"
tags:
  - "operating-patterns"
  - "korean"
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T20:13:31+09:00
---

<!-- generated: Korean deepening update -->

# LangSmith Langfuse Phoenix 관측과 평가 운영 패턴

## 실무 적용 패턴

| 패턴 | 확인할 점 |
| --- | --- |
| RAG 실행 trace 저장 | 작은 예제로 검증하고 실패 조건을 기록 |
| 정답셋 기반 평가 | 작은 예제로 검증하고 실패 조건을 기록 |
| 실패 케이스를 개선 backlog로 전환 | 작은 예제로 검증하고 실패 조건을 기록 |

## 피해야 할 패턴

- 공식 문서 확인 없이 블로그 예제만 따라 하는 방식
- 버전 차이를 확인하지 않고 오래된 튜토리얼을 그대로 적용하는 방식
- 배포/로그/권한/비용 기준 없이 PoC를 운영으로 넘기는 방식

## 완료 기준

- 최소 예제를 실행했다.
- 한국어 보조 자료와 공식 문서의 차이를 확인했다.
- Obsidian 보고서에 판단 기준과 다음 실습을 기록했다.
