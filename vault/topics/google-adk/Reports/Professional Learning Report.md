---
id: google-adk-report
type: report
topic: google-adk
title: "Google ADK와 Gemini 에이전트 개발 한국어 심화 학습 보고서"
aliases:
  - "Google ADK"
  - "Google ADK와 Gemini 에이전트 개발"
tags:
  - "report"
  - "learning"
  - "korean"
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T20:13:30+09:00
---

<!-- generated: Korean deepening update -->

# Google ADK와 Gemini 에이전트 개발 한국어 심화 학습 보고서

## 0. 요약

| 항목 | 내용 |
| --- | --- |
| 한 줄 결론 | Gemini 기반 에이전트를 MCP, A2A, Function Tool과 연결해 Google 생태계 자동화로 확장하기 좋습니다. |
| 학습 우선순위 | 먼저 공식 문서의 최소 예제를 실행하고, 한국어 자료는 이해 보조 자료로 사용합니다. |
| 실무 적용 방향 | 작은 PoC -> 실패 조건 기록 -> 배포/로그/권한/비용 기준 추가 순서가 안전합니다. |
| 현재 수집 상태 | 기존 소스 28개, 한국어 YouTube 후보 2개, 한국어 블로그 후보 5개 |
| 검증 주의 | 실패 링크 0개. 자동 수집 링크는 `needs-review` 기준입니다. |

## 1. 주제 개요

### 한국어 주제명

Google ADK와 Gemini 에이전트 개발

### 왜 알아야 하나

Gemini 기반 에이전트를 MCP, A2A, Function Tool과 연결해 Google 생태계 자동화로 확장하기 좋습니다.

### 먼저 이해할 용어

| 영어 기술 용어 | 한국어 설명 | 확인 방법 |
| --- | --- | --- |
| Agent Development Kit | 공식 문서 예제와 직접 연결해서 실습 | 운영 적용 전 실패 조건 기록 |
| Gemini | 공식 문서 예제와 직접 연결해서 실습 | 운영 적용 전 실패 조건 기록 |
| Function Tool | 공식 문서 예제와 직접 연결해서 실습 | 운영 적용 전 실패 조건 기록 |
| MCP | 공식 문서 예제와 직접 연결해서 실습 | 운영 적용 전 실패 조건 기록 |
| A2A | 공식 문서 예제와 직접 연결해서 실습 | 운영 적용 전 실패 조건 기록 |

## 2. 핵심 개념 정리

| 개념 | 핵심 질문 | 실무 판단 |
| --- | --- | --- |
| Agent Development Kit | Agent Development Kit이 어떤 문제를 해결하는가? | 공식 예제와 실제 업무 데이터로 검증 |
| Gemini | Gemini이 어떤 문제를 해결하는가? | 공식 예제와 실제 업무 데이터로 검증 |
| Function Tool | Function Tool이 어떤 문제를 해결하는가? | 공식 예제와 실제 업무 데이터로 검증 |
| MCP | MCP이 어떤 문제를 해결하는가? | 공식 예제와 실제 업무 데이터로 검증 |
| A2A | A2A이 어떤 문제를 해결하는가? | 공식 예제와 실제 업무 데이터로 검증 |

## 3. 구조 / 아키텍처 관점

```mermaid
flowchart LR
  A[공식 문서 확인] --> B[최소 예제 실행]
  B --> C[한국어 자료로 개념 보강]
  C --> D[업무 PoC 적용]
  D --> E[로그/검증/배포 기준 추가]
  E --> F[Obsidian에 판단 기준 누적]
```

실무에서는 Google ADK를 단독 도구로 외우기보다, 입력 데이터, 실행 흐름, 실패 처리, 로그, 배포 위치를 함께 봐야 합니다.

## 4. 방식별 비교

| 방식 | 구성 | 장점 | 주의점 | 추천 상황 |
| --- | --- | --- | --- | --- |
| 빠른 PoC | Google ADK 최소 예제 | 빠르게 감을 잡음 | 운영 품질 기준이 약함 | 학습 초반 |
| 실무 적용 | 공식 문서 기반 구현 | 버전 차이와 제약을 줄임 | 초기 시간이 더 듦 | 업무 도입 |
| 운영화 | 로그/검증/배포 자동화 포함 | 재현성과 유지보수에 강함 | 설계 비용이 큼 | 반복 업무 |

## 5. 실무 적용 관점

- 개인 학습: 공식 quickstart를 그대로 실행하고, 한국어 영상으로 흐름을 보강합니다.
- PoC: 작은 업무 데이터 하나를 정해 끝까지 연결합니다.
- 팀 적용: 코드 리뷰, 로그, 실패 케이스, 권한 정책을 같이 정합니다.
- 운영 적용: 자동화가 실패했을 때 사람이 개입할 지점을 반드시 둡니다.

## 6. 비교 매트릭스

| 평가 항목 | 낮은 성숙도 | 중간 성숙도 | 운영 성숙도 |
| --- | --- | --- | --- |
| 학습 | 튜토리얼 따라하기 | 공식 문서와 비교 | 팀 표준 문서화 |
| 구현 | 단일 예제 | 업무 PoC | 테스트/배포 자동화 |
| 검증 | 수동 확인 | 로그 확인 | 평가셋/체크리스트 운영 |
| 지식화 | 메모 | Obsidian 정리 | 재사용 가능한 판단 기준 |

## 7. 추천 아키텍처

```mermaid
flowchart TD
  A[Google ADK 공식 문서] --> B[한국어 보조 자료]
  B --> C[작은 실습]
  C --> D[업무 시나리오 적용]
  D --> E[검증 체크리스트]
  E --> F[Obsidian 한국어 지식 노트]
```

## 8. 구현 체크리스트

| 체크리스트 | 구분 |
| --- | --- |
| - [ ] Agent Development Kit | 필수 |
| - [ ] Gemini | 필수 |
| - [ ] Function Tool | 필수 |
| - [ ] MCP | 필수 |
| - [ ] A2A | 필수 |
| - [ ] 간단한 Gemini tool agent 만들기 | 실습 |
| - [ ] 외부 검색 도구 연결 | 실습 |
| - [ ] 멀티 에이전트 협업 예제 구성 | 실습 |

## 9. 단계별 학습 로드맵

| 단계 | 목표 | 완료 기준 |
| --- | --- | --- |
| 1단계 | 핵심 개념 이해 | 5문장으로 설명 가능 |
| 2단계 | 공식 예제 실행 | 로컬에서 성공 로그 확보 |
| 3단계 | 한국어 자료로 보강 | 헷갈린 개념을 Obsidian에 정리 |
| 4단계 | 업무 PoC 적용 | 작은 입력 -> 결과 산출까지 연결 |
| 5단계 | 운영 기준 추가 | 로그/검증/권한/비용 기준 작성 |

## 10. 한국어 YouTube 학습 링크

| 제목 | 링크 | 검증 | 메모 |
| --- | --- | --- | --- |
| ADK 완전정복! 문법부터 활용까지 단시간에 끝내기! (초보 ... | [링크](https://www.youtube.com/playlist?list=PLtHLUuRctkZllTZWvbhJFAumm-NF7D1nI) | OK | [ADK 강의] : Google Gemini 에이전트 콜백 마스터하기 (Agent, Model, Tool ... [ADK 강의]AI 에이전트 개발을 위한 ADK 환경 설정 및 기본 사용법 가이드. 조윤기. |
| 구글 ADK(Agent Development Kit) 튜토리얼 한글버전 - 1 | [링크](https://www.youtube.com/watch?v=ekIT7n4xiQY) | OK | 안녕하세요. 코딩 가이드 A입니다. 이번 영상에서는 ADK 튜토리얼을 같이 한번 따라가 보면서 익혀 보도록 할게요.요 튜토리얼 같은 경우에 제가 한글화를 해 놨어요.이 한글화 해 놓은 기터브는 제가 링크 댓글로 공유해 놓도록 하겠습니다. 그래서 여기 오픈인 콜랩 눌러서 들어가 주시면 콜랩으로 열 수가 있고요. 여기서 바로 사용하지 마시고 파일 들어가셔서 세이브 a c피인 드라이브 이거 누르셔서 각자 구글 드라이브로 복사에 가… |

## 11. 한국어 블로그 / 튜토리얼

| 제목 | 링크 | 검증 | 메모 |
| --- | --- | --- | --- |
| Gemini - Agent Development Kit (ADK) | [링크](https://adk.dev/agents/models/google-gemini/) | OK | ## Get started¶ The following code examples show a basic implementation for using Gemini models in your agents: ``` from google.adk.agents import LlmAgent from google.adk.agents import LlmAgent # --- Example using a stable Gemini Flash mod… |
| Agent Platform에서 ADK 및 Agents CLI로 에이전트 빌드  /  Gemini Enterprise Agent Platform  /  Google Cloud Documentation | [링크](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/quickstart-adk?hl=ko) | OK | 결과 에이전트 정의는 다음과 유사합니다. `root_agent = Agent( name="caveman_agent", model=Gemini(model="gemini-flash-latest"), instruction="""You are a text compressor. Convert verbose input text into short, simple summaries with a caveman-like tone. Rules:… |
| ADK 에이전트 공유  /  Gemini Enterprise  /  Google Cloud Documentation | [링크](https://docs.cloud.google.com/gemini/enterprise/docs/share-an-adk-agent?hl=ko) | OK | Google Cloud Documentation Google Cloud Documentation # ADK 에이전트 공유 컬렉션을 사용해 정리하기 내 환경설정을 기준으로 콘텐츠를 저장하고 분류하세요. 이 페이지에서는 사용자와 ADK 에이전트를 공유하여 Gemini Enterprise 앱에서 에이전트에 액세스하고 에이전트를 보는 방법을 설명합니다. ## 시작하기 전에 ADK 에이전트를 공유하려면 다음을 수행하세요. 기존 Gem… |
| 한 번에 끝내는 AI 에이전트 개발 올인원 (w. LangGraph, Google ADK ... | [링크](https://www.inflearn.com/course/%ED%95%9C-%EB%B2%88%EC%97%90-%EB%81%9D%EB%82%B4%EB%8A%94-ai-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-%EA%B0%9C%EB%B0%9C?cid=338838&srsltid=AfmBOorVlYgOrUmWPo4j6BaaGxFsHYe8c9KsW2Am5emIDD9kD-4pRpUs) | OK | Google ADK (Agent Development Kit) Develop hierarchical advanced agents with Google's latest agent development kit. ### 7 Practical Agent Projects 🤖 AI Chatbot Agent - ChatGPT Clone Development (Basic Single Agent) 📰 News Briefing Agent - … |
| 차세대 에이전트를 가동하는 Gemini Enterprise Agent Platform 발표 | [링크](https://cloud.google.com/blog/ko/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform) | OK | ### AI 에이전트 구축 (Build AI agents) 개발자부터 비즈니스 사용자까지 모든 인원이 에이전트를 대규모로 구축하고 배포할 수 있도록 지원하여 에이전트를 쉽고 빠르게 제작하세요. 더 똑똑한 에이전트를 더 빠르게 구축하기 ADK의 대대적인 업그레이드: 매달 6조 개 이상의 토큰이 ADK를 통해 Gemini 모델에서 처리됩니다. 에이전트를 하위 에이전트 네트워크로 구성하여 더욱 강력한 추론 능력을 확보하세요. 이 … |

## 12. 실습 과제

| 순서 | 실습 | 완료 기준 |
| --- | --- | --- |
| 1 | 간단한 Gemini tool agent 만들기 | 실행 결과와 오류를 Obsidian에 기록 |
| 2 | 외부 검색 도구 연결 | 실행 결과와 오류를 Obsidian에 기록 |
| 3 | 멀티 에이전트 협업 예제 구성 | 실행 결과와 오류를 Obsidian에 기록 |

## 13. 자동화 적용 아이디어

| 자동화 | 입력 | 출력 |
| --- | --- | --- |
| 학습 링크 점검 | 한국어 YouTube/블로그 URL | 최신성 검토 목록 |
| PoC 실행 로그 수집 | 실행 명령과 오류 | Obsidian troubleshooting 노트 |
| 보고서 갱신 | 공식 문서 변경/새 링크 | 한국어 심화 보고서 업데이트 |

## 14. 최종 요약

1. Google ADK와 Gemini 에이전트 개발는 Gemini 기반 에이전트를 MCP, A2A, Function Tool과 연결해 Google 생태계 자동화로 확장하기 좋습니다.
2. 한국어 자료는 진입 장벽을 낮추는 보조 자료로 사용합니다.
3. 최종 판단은 공식 문서와 직접 실행 결과로 합니다.
4. 실습은 작은 PoC부터 시작하고 실패 조건을 반드시 기록합니다.
5. 결과는 Obsidian에 누적해 다음 프로젝트의 판단 기준으로 재사용합니다.

### 실행 우선순위

1. 공식 quickstart 실행
2. 한국어 YouTube 1개와 블로그 1개로 개념 보강
3. 간단한 Gemini tool agent 만들기
4. 실패 로그와 해결 과정을 Obsidian에 기록
5. 다음 연관 주제와 연결

## 품질 체크리스트

| 항목 | 상태 |
| --- | --- |
| 한국어 제목/본문 | 완료 |
| 영어 기술 용어 + 한국어 설명 | 완료 |
| 한국어 YouTube 우선 후보 | 2개 |
| 한국어 블로그 우선 후보 | 5개 |
| Mermaid 다이어그램 | 포함 |
| 실행 우선순위 | 포함 |
| 검토 상태 | needs-review |
