# Operations Roadmap

## Purpose

This document tracks the path from the current MVP pipeline to an operational LLM wiki/report automation system.

## Confirmed Design Upgrades

### 1. Verification Layers

Verification is split into two levels.

| Layer | Purpose | Cost | Default |
| --- | --- | --- | --- |
| Light verification | URL survival, HTTP status, redirects, timeout, content type | low | yes |
| Deep verification | GitHub repository quality and YouTube metadata | medium | optional |

Commands:

```bash
python pipeline/cli.py verify-light topic-slug
python pipeline/cli.py verify-deep topic-slug
python pipeline/cli.py verify topic-slug --mode all
```

Light verification uses `asyncio` and `aiohttp` with a concurrency limit to reduce latency and avoid a single slow URL blocking the pipeline.

### 2. GitHub Quality Strategy

GitHub verification starts with token-free `git ls-remote` checks.

This confirms repository existence, access status, and HEAD commit SHA. When `GITHUB_TOKEN` is configured, deep verification also checks archived status, recent push date, latest release, stars, issues, default branch, and license through the GitHub API.

### 3. YouTube Quality Strategy

YouTube verification starts with token-free oEmbed checks.

This confirms whether a video is accessible, plus title and author/channel name when available. When `YOUTUBE_API_KEY` or `YOUTUBE_ACCESS_TOKEN` is configured, deep verification also checks upload date, duration, channel title, view count, and like count through the YouTube Data API. If API metadata is unavailable, upload date remains `최신성 검토 필요`.

### 4. Pydantic Data Contracts

Intermediate JSON files are validated through Pydantic models under `pipeline/models/`.

Current contracts:

- `SourceRecord`
- `SourceCollection`
- `LinkQuality`
- `GitHubQuality`
- `YouTubeQuality`
- `SourceQualityReport`
- `NotionPackage`
- `PipelineState`

Generators should consume validated models or model-derived JSON, not unvalidated ad hoc dictionaries.

### 5. Idempotency and Resume

The integrated runner writes:

```text
runs/{date}-{topic-slug}/.state.json
```

Supported run controls:

```bash
python pipeline/cli.py run "topic" --resume
python pipeline/cli.py run "topic" --from-step report
python pipeline/cli.py run "topic" --force-step collect
python pipeline/cli.py run "topic" --deep-verify
```

The state file lets the pipeline skip already successful steps and resume from failed or requested stages.

### 6. Notion Upload Backup

`notion-package` creates retryable local upload artifacts:

```text
runs/{date}-{topic-slug}/notion-package.json
runs/{date}-{topic-slug}/notion-payload.json
```

`notion-upload` is the standardized publishing command:

```bash
python pipeline/cli.py notion-upload topic-slug
```

It uploads the packaged Markdown report through the Notion API when `NOTION_TOKEN` is configured, and writes:

```text
runs/{date}-{topic-slug}/notion-upload-result.json
```

### 7. Hyperframe Report Stage

Before Notion upload, the Markdown report is converted into a Hyperframe-style dynamic HTML report:

```bash
python pipeline/cli.py hyperframe-report topic-slug
```

Outputs:

```text
F:\ai-app-dev\01-harness\Hyperframe_{topic-slug}_{yyyymmdd}.html
F:\ai-app-dev\01-harness\data\hyperframe_{topic-slug}_{yyyymmdd}.json
```

The Notion package records this local HTML artifact and appends a `Hyperframe Dynamic HTML Report` section to the Notion upload Markdown.

When the report should appear as an interactive frame inside Notion, stage it for public hosting:

```bash
python pipeline/cli.py publish-hyperframe topic-slug
python pipeline/cli.py notion-upload topic-slug --include-hyperframe-embed
```

`publish-hyperframe` writes `runs/{date}-{topic-slug}/hyperframe-publish.json` and requires `LLM_WIKI_REPORT_PUBLIC_BASE_URL` to produce an embeddable HTTPS URL. Without that URL, the file is staged locally but Notion keeps only the local reference.

These files preserve the intended Notion parent, title, report Markdown path, and HTML report path so upload can be retried after network or API failures.

## Sub Agent Orchestration

Sub agents should be treated as interpretation/review workers around deterministic CLI stages.

| CLI Stage | Suggested Agent | Responsibility |
| --- | --- | --- |
| collect | `llm-wiki-collector` | inspect source coverage and suggest missing official links |
| verify-light/deep | `llm-wiki-verifier` | interpret quality results and flag weak sources |
| enrich | `llm-wiki-synthesizer` | extract source claims, concepts, comparisons |
| build-vault/report | `llm-wiki-vault-builder` | check structure and generated note quality |
| validate | `llm-wiki-report-reviewer` | enforce report-writing rules |

The Python CLI remains the deterministic controller. Codex subagents should operate through file inputs/outputs and review reports rather than hidden state.

## Next Implementation Steps

1. Split `pipeline/cli.py` into collectors, generators, validators, and publishers.
2. Add `claim_extractor.py` and write `source-claims.json`.
3. Make report generation consume `source-claims.json`, `github-quality.json`, and `youtube-quality.json`.
4. Make report generation consume `source-quality.md`, `github-quality.json`, and `youtube-quality.json` more aggressively.
5. Add source claim extraction and contradiction checks.
6. Add Notion append/update mode so repeated uploads can update an existing topic page instead of creating a new page.

Implemented Codex agent role files:

- `.codex/agents/llm-wiki-collector.toml`
- `.codex/agents/llm-wiki-verifier.toml`
- `.codex/agents/llm-wiki-synthesizer.toml`
- `.codex/agents/llm-wiki-vault-builder.toml`
- `.codex/agents/llm-wiki-report-reviewer.toml`
