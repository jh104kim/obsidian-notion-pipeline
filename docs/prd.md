# PRD: LLM Wiki Vault Builder

## Summary

Build a repeatable automation pipeline that collects source data, normalizes it, and generates a new Obsidian vault organized as an LLM-readable wiki.

## Problem

Knowledge work often spreads across CSV files, Notion databases, Obsidian notes, web references, and ad hoc Markdown. This makes it hard to reuse the material with LLMs because context is fragmented, provenance is unclear, and links between concepts are not consistently maintained.

## Users

- Primary user: a knowledge worker who wants to turn project data into a navigable Obsidian vault.
- Secondary user: an LLM agent that needs stable Markdown notes, source metadata, and predictable folder conventions.
- Reviewer: a human who validates generated notes, broken links, and uncertain claims.

## Product Goals

- Import multiple source types into one normalized representation.
- Generate clean Obsidian Markdown notes with frontmatter.
- Create backlinks, tags, aliases, and relation sections.
- Keep source provenance visible.
- Allow full vault regeneration without losing hand-authored notes.
- Provide validation reports for missing fields, duplicate notes, and broken links.

## MVP Scope

- File-based ingestion for Markdown and CSV.
- A simple normalized JSON or YAML intermediate format.
- Markdown note generation from templates.
- Deterministic folder and filename rules.
- Basic wikilink generation between known entities.
- Validation report written to `vault/_reports/`.
- Use `2026-oze-trekking/` as the first sample dataset.

## Later Scope

- Notion API ingestion.
- Direct database connectors.
- Web capture and citation snapshots.
- LLM-assisted summarization and relation discovery.
- Incremental sync.
- Conflict handling for edited generated notes.
- RAG index generation.

## Success Metrics

- A new vault can be generated from sources with one command.
- Generated notes include source metadata.
- Broken wikilinks are reported.
- The sample Oze dataset can be migrated without losing existing content.
- A human can inspect the vault and understand its structure without reading pipeline code.

## Risks

- LLM-generated links may create false relationships.
- Regeneration can overwrite manual edits if boundaries are unclear.
- Source schemas may drift over time.
- Obsidian-specific conventions can leak into the normalized model.

## Open Questions

- Should generated notes and curated notes live in the same vault or separate folders?
- What source systems should be prioritized after Markdown and CSV?
- Which LLM provider and model should be used for summarization steps?
- Should the intermediate representation be JSON, YAML, SQLite, or another format?
