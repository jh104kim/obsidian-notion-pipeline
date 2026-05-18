# MCP Professional Learning Report

## 0. Executive Summary

| 항목 | 내용 |
| --- | --- |
| 한 줄 결론 | Codex 자동화는 한 번짜리 프롬프트가 아니라 AGENTS.md, Skills, run log, 검증 명령, 리뷰 큐를 갖춘 반복 실행 시스템으로 설계해야 합니다. |
| 중요성 | 수집 소스 29개 중 공식/1차 자료 4개를 기준으로 판단할 수 있어, 단순 북마크보다 재사용 가능한 지식 자산에 가깝습니다. |
| 실무 적용성 | 처음에는 CLI에서 단일 repo 작업을 자동화하고, 반복 패턴이 보이면 Skills와 AGENTS.md로 표준화한 뒤, 일정 실행이 필요한 작업만 Codex Automations 또는 외부 스케줄러로 올리는 방식을 추천합니다. |
| 난이도 | 초급 / 중급 / 고급 |
| 선행 지식 | Markdown, 파일/폴더 구조, 링크 기반 문서화, 기본 검색 습관 |
| 추천 학습 방향 | 공식 문서 확인 -> 핵심 기능 실습 -> 자동화 적용 -> 운영 기준 정립 |

## 1. 주제 개요

- **정의**: Codex 자동화 workflow는 반복 가능한 업무를 `입력 소스 -> 작업 지시 -> 도구 실행 -> 산출물 검증 -> 리뷰/배포`의 루프로 분해하고, Codex CLI/IDE/앱/클라우드 작업, Skills, Automations, GitHub review를 상황별로 조합하는 운영 방식입니다.
- **등장 배경**: 도구와 프레임워크가 빠르게 변하면서 단순 개념 요약보다 출처 기반 학습, 실습, 운영 판단 기준이 중요해졌습니다.
- **해결하려는 문제**: 사람이 매번 같은 리서치, 코드 수정, 보고서 작성, 테스트, PR 리뷰를 손으로 반복하면 맥락 손실과 품질 편차가 커집니다. Codex workflow는 반복 업무를 명령/스킬/검증 기준으로 고정해 재실행 가능한 작업 단위로 바꾸는 데 초점이 있습니다.
- **기존 방식과의 차이**: 단순 북마크가 아니라 공식 자료 우선, YouTube 실링크 검증, GitHub 예제 유지보수 확인, 실무 체크리스트를 함께 제공합니다.
- **관련 기술/프레임워크**: Markdown, Obsidian, Notion, Tavily, Firecrawl, MCP, GitHub, Mermaid, LLM.
- **핵심 키워드**: 공식 문서, 실습, 자동화, 출처, vault, 보고서, RAG, MCP, 검증, 운영.
- **왜 필요한가?**: 학습 내용을 실제 업무에 적용하려면 개념보다 판단 기준, 검증 기준, 실행 순서가 더 중요하기 때문입니다.

### 1.1 Source-grounded 판단 근거

아래 표는 `sources.json`의 notes와 검증 산출물을 보고서에 직접 반영한 것입니다. 이 표가 비어 있거나 일반 문장만 남는다면 수집 품질이 부족하다는 신호입니다.

| 자료 | 도메인 | 분류 | 수집 notes에서 뽑은 신호 |
| --- | --- | --- | --- |
| What is the Model Context Protocol (MCP)? - Model Context Protocol | docs.anthropic.com | 공식/1차 | light logo dark logo ##### Get started ##### About MCP ##### Develop with MCP ##### Developer tools ##### Examples # What is the Model Context Protocol (MCP)? ## Documentation Ind… |
| Introducing the Model Context Protocol - Anthropic | anthropic.com | 공식/1차 | Claude 3.5 Sonnet is adept at quickly building MCP server implementations, making it easy for organizations and individuals to rapidly connect their most important datasets with a… |
| What is Model Context Protocol (MCP)? A guide | Google Cloud | cloud.google.com | 공식/1차 | 1. Request and tool discovery:The LLM understands it cannot access a database or send emails on its own. It uses the MCP client to search for available tools, where it finds two r… |
| Docs MCP - OpenAI Developers | developers.openai.com | 공식/1차 | Changelog Feature Maturity Open Source Home Apps SDK Commerce Home Quickstart ### Core Concepts MCP Apps in ChatGPT MCP Server UX principles UI guidelines ### Plan Research use ca… |
| Introducing the Model Context Protocol - Anthropic | anthropic.com | community | To start building: Install pre-built MCP servers through the Claude Desktop app Follow our quickstart guide to build your first MCP server Contribute to our open-source repositori… |
| MCP 실전 활용 & 서버 개발 핵심 가이드 - 경제 경영 | wikidocs.net | community | 개발 입문) 외우지 않는 기억법) 요점 정리의 기술) 요즘 바이브 코딩 깃허브 코파일럿 31가지 프로그램 만들기) 원하는 성적을 만드는 최소한의 노트정리) 월 천만 원 수익화 계정 만드는 SNS 마케팅 & 브랜딩) 웹마케팅 혁명) 위대한 시크릿) 유스트림) 유튜브 시크릿(Youtube Secrets)) 유튜브, 제국의 … |
| YouTube in Korean - Learn the language through these videos | 90daykorean.com | community | ### Make use of captions Take advantage of the closed captioning option on the videos, as well. It still hasn’t been developed to a level that wouldn’t leave you scratching your h… |
| Workflow Automation with MCP for Everyone - Learning MCP (Model Context Protocol) Applications through Various Examples (feat. Cursor) Course | AISchool - Inflearn | inflearn.com | community | Section 1. Lesson 1 - MCP Basics 4 lectures ∙ (58min) 1. MCP (Model Context Protocol) is 04:46 2. Claude Desktop Installation & Node.js Installation & Connecting Claude to Filesys… |

### 1.2 품질 검증 반영

| 검증 항목 | 결과 | 실무 판단 |
| --- | --- | --- |
| URL 생존성 | 29개 확인 / 실패 1개 | 실패 링크는 보고서 추천 자료에서 제외하거나 `최신성 검토 필요`로 표시 |
| GitHub 유지보수 | 7개 중 active 6개 | active repo만 실습 후보로 우선 검토 |
| YouTube 메타데이터 | 7개 확인 / Data API 0개 | Data API 실패 시 업로드 날짜는 확정하지 않음 |

## 2. 핵심 개념 정리

### 2.1 핵심 개념

| 개념 | 설명 | 실무적 의미 |
| --- | --- | --- |
| AGENTS.md | repo별 작업 규칙과 품질 기준을 Codex에 전달하는 운영 계약 | 반복 작업의 스타일, 금지사항, 검증 명령을 고정 |
| Skill | 특정 업무 지식, 템플릿, 스크립트를 패키징한 Codex 확장 단위 | 보고서 생성, PR 리뷰, 배포 점검 같은 반복 업무를 표준화 |
| Automation | 정해진 조건이나 일정에 따라 Codex가 백그라운드 작업을 수행하는 방식 | 정기 리포트, 이슈 triage, CI 실패 요약에 적합 |
| Worktree/Cloud task | 격리된 작업 공간에서 병렬로 변경을 만들고 리뷰하는 실행 단위 | 여러 실험이나 PR 후보를 충돌 없이 병렬 처리 |
| Human review gate | Codex 결과를 사람이 승인/수정/병합하는 단계 | 자동화 과신을 막고 운영 리스크를 낮춤 |

### 2.2 구성 요소

| 구성 요소 | 역할 | 입력 | 출력 |
| --- | --- | --- | --- |
| Input layer | 문서, 이슈, Slack, Notion, 코드, 로그를 작업 입력으로 모음 | source URL, repo, issue, run log | 작업 brief |
| Instruction layer | AGENTS.md, prompt, Skill로 작업 방식과 제약을 정의 | 업무 목적, 금지사항, 검증 기준 | Codex 실행 지시 |
| Execution layer | Codex CLI/IDE/앱/클라우드가 파일 수정, 명령 실행, 보고서 생성을 수행 | 작업 지시, 도구 권한 | diff, markdown, test result |
| Verification layer | 테스트, lint, 링크 검증, 사람 리뷰로 결과를 확인 | 산출물, 로그, 체크리스트 | 승인/수정 요청 |
| Publishing layer | PR, Obsidian, Notion, HTML report 등으로 배포 | 검증된 산출물 | 공유 가능한 결과물 |

### 2.3 쉬운 비유

`MCP`은 도서관을 새로 짓는 일보다 사서의 업무 규칙을 정하는 일에 가깝습니다. 원문 자료는 서고에 보존하고, LLM은 사서처럼 요약 카드와 연결 색인을 만들며, Obsidian은 사람이 서가를 돌아다니며 검토하는 열람실 역할을 합니다.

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
  C --> E["sources/topics/mcp"]
  D --> E
  E --> F["vault/topics/mcp"]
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
| 한국어 입문 | Let's Learn MCP: JavaScript (한국어) | [링크](https://www.youtube.com/watch?v=zo9S2RNC1O8) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 한국어 실습 | MCP 개념 및 사용법 정리｜초보도 따라하는 설치 & 연동 ... | [링크](https://www.youtube.com/watch?v=cxOoV2guNQQ) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 영어 공식 | YouTube Korea | [링크](https://www.youtube.com/youtubekorea) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 실무 사례 | Model Context Protocol (MCP) Explained + Hands-on Tutorial | [링크](https://www.youtube.com/watch?v=KTvwPRewrmA) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 고급 학습 | 수집 부족 | - | 추가 검색 필요. 링크를 임의 생성하지 않음 |

> 불확실성 표시: 검색 결과에 업로드 날짜가 충분히 드러나지 않는 영상은 최신성 검토가 필요합니다. 오래된 자료로 확인되면 “구버전 기준 가능성 있음”으로 표시해야 합니다.

## 11. 참고 자료

### 11.1 공식 문서

| 자료명 | 링크 | 핵심 내용 |
| --- | --- | --- |
| What is the Model Context Protocol (MCP)? - Model Context Protocol | [링크](https://docs.anthropic.com/en/docs/mcp) | 공식/1차 자료로 우선 검토 |
| Introducing the Model Context Protocol - Anthropic | [링크](https://anthropic.com/news/model-context-protocol) | 공식/1차 자료로 우선 검토 |
| What is Model Context Protocol (MCP)? A guide | Google Cloud | [링크](https://cloud.google.com/discover/what-is-model-context-protocol) | 공식/1차 자료로 우선 검토 |
| Docs MCP - OpenAI Developers | [링크](https://developers.openai.com/learn/docs-mcp) | 공식/1차 자료로 우선 검토 |

### 11.2 GitHub 예제

| 저장소 | 링크 | 활용 목적 |
| --- | --- | --- |
| Specification and documentation for the Model Context ... | [링크](https://github.com/modelcontextprotocol/modelcontextprotocol) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |
| GitHub - microsoft/mcp-for-beginners: This open-source curriculum ... | [링크](https://github.com/microsoft/mcp-for-beginners/) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |
| Model Context Protocol - GitHub | [링크](https://github.com/modelcontextprotocol) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |
| modelcontextprotocol/servers: Model Context Protocol ... - GitHub | [링크](https://github.com/modelcontextprotocol/servers) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |
| SuperClaude_Framework/docs/user-guide/mcp-servers.md at master | [링크](https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/master/docs/user-guide/mcp-servers.md) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |
| Model Context Protocol (MCP) Server Development Guide … - GitHub | [링크](https://github.com/cyanheads/model-context-protocol-resources/blob/main/guides/mcp-server-development-guide.md) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |
| mcp-server-guide/README.md at main · figma/mcp-server-guide · GitHub | [링크](https://github.com/figma/mcp-server-guide/blob/main/README.md) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |

> GitHub 예제는 가능하면 최근 commit, release, issue 응답 여부를 확인해야 합니다. 현재 자동 보고서는 검색 결과 기반이므로 유지보수 상태는 `assumption: 추가 검토 필요`입니다.

### 11.3 기술 블로그

| 제목 | 링크 | 요약 |
| --- | --- | --- |
| About Model Context Protocol (MCP) - GitHub Docs | [링크](https://docs.github.com/en/copilot/concepts/context/mcp) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Introducing the Model Context Protocol - Anthropic | [링크](https://www.anthropic.com/news/model-context-protocol) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| MCP 실전 활용 & 서버 개발 핵심 가이드 - 경제 경영 | [링크](https://wikidocs.net/322346) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| YouTube in Korean - Learn the language through these videos | [링크](https://www.90daykorean.com/youtube-in-korean/) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Workflow Automation with MCP for Everyone - Learning MCP (Model Context Protocol) Applications through Various Examples (feat. Cursor) Course | AISchool - Inflearn | [링크](https://www.inflearn.com/course/%EB%AA%A8%EB%91%90%EB%A5%BC-%EC%9C%84%ED%95%9C-mcp%EB%A5%BC-%EC%9D%B4%EC%9A%A9%ED%95%9C-%EC%97%85%EB%AC%B4%EC%9E%90%EB%8F%99?cid=328130&srsltid=AfmBOoqNK0RLdP3w3scapM1CULGyNrV8ve_SyO5BPDmWZWfUsg9BHXl1) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Workflow Automation with MCP for Everyone - Learning MCP (Model Context Protocol) Applications through Various Examples (feat. Cursor) Course | AISchool - Inflearn | [링크](https://www.inflearn.com/course/%EB%AA%A8%EB%91%90%EB%A5%BC-%EC%9C%84%ED%95%9C-mcp%EB%A5%BC-%EC%9D%B4%EC%9A%A9%ED%95%9C-%EC%97%85%EB%AC%B4%EC%9E%90%EB%8F%99?cid=328130&srsltid=AfmBOoqZJJfRAOkiCMos9mORprYJ5HlDiFAPFHuBZDy8qP6TSJaAyY5O) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Webinar Recap: The MCP Playbooks your Competitors don't want you to know about | [링크](https://www.pendo.io/mcp-webinar-recap/) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| MCP: Build Rich-Context AI Apps with Anthropic - DeepLearning.AI | [링크](https://www.deeplearning.ai/courses/mcp-build-rich-context-ai-apps-with-anthropic) | 커뮤니티 자료. 구버전 기준 가능성 있음 |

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

- **목표**: 작은 업무 시나리오에 `MCP` 적용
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

1. `MCP` 학습은 공식 문서 중심으로 시작해야 합니다.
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

- [x] `MCP`의 정의가 명확한가?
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

- Repo vault: `F:\ai-app-dev\03-obsidian-notion\vault\topics\mcp`
- External vault root: `F:\ai-obsidian\지식창고`
- HTML report: `F:\ai-app-dev\01-harness\Topic_mcp_20260518.html`
- Run log: `F:\ai-app-dev\03-obsidian-notion\runs\2026-05-18-mcp`
- Review status: `needs-review`

## Hyperframe Dynamic HTML Report

<!-- hyperframe-report-link -->

- Hyperframe HTML: `F:\ai-app-dev\01-harness\Hyperframe_mcp_20260518.html`
- Hyperframe Public URL: 미설정
- Static HTML: `F:\ai-app-dev\01-harness\Topic_mcp_20260518.html`
- 용도: Notion 업로드 전 Markdown 보고서를 동적 슬라이드형 HTML로 변환한 검토 산출물입니다.
- 참고: Public URL이 설정된 경우 Notion embed block으로 삽입할 수 있습니다. 미설정 상태에서는 로컬 파일 경로만 보존합니다.
