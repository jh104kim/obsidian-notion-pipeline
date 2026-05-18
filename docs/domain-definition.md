# Domain Definition

## Domain

The project domain is automated knowledge-base construction for LLM-assisted work.

The system gathers structured and semi-structured data from multiple sources, turns it into normalized records, and generates an Obsidian vault that can be searched, linked, reviewed, and reused by humans and LLM tools.

## Goals

- Convert scattered data into a coherent Markdown wiki.
- Keep every generated note traceable to source material.
- Support repeated vault regeneration when source data changes.
- Make the vault useful for both human browsing and LLM retrieval.
- Preserve the distinction between raw source, normalized intermediate data, generated notes, and manually curated notes.

## Non-Goals

- Replace the source database as the system of record.
- Hide uncertain or low-confidence generated content.
- Force all domains into one rigid taxonomy.
- Require Obsidian to be running during offline vault generation.

## Core Concepts

- Source: original input material such as CSV, Markdown, Notion export, database row, or web capture.
- Dataset: a named collection of related sources.
- Entity: a normalized object extracted from sources, such as person, place, project, event, concept, task, or document.
- Relation: a typed connection between entities.
- Note: a Markdown page generated or curated for the vault.
- Vault: the final Obsidian-compatible folder containing Markdown notes, attachments, and configuration.
- Provenance: metadata that explains where a fact or note came from.
- Confidence: an explicit signal for how reliable a generated field or relation is.

## Boundaries

The vault builder owns ingestion, normalization, note generation, linking, and validation. External tools own their original records: Notion owns Notion pages/databases, source databases own rows, and Obsidian owns user-facing browsing and manual curation.

## Initial Sample Domain

`2026-oze-trekking/` is the first dataset. It represents travel planning material with schedules, places, packing items, verification tasks, and setup notes.
