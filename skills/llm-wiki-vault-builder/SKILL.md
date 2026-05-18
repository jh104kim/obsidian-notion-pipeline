---
name: llm-wiki-vault-builder
description: Use after topic collection to generate an Obsidian wiki under vault/topics/{topic-slug}.
---

# LLM Wiki Vault Builder

## Workflow

1. Read the topic manifest and source links.
2. Generate `vault/topics/{topic-slug}/_index.md`.
3. Generate concept notes under `Concepts/`.
4. Generate source inventory under `Sources/`.
5. Generate learning links under `Learning/`.
6. Generate validation report under `_reports/`.
7. Generate `Reports/Professional Learning Report.md` using `docs/report-writing-rules.md`.
8. Use frontmatter for every generated note.
9. Add a generated marker comment to generated notes.
10. Sync to `LLM_WIKI_EXTERNAL_VAULT_ROOT` when configured.

## Guardrails

- Keep generated notes reproducible.
- Do not overwrite curated notes.
- Keep topic vaults self-contained by default.
- Use wikilinks for internal notes and Markdown links for external URLs.
- Current default external vault path is `F:\ai-obsidian\지식창고`.
- Use the same professional report Markdown for Obsidian, HTML, and Notion.
- Preserve generated reports under `Reports/` and validation reports under `_reports/`.
