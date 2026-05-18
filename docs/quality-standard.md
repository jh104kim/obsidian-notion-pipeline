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
- optional synced output in `LLM_WIKI_EXTERNAL_VAULT_ROOT/topics/{topic-slug}/`
- HTML report output in `LLM_WIKI_HARNESS_ROOT`
- Notion upload Markdown in `runs/{date}-{topic-slug}/notion-upload.md`

This keeps the repository auditable while allowing Obsidian to open a stable user-facing vault elsewhere.

Current recommended external vault path:

```text
F:\ai-obsidian\지식창고
```
