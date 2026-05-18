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
9. Generate a static HTML report under `LLM_WIKI_HARNESS_ROOT`.
10. Convert `runs/{date}-{topic-slug}/notion-upload.md` into a Hyperframe-style dynamic HTML report under `LLM_WIKI_HARNESS_ROOT`.
11. Stage the Hyperframe HTML for public hosting with `publish-hyperframe` when Notion embed is requested.
12. Write validation, collection, and Notion package reports.
13. Upload a Notion page titled `토픽[주제]` under the configured parent when `NOTION_TOKEN` is available and upload is requested.
14. Optionally create and post a short Slack learning summary to the configured `교육` channel when Slack posting is requested.

The generated report must follow `docs/report-writing-rules.md`.

## CLI Implementation

The trigger maps to:

```bash
python pipeline/cli.py collect "[topic]"
python pipeline/cli.py run "[topic]" --resume
python pipeline/cli.py hyperframe-report topic-slug
python pipeline/cli.py publish-hyperframe topic-slug
```

On Windows:

```cmd
run-llm-wiki.cmd collect "[topic]"
```

For example:

```cmd
run-llm-wiki.cmd collect "Claude Code agent teams와 subagents 운영 방식"
```

Operational runs should prefer:

```bash
python pipeline/cli.py run "[topic]" --resume
```

Use `--deep-verify` when GitHub and YouTube quality metadata is needed.

Use `--upload-notion` when the generated report should be published directly to Notion:

```bash
python pipeline/cli.py run "[topic]" --resume --deep-verify --publish-hyperframe --include-hyperframe-embed --upload-notion
```

Add Slack sharing when the generated learning report should also be posted to the education channel:

```bash
python pipeline/cli.py run "[topic]" --resume --deep-verify --publish-hyperframe --include-hyperframe-embed --upload-notion --post-slack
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
{LLM_WIKI_EXTERNAL_VAULT_ROOT}/{topic-slug}/
```

This supports using the repository as the source project on this PC while also maintaining a separate user-facing Obsidian vault.

Current default:

```text
F:\ai-obsidian\지식창고
```

With the current default, an external topic vault is synced to:

```text
F:\ai-obsidian\지식창고\{topic-slug}\
```

## Report and Notion Stage

After topic vault generation, the pipeline writes:

```text
F:\ai-app-dev\01-harness\Topic_{topic-slug}_{yyyymmdd}.html
F:\ai-app-dev\01-harness\Hyperframe_{topic-slug}_{yyyymmdd}.html
runs/{date}-{topic-slug}/notion-upload.md
runs/{date}-{topic-slug}/notion-package.json
runs/{date}-{topic-slug}/notion-payload.json
runs/{date}-{topic-slug}/hyperframe-publish.json
```

To make the Hyperframe report embeddable in Notion, configure:

```text
LLM_WIKI_REPORT_PUBLIC_DIR=F:\ai-app-dev\01-harness\public\reports
LLM_WIKI_REPORT_PUBLIC_BASE_URL=https://your-domain.example/reports
```

`publish-hyperframe` copies the generated HTML into `LLM_WIKI_REPORT_PUBLIC_DIR` and records the public URL. The URL must be HTTPS for Notion embed insertion. If the URL is not configured, the pipeline preserves the local HTML path but does not insert an embed block.

When `NOTION_TOKEN` is available, publish with:

```bash
python pipeline/cli.py notion-upload topic-slug --include-hyperframe-embed
```

The upload result is written to:

```text
runs/{date}-{topic-slug}/notion-upload-result.json
```

## Slack Education Channel Stage

After Notion upload, the pipeline can create a Slack-ready learning summary:

```bash
python pipeline/cli.py slack-package topic-slug
python pipeline/cli.py slack-post topic-slug --channel 교육
```

The message is intentionally shorter than the report and follows the education channel shape:

```text
개념
구조
예제 / 실습 순서
다음 학습
링크
```

Slack artifacts are written to:

```text
runs/{date}-{topic-slug}/slack-message.md
runs/{date}-{topic-slug}/slack-payload.json
runs/{date}-{topic-slug}/slack-post-result.json
```

`slack-post` uses `SLACK_BOT_TOKEN` or `SLACK_API_TOKEN`. If no token is configured, or if Slack returns an auth error, the result is recorded and the workflow continues. Use `--strict` only when Slack failure should fail the command.

The upload target uses the parent configured in:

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
