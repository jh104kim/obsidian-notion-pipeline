---
name: llm-wiki-topic-collector
description: Use when the user asks to collect data for a topic and build source material for an Obsidian wiki. Triggers on Korean requests like "[주제] 데이터를 수집해줘".
---

# LLM Wiki Topic Collector

## Trigger

Use this skill when the user asks to collect data for a topic, especially:

```text
[주제] 데이터를 수집해줘
```

## Workflow

1. Create a topic slug.
2. Create `sources/topics/{topic-slug}/manifest.yaml`.
3. Create `runs/{date}-{topic-slug}/`.
4. Collect source links from local files, Notion, Obsidian, web search, Firecrawl, Tavily when configured, DB/API exports, and other available connectors.
5. Prefer official sources first.
6. Add learning resources and YouTube/webinar candidates.
7. Label community links as candidates unless verified.
8. Write source inventory to `sources/topics/{topic-slug}/notes/source-links.md`.
9. Hand off to the vault builder.
10. Generate the HTML report and Notion upload Markdown.
11. If Notion MCP is available, upload a page titled `토픽[주제]`.
12. Ensure the report follows `docs/report-writing-rules.md`.
13. For operational runs, prefer `python pipeline/cli.py run "[topic]" --resume`.

## Guardrails

- Do not treat generated notes as canonical source.
- Record Tavily or Firecrawl failures in the run log.
- Preserve official/community source distinctions.
- Default generated claims to `review_status: needs-review`.
- Never commit API keys; read them from environment variables or ignored `.env`.
- Search real YouTube links before adding videos; never invent links.
- Prefer Korean YouTube videos, then English official/conference/hands-on videos.
- Use light verification by default and deep verification only when quality metadata is needed.
