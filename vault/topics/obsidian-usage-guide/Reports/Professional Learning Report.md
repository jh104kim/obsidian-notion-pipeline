---
id: obsidian-usage-guide-professional-learning-report
type: report
topic: obsidian-usage-guide
title: "옵시디언 사용법 Professional Learning Report"
aliases: []
tags: 
  - "report"
  - "learning"
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T11:54:56+09:00
---

<!-- generated: do not edit directly; update source or curated note instead -->

# 옵시디언 사용법 Professional Learning Report

## 0. Executive Summary

| 항목 | 내용 |
| --- | --- |
| 한 줄 결론 | 옵시디언 사용법은 공식 문서로 기본 개념을 잡고, 작은 실습과 업무 자동화 사례로 확장하는 방식이 가장 안전합니다. |
| 중요성 | 개인 지식 관리, 팀 문서화, 자동화 보고서 생성의 기반 역량입니다. |
| 실무 적용성 | 높음. 문서 RAG, 업무 지식창고, 보고서 자동 생성, 품질 점검에 바로 연결됩니다. |
| 난이도 | 초급 / 중급 / 고급 |
| 선행 지식 | Markdown, 파일/폴더 구조, 링크 기반 문서화, 기본 검색 습관 |
| 추천 학습 방향 | 공식 문서 확인 -> 핵심 기능 실습 -> 자동화 적용 -> 운영 기준 정립 |

## 1. 주제 개요

- **정의**: `옵시디언 사용법`은 특정 기술/도구/업무 주제를 공식 문서와 검증 가능한 학습 자료 중심으로 이해하고, 실무 적용 기준까지 정리하는 학습 단위입니다.
- **등장 배경**: 도구와 프레임워크가 빠르게 변하면서 단순 개념 요약보다 출처 기반 학습, 실습, 운영 판단 기준이 중요해졌습니다.
- **해결하려는 문제**: 흩어진 문서, 영상, 예제, 블로그를 한곳에 모아 신뢰도와 실행 우선순위를 판단하기 어렵다는 문제를 해결합니다.
- **기존 방식과의 차이**: 단순 북마크가 아니라 공식 자료 우선, YouTube 실링크 검증, GitHub 예제 유지보수 확인, 실무 체크리스트를 함께 제공합니다.
- **관련 기술/프레임워크**: Markdown, Obsidian, Notion, Tavily, Firecrawl, MCP, GitHub, Mermaid, LLM.
- **핵심 키워드**: 공식 문서, 실습, 자동화, 출처, vault, 보고서, RAG, MCP, 검증, 운영.
- **왜 필요한가?**: 학습 내용을 실제 업무에 적용하려면 개념보다 판단 기준, 검증 기준, 실행 순서가 더 중요하기 때문입니다.

## 2. 핵심 개념 정리

### 2.1 핵심 개념

| 개념 | 설명 | 실무적 의미 |
| --- | --- | --- |
| Vault | Obsidian 지식 저장소 | 주제별 자료를 독립적으로 관리하는 단위 |
| Markdown | 텍스트 기반 문서 형식 | 자동 생성, Git 관리, LLM 입력에 적합 |
| Backlink | 문서 간 역방향 연결 | 지식 관계를 추적하고 탐색성을 높임 |
| Source Provenance | 출처와 근거 기록 | 보고서 신뢰도와 검토 가능성을 보장 |

### 2.2 구성 요소

| 구성 요소 | 역할 | 입력 | 출력 |
| --- | --- | --- | --- |
| 수집기 | 공식 문서/영상/예제 검색 | 주제, 검색 정책 | source records |
| 정규화기 | 자료를 공통 스키마로 정리 | source records | entities, links |
| Vault Builder | Obsidian Markdown 생성 | entities, templates | topic vault |
| Report Builder | HTML/Notion 보고서 생성 | vault, sources | HTML, Notion Markdown |

### 2.3 쉬운 비유

`옵시디언 사용법` 학습 보고서는 여행 계획표와 비슷합니다. 공식 문서는 항공권과 숙소 예약 정보처럼 가장 신뢰할 수 있는 기준이고, YouTube 영상은 현지 답사 영상처럼 이해를 돕는 보조 자료입니다. GitHub 예제는 실제로 들고 갈 장비 목록에 가깝기 때문에, 오래됐거나 관리가 안 되면 그대로 쓰기 어렵습니다.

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
  C --> E["sources/topics/obsidian-usage-guide"]
  D --> E
  E --> F["vault/topics/obsidian-usage-guide"]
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
| 한국어 입문 | 15분만에 훑어보는 옵시디언 사용법 - YouTube | [링크](https://www.youtube.com/watch?v=ZuEu8SDqHOE) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 한국어 실습 | 옵시디언 쌩 기초는 탄탄하게, 이 한 영상으로 완벽하게 익히 ... | [링크](https://www.youtube.com/watch?v=KA1xjWQsex8) | 검색으로 확인한 실제 링크. 업로드 날짜 미확인 자료는 검토 필요 |
| 영어 공식 | 수집 부족 | - | 추가 검색 필요. 링크를 임의 생성하지 않음 |
| 실무 사례 | 수집 부족 | - | 추가 검색 필요. 링크를 임의 생성하지 않음 |
| 고급 학습 | 수집 부족 | - | 추가 검색 필요. 링크를 임의 생성하지 않음 |

> 불확실성 표시: 검색 결과에 업로드 날짜가 충분히 드러나지 않는 영상은 최신성 검토가 필요합니다. 오래된 자료로 확인되면 “구버전 기준 가능성 있음”으로 표시해야 합니다.

## 11. 참고 자료

### 11.1 공식 문서

| 자료명 | 링크 | 핵심 내용 |
| --- | --- | --- |
| Home - Obsidian Help | [링크](https://obsidian.md/help/Home) | 공식/1차 자료로 우선 검토 |
| 홈 - Obsidian 도움말 | [링크](https://obsidian.md/ko/help/%ED%99%88) | 공식/1차 자료로 우선 검토 |
| Obsidian - Sharpen your thinking | [링크](https://obsidian.md/) | 공식/1차 자료로 우선 검토 |
| Introduction to Bases - Obsidian Help | [링크](https://obsidian.md/help/bases) | 공식/1차 자료로 우선 검토 |

### 11.2 GitHub 예제

| 저장소 | 링크 | 활용 목적 |
| --- | --- | --- |
| GitHub - POBSIZ/obsidian-diary: Obsidian Diary · GitHub | [링크](https://github.com/pobsiz/obsidian-diary) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |
| A curated list of awesome ChatGPT related projects. · GitHub | [링크](https://github.com/uhub/awesome-chatgpt) | 예제/템플릿 후보. 최근 유지보수 여부는 GitHub에서 확인 필요 |

> GitHub 예제는 가능하면 최근 commit, release, issue 응답 여부를 확인해야 합니다. 현재 자동 보고서는 검색 결과 기반이므로 유지보수 상태는 `assumption: 추가 검토 필요`입니다.

### 11.3 기술 블로그

| 제목 | 링크 | 요약 |
| --- | --- | --- |
| 옵시디언 클래스 Chapter 2 - 데이터웨이브 | [링크](https://publish.obsidian.md/datawave/%EC%98%B5%EC%8B%9C%EB%94%94%EC%96%B8+%ED%81%B4%EB%9E%98%EC%8A%A4/%EC%98%B5%EC%8B%9C%EB%94%94%EC%96%B8+%ED%81%B4%EB%9E%98%EC%8A%A4+Chapter+2) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Obsidian과 ZettelKasten으로 만드는 스마트 노트 - Andrea의 지식 정원 | [링크](https://publish.obsidian.md/andrea9292/2+Area/%EC%83%9D%EC%82%B0%EC%84%B1+%EB%8F%84%EA%B5%AC/Obsidian%EA%B3%BC+ZettelKasten%EC%9C%BC%EB%A1%9C+%EB%A7%8C%EB%93%9C%EB%8A%94+%EC%8A%A4%EB%A7%88%ED%8A%B8+%EB%85%B8%ED%8A%B8) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| 옵시디언 클래스 Chapter 1 - 데이터웨이브 | [링크](https://publish.obsidian.md/datawave/%EC%98%B5%EC%8B%9C%EB%94%94%EC%96%B8+%ED%81%B4%EB%9E%98%EC%8A%A4/%EC%98%B5%EC%8B%9C%EB%94%94%EC%96%B8+%ED%81%B4%EB%9E%98%EC%8A%A4+Chapter+1) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Obsidian - Andrea의 지식 정원 | [링크](https://publish.obsidian.md/andrea9292/obsidian) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| Claude Code 실전 가이드 - 데이터웨이브 | [링크](https://publish.obsidian.md/datawave/%ED%81%B4%EB%A1%9C%EB%93%9C+%ED%81%B4%EB%9E%98%EC%8A%A4/Claude+Code+%EC%8B%A4%EC%A0%84+%EA%B0%80%EC%9D%B4%EB%93%9C) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| 옵시디언(Obsidian) 사용법: 그래프 뷰·명령어·플러그인까지 한 번에 정리 I 이랜서 블로그 | [링크](https://www.elancer.co.kr/blog/detail/1049) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| 혁명적인 메모 애플리케이션, 옵시디언 설치부터 사용법까지 | [링크](https://spartacodingclub.kr/blog/obsidian) | 커뮤니티 자료. 구버전 기준 가능성 있음 |
| 혁명적 메모 애플리케이션, 옵시디언 설치와 사용법 정리 - 브런치 | [링크](https://brunch.co.kr/@sparta/65) | 커뮤니티 자료. 구버전 기준 가능성 있음 |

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

- **목표**: 작은 업무 시나리오에 `옵시디언 사용법` 적용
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

1. `옵시디언 사용법` 학습은 공식 문서 중심으로 시작해야 합니다.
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

- [x] `옵시디언 사용법`의 정의가 명확한가?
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

- Repo vault: `F:\ai-app-dev\03-obsidian-notion\vault\topics\obsidian-usage-guide`
- External vault root: `F:\ai-obsidian\지식창고`
- HTML report: `F:\ai-app-dev\01-harness\Topic_obsidian-usage-guide_20260518.html`
- Run log: `F:\ai-app-dev\03-obsidian-notion\runs\2026-05-18-obsidian-usage-guide`
- Review status: `needs-review`
