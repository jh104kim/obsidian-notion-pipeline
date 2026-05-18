# Google ADK Professional Learning Report

## 0. Executive Summary

| 항목 | 내용 |
| --- | --- |
| 한 줄 결론 | Google ADK은 공식 자료와 검증된 예제를 먼저 보고, 작은 PoC로 판단 기준을 만든 뒤 운영화하는 방식이 안전합니다. |
| 중요성 | 수집 소스 28개 중 공식/1차 자료 6개를 기준으로 판단할 수 있어, 단순 북마크보다 재사용 가능한 지식 자산에 가깝습니다. |
| 실무 적용성 | 공식 문서 우선, 커뮤니티 자료 분리, GitHub/YouTube 품질 검증 후 실무 적용을 추천합니다. |
| 난이도 | 초급 / 중급 / 고급 |
| 선행 지식 | Markdown, 파일/폴더 구조, 링크 기반 문서화, 기본 검색 습관 |
| 추천 학습 방향 | 공식 문서 확인 -> 핵심 기능 실습 -> 자동화 적용 -> 운영 기준 정립 |

## 1. 주제 개요

- **정의**: `Google ADK`은 수집한 자료를 공식 문서와 검증 가능한 학습 자료 중심으로 정리해 실무 적용 기준까지 만드는 학습/운영 단위입니다.
- **등장 배경**: 도구와 프레임워크가 빠르게 변하면서 단순 개념 요약보다 출처 기반 학습, 실습, 운영 판단 기준이 중요해졌습니다.
- **해결하려는 문제**: 흩어진 문서, 영상, 예제, 블로그를 한곳에 모아 신뢰도와 실행 우선순위를 판단하기 어렵다는 문제를 해결합니다.
- **기존 방식과의 차이**: 단순 북마크가 아니라 공식 자료 우선, YouTube 실링크 검증, GitHub 예제 유지보수 확인, 실무 체크리스트를 함께 제공합니다.
- **관련 기술/프레임워크**: Markdown, Obsidian, Notion, Tavily, Firecrawl, MCP, GitHub, Mermaid, LLM.
- **핵심 키워드**: 공식 문서, 실습, 자동화, 출처, vault, 보고서, RAG, MCP, 검증, 운영.
- **왜 필요한가?**: 학습 내용을 실제 업무에 적용하려면 개념보다 판단 기준, 검증 기준, 실행 순서가 더 중요하기 때문입니다.

### 1.1 Source-grounded 판단 근거

아래 표는 `sources.json`의 notes와 검증 산출물을 보고서에 직접 반영한 것입니다. 이 표가 비어 있거나 일반 문장만 남는다면 수집 품질이 부족하다는 신호입니다.

| 자료 | 도메인 | 분류 | 수집 notes에서 뽑은 신호 |
| --- | --- | --- | --- |
| Agent Development Kit: Making it easy to build multi-agent applications<br>            <br>            <br>            - Google Developers Blog | developers.googleblog.com | 공식/1차 | Explore the Code: Official ADK Documentation. The world of AI is rapidly moving beyond single-purpose models towards intelligent, autonomous multi-agent systems. Building these mu… |
| A Developer's Guide to Multi-Agent Systems with ADK - Google Cloud | cloud.google.com | 공식/1차 | Together, these concepts make your multi-agent systems not just structured, but truly collaborative, flexible, and intelligent. Now you have the foundational knowledge to start bu… |
| Introducing the Developer Knowledge API and MCP Server - Google Developers Blog | developers.googleblog.com | 공식/1차 | ### What’s next? This preview release focuses on providing high-quality, unstructured Markdown. As we move toward general availability, we plan to add support for structured conte… |
| Developer’s guide to multi-agent patterns in ADK<br>            <br>            <br>            - Google Developers Blog | developers.googleblog.com | 공식/1차 | ### A few pro-tips before you start: State management is vital: In ADK, session.state is your whiteboard. Use descriptive keys when using output\_key so downstream agents know exa… |
| Developer's Guide to Building ADK Agents with Skills | developers.googleblog.com | 공식/1차 | `description` ## Get started Ready to build your own skill factory? Check out the ADK Skills documentation to understand `SkillToolset` and progressive disclosure, and clone the G… |
| Developer’s Guide to AI Agent Protocols | developers.googleblog.com | 공식/1차 | ## Get Started Now Every code sample in this post uses ADK. Set up your first agent, connect it to an MCP server, and start adding protocols from there. Browse the ADK Integration… |
| Agent Development Kit  |  Gemini Enterprise Agent Platform  |  Google Cloud Documentation | docs.cloud.google.com | community | ADK provides developers with a comprehensive suite of tools to build, run, evaluate, and scale AI architectures. Users can leverage flexible orchestration to define predictable pi… |
| Agent Development Kit  |  Gemini Enterprise Agent Platform  |  Google Cloud Documentation | docs.cloud.google.com | community | ADK provides developers with a comprehensive suite of tools to build, run, evaluate, and scale AI architectures. Users can leverage flexible orchestration to define predictable pi… |

### 1.2 품질 검증 반영

| 검증 항목 | 결과 | 실무 판단 |
| --- | --- | --- |
| URL 생존성 | 28개 확인 / 실패 0개 | 실패 링크는 보고서 추천 자료에서 제외하거나 `최신성 검토 필요`로 표시 |
| GitHub 유지보수 | 2개 중 active 2개 | active repo만 실습 후보로 우선 검토 |
| YouTube 메타데이터 | 9개 확인 / Data API 0개 | Data API 실패 시 업로드 날짜는 확정하지 않음 |

## 2. 핵심 개념 정리

### 2.1 핵심 개념

| 개념 | 설명 | 실무적 의미 |
| --- | --- | --- |
| Source Provenance | 출처와 근거 기록 | 보고서 신뢰도와 검토 가능성을 보장 |
| Vault | Obsidian 지식 저장소 | 주제별 자료를 독립적으로 관리 |
| Quality Gate | 링크/최신성/유지보수 검증 | 자동 보고서의 과신을 줄임 |
| Report Package | Markdown/HTML/Notion 산출물 묶음 | 재실행과 재업로드를 쉽게 함 |

### 2.2 구성 요소

| 구성 요소 | 역할 | 입력 | 출력 |
| --- | --- | --- | --- |
| 수집기 | 공식 문서/영상/예제 검색 | 주제, 검색 정책 | source records |
| 정규화기 | 자료를 공통 스키마로 정리 | source records | quality JSON |
| Vault Builder | Obsidian Markdown 생성 | sources, templates | topic vault |
| Publisher | HTML/Notion 산출물 생성 | report markdown | HTML, Notion page |

### 2.3 쉬운 비유

`Google ADK`은 도서관을 새로 짓는 일보다 사서의 업무 규칙을 정하는 일에 가깝습니다. 원문 자료는 서고에 보존하고, LLM은 사서처럼 요약 카드와 연결 색인을 만들며, Obsidian은 사람이 서가를 돌아다니며 검토하는 열람실 역할을 합니다.

### 2.4 용어 사전

| 용어 | 의미 | 관련 개념 |
| --- | --- | --- |
| RAG | Retrieval-Augmented Generation, 검색 기반 생성 | LLM, 벡터 검색 |
| MCP | Model Context Protocol, 외부 도구 연결 규약 | Notion, Firecrawl, Slack |
| Frontmatter | Markdown 상단 메타데이터 | YAML, provenance |
| Mermaid | 텍스트로 다이어그램을 그리는 문법 | 아키텍처 문서화 |

## 3. 아키텍처 / 구조 분석

### 전체 구조

```mermaid
flowchart TD
  A["주제 입력"] --> B["Tavily/웹 수집"]
  B --> C["공식 문서 우선 분류"]
  B --> D["YouTube/GitHub/블로그 후보 분류"]
  C --> E["sources/topics/google-adk"]
  D --> E
  E --> F["vault/topics/google-adk"]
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

| 비교 항목 | 방식 A: 수동 정리 | 방식 B: 반자동 수집 | 방식 C: 자동 보고서 | 추천 |
| --- | --- | --- | --- | --- |
| 구현 난이도 | 낮음 | 중간 | 높음 | PoC는 방식 B |
| 확장성 | 낮음 | 중간 | 높음 | 장기 운영은 방식 C |
| 보안성 | 사용자 관리 | 키/권한 필요 | 감사 로그 필요 | 민감 데이터는 방식 B부터 |
| 운영성 | 개인 의존 | 로그 일부 | 재실행 가능 | 운영은 방식 C |
| 비용 | 낮음 | 중간 | 중간~높음 | 초기엔 방식 B |
| 학습 난이도 | 낮음 | 중간 | 높음 | 초보자는 방식 A |
| 유지보수성 | 낮음 | 중간 | 높음 | 템플릿화 필요 |
| 추천 상황 | 개인 학습 | 팀 PoC | 반복 보고 | 단계적 전환 |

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

| 단계 | 목표 | 학습 내용 | 완료 기준 |
| --- | --- | --- | --- |
| 1단계 | 개념 이해 | 공식 문서와 핵심 용어 확인 | 주제를 5문장으로 설명 |
| 2단계 | 공식 문서 학습 | 주요 기능과 제한사항 확인 | 공식 링크 3개 이상 정리 |
| 3단계 | 예제 실행 | 최소 예제 또는 튜토리얼 수행 | 작동 결과 캡처 |
| 4단계 | 미니 프로젝트 | 작은 업무 시나리오에 적용 | 재사용 가능한 산출물 생성 |
| 5단계 | 실무 확장 | 권한/로그/비용/운영 기준 추가 | 운영 체크리스트 완성 |

## 10. YouTube 학습 링크

| 구분 | 제목 | 링크 | 추천 이유 |
| --- | --- | --- | --- |
| 한국어 입문 | 구글 ADK(Agent Development Kit) 튜토리얼 한글버전 - 1 | [링크](https://www.youtube.com/watch?v=ekIT7n4xiQY) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 한국어 실습 | ADK 완전정복! 문법부터 활용까지 단시간에 끝내기! (초보 ... | [링크](https://www.youtube.com/playlist?list=PLtHLUuRctkZllTZWvbhJFAumm-NF7D1nI) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 영어 공식 | Google Agent Development Kit (ADK) for Beginners - YouTube | [링크](https://www.youtube.com/playlist?list=PL2sQdFoGnLIjoGQuK_jF92YOB-9iJAAlW) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 실무 사례 | Google ADK Tutorial: Build Multi-Agent AI Systems from Scratch | [링크](https://www.youtube.com/watch?v=wgOCzHXKw4c) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 고급 학습 | 수집 부족 | - | 추가 검색 필요. 링크를 임의 생성하지 않음 |

> 불확실성 표시: 검색 결과에 업로드 날짜가 충분히 드러나지 않는 영상은 최신성 검토가 필요합니다. 오래된 자료로 확인되면 “구버전 기준 가능성 있음”으로 표시해야 합니다.

## 11. 참고 자료

### 11.1 공식 문서

| 자료명 | 링크 | 핵심 내용 |
| --- | --- | --- |
| Agent Development Kit: Making it easy to build multi-agent applications<br>            <br>            <br>            - Google Developers Blog | [링크](https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/) | 공식/1차 자료로 우선 검토 |
| A Developer's Guide to Multi-Agent Systems with ADK - Google Cloud | [링크](https://cloud.google.com/blog/topics/developers-practitioners/building-collaborative-ai-a-developers-guide-to-multi-agent-systems-with-adk) | 공식/1차 자료로 우선 검토 |
| Introducing the Developer Knowledge API and MCP Server - Google Developers Blog | [링크](https://developers.googleblog.com/introducing-the-developer-knowledge-api-and-mcp-server/) | 공식/1차 자료로 우선 검토 |
| Developer’s guide to multi-agent patterns in ADK<br>            <br>            <br>            - Google Developers Blog | [링크](https://developers.googleblog.com/developers-guide-to-multi-agent-patterns-in-adk/) | 공식/1차 자료로 우선 검토 |
| Developer's Guide to Building ADK Agents with Skills | [링크](https://developers.googleblog.com/developers-guide-to-building-adk-agents-with-skills/) | 공식/1차 자료로 우선 검토 |
| Developer’s Guide to AI Agent Protocols | [링크](https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/) | 공식/1차 자료로 우선 검토 |

### 11.2 GitHub 예제

| 저장소 | 링크 | 활용 목적 |
| --- | --- | --- |
| GitHub - google/adk-python: An open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control. · GitHub | [링크](https://github.com/google/adk-python) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |
| GitHub - google/adk-web: Agent Development Kit Web (adk web) is the built-in developer UI that is integrated with Agent Development Kit for easier agent development and debugging. · GitHub | [링크](https://github.com/google/adk-web) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |

> GitHub 예제는 가능하면 최근 commit, release, issue 응답 여부를 확인해야 합니다. 현재 자동 보고서는 검색 결과 기반이므로 유지보수 상태는 `assumption: 추가 검토 필요`입니다.

### 11.3 기술 블로그

| 제목 | 링크 | 요약 |
| --- | --- | --- |
| Agent Development Kit  |  Gemini Enterprise Agent Platform  |  Google Cloud Documentation | [링크](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Agent Development Kit  |  Gemini Enterprise Agent Platform  |  Google Cloud Documentation | [링크](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-development-kit/overview) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Android SDK guide  |  Google Cloud Contact Center as a Service  |  Google Cloud Documentation | [링크](https://docs.cloud.google.com/contact-center/ccai-platform/docs/android-sdk-guide) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Get started with the Live API using ADK  |  Generative AI on Vertex AI  |  Google Cloud Documentation | [링크](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/live-api/get-started-adk) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| ADK 단기집중과정 - 초보자부터 전문가까지  |  Google Codelabs | [링크](https://codelabs.developers.google.com/onramp/instructions?hl=ko) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Android 빠른 시작  |  YouTube Data API  |  Google for Developers | [링크](https://developers.google.com/youtube/v3/quickstart/android?hl=ko) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| 교육  |  Get started  |  Android Developers | [링크](https://developer.android.com/courses?hl=ko) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| See Build & Deploy ADK Agents on Cloud Run (Hands-On Webinar) at Google Developer Groups GDG on Campus Maharishi Markandeshwar (Deemed to be University) - Mullana, India | [링크](https://gdg.community.dev/events/details/google-gdg-on-campus-maharishi-markandeshwar-deemed-to-be-university-mullana-india-presents-build-amp-deploy-adk-agents-on-cloud-run-hands-on-webinar/) | 커뮤니티 자료. 구버전 기준 가능성 있음 |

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

- **목표**: 작은 업무 시나리오에 `Google ADK` 적용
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

| 자동화 대상 | 설명 | 필요한 도구 | 난이도 | 기대 효과 |
| --- | --- | --- | --- | --- |
| 기술 문서 RAG | 문서와 출처를 vault로 모아 검색 기반 답변 생성 | Obsidian, MCP, LLM | 중급 | 검색/답변 품질 향상 |
| 경쟁사 분석 자동화 | 공식 문서와 블로그를 주기적으로 수집 | Tavily, Firecrawl | 중급 | 리서치 시간 단축 |
| 보고서 자동 생성 | 주제별 HTML/Notion 보고서 생성 | pipeline, Notion MCP | 중급 | 반복 보고 자동화 |
| 품질 점검 자동화 | 출처/링크/frontmatter 검증 | validator | 초급 | 검토 누락 감소 |
| 에이전트 기반 업무 분담 | 수집/정규화/리뷰 역할 분리 | Codex subagents | 고급 | 복잡 작업 병렬화 |

## 14. 최종 요약

### 핵심 요약 5줄

1. `Google ADK` 학습은 공식 문서 중심으로 시작해야 합니다.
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

- [x] `Google ADK`의 정의가 명확한가?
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

- Repo vault: `F:\ai-app-dev\03-obsidian-notion\vault\topics\google-adk`
- External vault root: `F:\ai-obsidian\지식창고`
- HTML report: `F:\ai-app-dev\01-harness\Topic_google-adk_20260518.html`
- Run log: `F:\ai-app-dev\03-obsidian-notion\runs\2026-05-18-google-adk`
- Review status: `needs-review`

## Hyperframe Dynamic HTML Report

<!-- hyperframe-report-link -->

- Hyperframe HTML: `F:\ai-app-dev\01-harness\Hyperframe_google-adk_20260518.html`
- Hyperframe Public URL: 미설정
- Static HTML: `F:\ai-app-dev\01-harness\Topic_google-adk_20260518.html`
- 용도: Notion 업로드 전 Markdown 보고서를 동적 슬라이드형 HTML로 변환한 검토 산출물입니다.
- 참고: Public URL이 설정된 경우 Notion embed block으로 삽입할 수 있습니다. 미설정 상태에서는 로컬 파일 경로만 보존합니다.
