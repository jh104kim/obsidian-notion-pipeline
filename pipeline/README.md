# Pipeline

Automation code lives here.

Planned modules:

- `collect/`: source discovery and capture
- `ingest/`: file and connector ingestion
- `normalize/`: entity and relation normalization
- `generate/`: Obsidian Markdown generation
- `validate/`: source, link, and quality checks

CLI:

```bash
python pipeline/cli.py collect "topic"
python pipeline/cli.py build-vault topic-slug
python pipeline/cli.py validate topic-slug
python pipeline/cli.py report topic-slug
python pipeline/cli.py hyperframe-report topic-slug
python pipeline/cli.py verify-light topic-slug
python pipeline/cli.py verify-deep topic-slug
python pipeline/cli.py verify topic-slug --mode all
python pipeline/cli.py notion-package topic-slug
python pipeline/cli.py notion-upload topic-slug
python pipeline/cli.py slack-package topic-slug
python pipeline/cli.py slack-post topic-slug --channel 교육
python pipeline/cli.py run "topic" --resume --deep-verify --upload-notion
```

Windows wrapper:

```cmd
run-llm-wiki.cmd collect "Claude Code subagents"
```

## Environment

Create a local `.env` from `.env.example` or set these variables in your shell:

```text
TAVILY_API_KEY=...
LLM_WIKI_EXTERNAL_VAULT_ROOT=F:\ai-obsidian\지식창고
LLM_WIKI_HARNESS_ROOT=F:\ai-app-dev\01-harness
NOTION_TOKEN=...
NOTION_PARENT_PAGE_ID=...
SLACK_BOT_TOKEN=...
LLM_WIKI_SLACK_CHANNEL=교육
LLM_WIKI_SLACK_CHANNEL_ID=...
GITHUB_TOKEN=...
YOUTUBE_API_KEY=...
YOUTUBE_ACCESS_TOKEN=...
```

`TAVILY_API_KEY` enables automatic web search through Tavily. `LLM_WIKI_EXTERNAL_VAULT_ROOT` is optional; when set, the generated topic vault is copied directly to that external Obsidian vault root as `{topic-slug}/`. `LLM_WIKI_HARNESS_ROOT` points to the HTML report automation workspace.

`NOTION_TOKEN` enables direct Notion API upload. `NOTION_PARENT_PAGE_ID` can override the default parent from `F:\ai-app-dev\01-harness\config\notion-destination.json`. `GITHUB_TOKEN` enriches deep verification with stars, pushed date, archived status, release, and license metadata. `YOUTUBE_API_KEY` enriches YouTube checks with publish date, duration, channel, and view count; use `YOUTUBE_ACCESS_TOKEN` only for OAuth-style credentials.

`SLACK_BOT_TOKEN` enables direct Slack posting through `chat.postMessage`. `LLM_WIKI_SLACK_CHANNEL` defaults to `교육`; `LLM_WIKI_SLACK_CHANNEL_ID` can override channel resolution when needed. Without a token, Slack post attempts write a skipped result and continue.

## Current Behavior

`collect` performs the MVP workflow:

1. Creates `sources/topics/{topic-slug}/`.
2. Creates `runs/{date}-{topic-slug}/`.
3. Uses Tavily when `TAVILY_API_KEY` is available.
4. Writes normalized source records.
5. Generates `vault/topics/{topic-slug}/`.
6. Syncs to `LLM_WIKI_EXTERNAL_VAULT_ROOT/{topic-slug}/` when configured.
7. Generates an HTML report in `LLM_WIKI_HARNESS_ROOT`.
8. Writes Notion upload Markdown to `runs/{date}-{topic-slug}/notion-upload.md`.
9. Converts the Markdown report into a Hyperframe-style dynamic HTML report under `LLM_WIKI_HARNESS_ROOT`.
10. Can run async light verification and optional deep GitHub/YouTube verification.
11. Can create retryable Notion upload package JSON files.
12. Can create and optionally post a short Slack education-channel summary.

The report body follows `docs/report-writing-rules.md` and is reused across:

- `vault/topics/{topic-slug}/Reports/Professional Learning Report.md`
- `Topic_{topic-slug}_{yyyymmdd}.html`
- `Hyperframe_{topic-slug}_{yyyymmdd}.html`
- `runs/{date}-{topic-slug}/notion-upload.md`

## Verification

Light verification checks URL survival with async `aiohttp` requests:

```bash
python pipeline/cli.py verify-light topic-slug --concurrency 10 --timeout 8
```

Deep verification checks GitHub repositories with token-free `git ls-remote` and YouTube links with token-free oEmbed. When API credentials are configured, it enriches those checks with GitHub API and YouTube Data API metadata:

```bash
python pipeline/cli.py verify-deep topic-slug
```

Outputs are written to:

```text
sources/topics/{topic-slug}/normalized/link-quality.json
sources/topics/{topic-slug}/normalized/github-quality.json
sources/topics/{topic-slug}/normalized/youtube-quality.json
runs/{date}-{topic-slug}/source-quality.md
```

## Notion Upload

After `collect`, use the generated `notion-upload.md` with the configured Notion parent from:

```text
F:\ai-app-dev\01-harness\config\notion-destination.json
```

The page title convention is:

```text
토픽[주제]
```

`notion-package` creates retryable local upload artifacts:

```bash
python pipeline/cli.py notion-package topic-slug
```

Outputs:

```text
runs/{date}-{topic-slug}/notion-package.json
runs/{date}-{topic-slug}/notion-payload.json
```

When a Hyperframe report exists, `notion-package` appends a `Hyperframe Dynamic HTML Report` section to `notion-upload.md` and records the local HTML path in the payload:

```text
F:\ai-app-dev\01-harness\Hyperframe_{topic-slug}_{yyyymmdd}.html
```

To render the Hyperframe report inside Notion, stage the HTML in a public report folder and attach a public HTTPS URL:

```bash
python pipeline/cli.py publish-hyperframe topic-slug
```

Configuration:

```text
LLM_WIKI_REPORT_PUBLIC_DIR=F:\ai-app-dev\01-harness\public\reports
LLM_WIKI_REPORT_PUBLIC_BASE_URL=https://your-domain.example/reports
```

Outputs:

```text
runs/{date}-{topic-slug}/hyperframe-publish.json
runs/{date}-{topic-slug}/hyperframe-publish.md
```

If `LLM_WIKI_REPORT_PUBLIC_BASE_URL` is missing, the HTML is only staged locally and Notion keeps it as a path/reference artifact.

`notion-upload` performs the direct upload through the Notion API when `NOTION_TOKEN` is configured:

```bash
python pipeline/cli.py notion-upload topic-slug --include-hyperframe-embed
```

Output:

```text
runs/{date}-{topic-slug}/notion-upload-result.json
```

If `notion-upload-result.json` already exists, `notion-upload` skips publishing to avoid duplicate Notion pages. Use `--force` only when intentionally creating a new page.

## Slack Education Channel

After Notion upload, create a Slack-ready learning summary:

```bash
python pipeline/cli.py slack-package topic-slug
```

Outputs:

```text
runs/{date}-{topic-slug}/slack-message.md
runs/{date}-{topic-slug}/slack-payload.json
```

Post to the configured education channel:

```bash
python pipeline/cli.py slack-post topic-slug --channel 교육
```

Output:

```text
runs/{date}-{topic-slug}/slack-post-result.json
```

If `SLACK_BOT_TOKEN` is missing or Slack returns an auth error, the command records the skipped/failed status and returns success by default. Add `--strict` when Slack failure should produce a non-zero exit code. If `slack-post-result.json` already records `status: posted`, later runs skip duplicate posting unless `--force` is used.

## Idempotent Run

Use:

```bash
python pipeline/cli.py run "topic" --resume
```

The run command writes a checkpoint file:

```text
runs/{date}-{topic-slug}/.state.json
```

Use `--deep-verify` to include GitHub and YouTube deep verification. The integrated run now executes `report -> hyperframe_report -> publish_hyperframe -> notion_package` when Hyperframe publishing is requested. Add `--upload-notion` to publish the packaged report after generation, add `--include-hyperframe-embed` when the Notion page should include the public Hyperframe embed, and add `--post-slack` to create and post the education-channel summary. Use `--from-step` or `--force-step` to resume or rerun specific parts.
