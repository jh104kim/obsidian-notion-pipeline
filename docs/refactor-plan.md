# Refactor Plan

## Objective

Refactor the repository from a single trip-planning workflow into a reusable LLM wiki vault builder while keeping the existing Oze trekking material as the first sample dataset.

## Phase 0: Documentation Foundation

Status: in progress

- Add `AGENTS.md`.
- Add `docs/` with domain, PRD, scenarios, data model, vault architecture, and refactor plan.
- Add automation trigger, collection policy, and quality standard documents.
- Update root documentation to point to the new direction.

## Phase 1: Directory Separation

Create the target platform directories without moving existing data yet.

```text
sources/
schemas/
pipeline/
vault/
```

Planned actions:

- Add placeholder README files for each directory.
- Define which folders are source-controlled and which generated outputs may be ignored.
- Keep `2026-oze-trekking/` unchanged until the migration script exists.
- Use `vault/topics/{topic-slug}/` as the default generated vault path.

## Phase 1A: Topic Trigger MVP

Status: started

Implement the convention that a request like `[주제] 데이터를 수집해줘` triggers source collection and topic vault generation.

Current first topic:

```text
sources/topics/ai-coding-agent-teams/
vault/topics/ai-coding-agent-teams/
runs/2026-05-18-ai-coding-agent-teams/
```

## Phase 2: Sample Dataset Mapping

Map `2026-oze-trekking/` into the new source model.

Planned actions:

- Treat the folder as dataset `oze-2026`.
- Register Markdown documents as source records.
- Register CSV rows as source records.
- Define mappings for itinerary events, packing items, places, and check-required tasks.

## Phase 3: Schema and Templates

Add reusable schema and note templates.

Planned actions:

- Add source, entity, relation, and note schema files.
- Add Markdown templates for source notes, entity notes, map notes, and reports.
- Define stable slug and filename rules.

## Phase 4: MVP Pipeline

Implement the first deterministic generation pipeline.

Planned actions:

- Read local Markdown and CSV.
- Normalize records to an intermediate file.
- Generate Obsidian notes into `vault/`.
- Generate `_reports/validation.md`.
- Avoid LLM calls in the first pass unless explicitly enabled.

## Phase 5: LLM Enhancement

Add optional LLM-assisted processing.

Planned actions:

- Summarize long source documents.
- Suggest tags and aliases.
- Suggest candidate entity links.
- Record confidence and review status.
- Keep deterministic fallback behavior.

## Phase 6: Connectors

Add external source connectors after the local file pipeline is stable.

Planned actions:

- Notion import.
- Obsidian vault import.
- Database export/import.
- Web capture with source URLs.

## Migration Rule

Do not delete or relocate existing project files until the new pipeline can reproduce an equivalent vault output from registered sources.
