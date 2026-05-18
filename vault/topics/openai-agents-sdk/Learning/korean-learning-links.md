---
id: openai-agents-sdk-learning
type: learning
topic: openai-agents-sdk
title: "OpenAI Agents SDK 경량 에이전트 구성 한국어 학습 링크"
aliases:
  - "OpenAI Agents SDK"
  - "OpenAI Agents SDK 경량 에이전트 구성"
tags:
  - "learning"
  - "korean"
  - "youtube"
  - "blog"
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T20:13:30+09:00
---

<!-- generated: Korean deepening update -->

# OpenAI Agents SDK 경량 에이전트 구성 한국어 학습 링크

## YouTube 우선 후보

| 제목 | 링크 | 검증 | 메모 |
| --- | --- | --- | --- |
| 37분만에 정리하는 OpenAI Agents SDK (AI 에이전트 개발 툴) | [링크](https://www.youtube.com/watch?v=LmVUTbivKSg) | OK | 이때네 저희가 이거를 위트이스라는 걸 같이 이용을 해서 전체를 하나의 워크플로 정의를 해 주면은 하나로 저희가 기록을 해서 이렇게 유머 번역 워크플로라고 하나의 트레이스로 관리를 할 수도 있습니다. 이상으로 에이전트 STK에 대해서 가장 기본적인 에이전트부터 복잡한 멀티에트 기반의 여행 일정 에이전트까지 한번 만들어 보았습니다. 감사합니다. [...] 그 몇 달 전에 채치비를 만든 오픈 AI에서 에이전트를 효과적으로 만드는 … |
| Introduction / OpenAI Agents Tutorial Ep. 1 | [링크](https://www.youtube.com/watch?v=qdcB4Y_h_Z0) | OK | research tasks to another agent specialized in doing web research this teamwork between our agents or our large language models streamlines complex tasks and breaks them down into a much more manageable set of tasks because each agent can … |
| Agents SDK from OpenAI! / Full Tutorial | [링크](https://www.youtube.com/watch?v=35nxORG1mtg) | OK | Twitter: LinkedIn: #aiagents #openai #ai #coding #artificialintellegence #programming 00:00 OpenAI Agents SDK 01:05 Agents SDK Code 02:38 Agent and Runner 06:56 Function Tools 12:13 Agents SDK Guardrails 18:29 Conversational Agents 21:02 T… |

## 블로그 / 튜토리얼 우선 후보

| 제목 | 링크 | 검증 | 메모 |
| --- | --- | --- | --- |
| OpenAI Agents SDK - GitHub Pages | [링크](https://openai.github.io/openai-agents-python/agents/) | OK | # Agents - OpenAI Agents SDK - [x] - [x] Skip to content Image 1: logo OpenAI Agents SDK Agents English 日本語 한국어 简体中文 Initializing search openai-agents-python Image 2: logo OpenAI Agents SDK openai-agents-python Intro Quickstart Configurati… |
| 소개 - OpenAI Agents SDK | [링크](https://openai.github.io/openai-agents-python/ko/) | OK | ## 설치 `pip install openai-agents` ## Hello world 예제 `from agents import Agent, Runner agent = Agent(name="Assistant", instructions="You are a helpful assistant") result = Runner.run_sync(agent, "Write a haiku about recursion in programming… |
| OpenAI Agents SDK Tutorial: Build Multi-Agent AI Systems in Python (2025) - DEV Community | [링크](https://dev.to/akhileshpothuri/openai-agents-sdk-tutorial-build-multi-agent-ai-systems-in-python-2025-1pe5) | OK | Start with a single agent. Give it tools. Only split when you hit a clear wall—like needing fundamentally different models or system prompts for subtasks. The email triage example above uses three agents because classification, summarizati… |
| Agents SDK / OpenAI API | [링크](https://developers.openai.com/api/docs/guides/agents) | OK | / If you want to / Start here / Why / --- / Build a code-first agent app / Quickstart / This is the shortest path to a working SDK integration. / / Define one specialist cleanly / Agent definitions / Start here when you are still shaping t… |
| The next evolution of the Agents SDK - OpenAI | [링크](https://openai.com/index/the-next-evolution-of-the-agents-sdk/) | 최신성 검토 필요: HTTP Error 403: Forbidden | )2829 agent = SandboxAgent(30 name="Dataroom Analyst",31 model="gpt-5.4",32 instructions="Answer using only files in data/. Cite source filenames.",33 default_manifest=Manifest(entries={"data": LocalDir(src=dataroom)}),34 )3536 result = aw… |

## 사용 기준

- 한국어 자료는 진입 장벽을 낮추는 용도로 우선 사용합니다.
- 실제 구현 기준은 공식 문서와 최신 릴리즈 노트를 다시 확인합니다.
- 오래된 영상/블로그는 `구버전 기준 가능성 있음`으로 표시하고 코드 그대로 복사하지 않습니다.
