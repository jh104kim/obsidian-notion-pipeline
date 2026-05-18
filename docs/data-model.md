# Data Model

## Source Record

A source record represents one unit of input.

Recommended fields:

- `source_id`: stable identifier
- `dataset_id`: dataset name or slug
- `source_type`: `markdown`, `csv`, `notion`, `db`, `web`, or `manual`
- `source_path`: local path or external URL
- `title`: human-readable title
- `raw_ref`: row number, block ID, page ID, or section anchor
- `captured_at`: capture or import timestamp
- `content_hash`: hash for change detection

## Entity

An entity is a normalized object extracted from one or more sources.

Recommended fields:

- `entity_id`
- `entity_type`
- `name`
- `aliases`
- `summary`
- `properties`
- `source_ids`
- `confidence`

Initial entity types:

- `document`
- `project`
- `person`
- `organization`
- `place`
- `event`
- `task`
- `concept`
- `item`

## Relation

A relation connects two entities.

Recommended fields:

- `relation_id`
- `from_entity_id`
- `to_entity_id`
- `relation_type`
- `evidence_source_ids`
- `confidence`

Initial relation types:

- `mentions`
- `part_of`
- `depends_on`
- `located_at`
- `scheduled_on`
- `requires`
- `derived_from`

## Note

A note is a generated or curated Markdown page.

Recommended fields:

- `note_id`
- `entity_id`
- `path`
- `title`
- `template`
- `generation_mode`: `generated`, `curated`, or `hybrid`
- `source_ids`
- `last_generated_at`

## Frontmatter Baseline

```yaml
---
id: entity-or-note-id
type: concept
title: Example Title
aliases: []
tags: []
source_ids: []
confidence: reviewed
generated: true
last_generated_at: 2026-05-18T00:00:00+09:00
---
```
