# Automation Trigger

## Trigger Phrase

When the user says a phrase equivalent to:

```text
[topic] 데이터를 수집해줘
```

the agent should run the LLM wiki collection workflow for that topic.

## Default Workflow

1. Create a topic slug.
2. Create or update `sources/topics/{topic-slug}/manifest.yaml`.
3. Create a run folder under `runs/{date}-{topic-slug}/`.
4. Collect source links and notes from all relevant source types:
   - local files
   - Markdown
   - CSV
   - Notion
   - Obsidian
   - web search
   - Tavily MCP when configured
   - Firecrawl MCP when useful
   - external DB or API sources when available
5. Prefer official documentation, official blogs, release notes, GitHub repositories, and primary sources.
6. Add supporting learning links, including relevant YouTube videos or official webinars when available.
7. Normalize source records into `sources/topics/{topic-slug}/normalized/`.
8. Generate an Obsidian wiki under `vault/topics/{topic-slug}/`.
9. Generate an HTML report under `LLM_WIKI_HARNESS_ROOT`.
10. Write validation, collection, and Notion upload reports.
11. Upload a Notion page titled `토픽[주제]` under the configured parent when Notion MCP is available.

The generated report must follow `docs/report-writing-rules.md`.

## CLI Implementation

The trigger maps to:

```bash
python pipeline/cli.py collect "[topic]"
```

On Windows:

```cmd
run-llm-wiki.cmd collect "[topic]"
```

For example:

```cmd
run-llm-wiki.cmd collect "Claude Code agent teams와 subagents 운영 방식"
```

## Topic Vault Path

Use topic-contained paths by default:

```text
vault/topics/{topic-slug}/
  _index.md
  Concepts/
  Sources/
  Learning/
  Reports/
  _reports/
```

This keeps each collected topic portable and easier to regenerate. A later global index can link across topic vaults.

## External Vault Sync

The repo-local vault is always generated. If `LLM_WIKI_EXTERNAL_VAULT_ROOT` is set, the same topic vault is copied to:

```text
{LLM_WIKI_EXTERNAL_VAULT_ROOT}/topics/{topic-slug}/
```

This supports using the repository as the source project on this PC while also maintaining a separate user-facing Obsidian vault.

Current default:

```text
F:\ai-obsidian\지식창고
```

## Report and Notion Stage

After topic vault generation, the pipeline writes:

```text
F:\ai-app-dev\01-harness\Topic_{topic-slug}_{yyyymmdd}.html
runs/{date}-{topic-slug}/notion-upload.md
```

When Notion MCP is available, create a page under the parent configured in:

```text
F:\ai-app-dev\01-harness\config\notion-destination.json
```

Use page title:

```text
토픽[주제]
```

## Source Priority

1. Official docs
2. Official release notes and changelogs
3. Official engineering or developer blog posts
4. Official GitHub repositories
5. Vendor-hosted webinars or videos
6. High-quality community tutorials
7. General commentary, only when clearly labeled as non-official

## Review Defaults

LLM-created summaries, relationship links, and operating recommendations should default to:

```yaml
review_status: needs-review
confidence: medium
```

Use `reviewed` only after explicit human review.
