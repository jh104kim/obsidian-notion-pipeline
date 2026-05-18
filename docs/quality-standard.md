# Quality Standard

## Output Requirements

Every generated topic vault should include:

- `_index.md`: topic map and navigation
- `Sources/source-links.md`: source inventory
- `Concepts/`: concept and tool notes
- `Learning/`: learning resources and videos
- `Reports/Professional Learning Report.md`: required structured Korean learning report
- `_reports/validation.md`: quality report

## Required Metadata

Generated notes should include frontmatter:

```yaml
---
id:
type:
topic:
title:
aliases: []
tags: []
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at:
---
```

## Validation Checks

- Every factual note has at least one source link.
- Official claims link to official sources.
- Community learning links are labeled as community sources.
- Broken or uncertain links are listed in `_reports/validation.md`.
- LLM inferences are explicitly labeled as recommendations or inferred patterns.
- The professional report follows `docs/report-writing-rules.md`.
- YouTube links are real collected links, not invented placeholders.
- GitHub examples are labeled with maintenance uncertainty if active status is not verified.
- The report ends with execution priorities.
- Light verification results are stored in `link-quality.json`.
- Deep verification results are stored in `github-quality.json` and `youtube-quality.json`.
- Notion package artifacts are stored in `notion-package.json` and `notion-payload.json`.
- Direct Notion upload results are stored in `notion-upload-result.json`.
- Slack education-channel summary artifacts are stored in `slack-message.md`, `slack-payload.json`, and `slack-post-result.json` when Slack sharing runs.
- Hyperframe dynamic HTML reports are stored in `LLM_WIKI_HARNESS_ROOT/Hyperframe_{topic-slug}_{yyyymmdd}.html`.
- Hyperframe slide data is stored in `LLM_WIKI_HARNESS_ROOT/data/hyperframe_{topic-slug}_{yyyymmdd}.json`.
- Hyperframe public embed metadata is stored in `hyperframe-publish.json` when `publish-hyperframe` runs.
- Notion Hyperframe embeds must use HTTPS public URLs; local `F:\...` paths are preserved only as review artifacts.
- Reports should include source-grounded evidence extracted from `sources.json` notes and `source-quality.md`/quality JSON, not only generic template text.
- API-enriched GitHub checks should record `api_checked`, `activity_status`, `pushed_at`, `stars`, `latest_release`, and `license_name` when available.
- API-enriched YouTube checks should record `api_checked`, `published_at`, `duration`, `channel_title`, and `view_count` when available.

## Recommended Handling Mode

For maintainability, use a hybrid model:

- `sources/` is canonical input and collection history.
- `vault/topics/{topic-slug}/` is generated output.
- `vault/topics/{topic-slug}/Curated/` can be added later for human-authored notes.
- Never overwrite curated notes.
- Regenerate generated notes from source manifests and templates.

## External Vault Mode

The recommended mode is dual-output:

- repo-local generated output in `vault/topics/{topic-slug}/`
- optional synced output in `LLM_WIKI_EXTERNAL_VAULT_ROOT/{topic-slug}/`
- HTML report output in `LLM_WIKI_HARNESS_ROOT`
- Hyperframe dynamic HTML report output in `LLM_WIKI_HARNESS_ROOT`
- Hyperframe public staging output in `LLM_WIKI_REPORT_PUBLIC_DIR`
- Notion upload Markdown in `runs/{date}-{topic-slug}/notion-upload.md`
- Notion retry payloads in `runs/{date}-{topic-slug}/notion-package.json` and `notion-payload.json`
- Notion API upload result in `runs/{date}-{topic-slug}/notion-upload-result.json`
- Optional Slack education-channel summary and result in `runs/{date}-{topic-slug}/slack-message.md`, `slack-payload.json`, and `slack-post-result.json`

This keeps the repository auditable while allowing Obsidian to open a stable user-facing vault elsewhere.

Current recommended external vault path:

```text
F:\ai-obsidian\지식창고
```

With this default, topic vaults are synced directly under:

```text
F:\ai-obsidian\지식창고\{topic-slug}\
```
