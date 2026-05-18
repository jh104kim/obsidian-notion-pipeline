# Scenarios

## Scenario 1: Build a Vault from Local Files

A user places CSV and Markdown files in `sources/`. The pipeline reads the files, normalizes records, generates Markdown notes, and writes an Obsidian vault under `vault/`.

Expected outcome:

- Source records are preserved or referenced.
- Notes are grouped into predictable folders.
- Frontmatter contains source path and generation timestamp.
- A validation report is produced.

## Scenario 2: Convert an Existing Project Folder into a Dataset

A user has a project folder like `2026-oze-trekking/`. The system treats it as a sample dataset, maps its CSV and Markdown files into source records, and generates wiki notes for itinerary events, places, tasks, and packing items.

Expected outcome:

- Existing files remain untouched.
- The dataset receives a stable dataset ID.
- Generated notes link schedule items, locations, and packing items where possible.

## Scenario 3: Review Generated Knowledge

A user opens the generated vault in Obsidian and reviews generated pages. The user checks uncertain fields, missing relations, and broken links using reports under `_reports/`.

Expected outcome:

- Uncertain content is visible.
- Review tasks are easy to find.
- Manual corrections happen in curated note areas or source files, not by silently editing generated output.

## Scenario 4: Regenerate After Source Changes

A source CSV changes. The user reruns the pipeline. Existing generated notes are updated deterministically, while hand-authored curated notes remain intact.

Expected outcome:

- Generated notes reflect source changes.
- Manual notes are not overwritten.
- Changed, added, and removed records are listed in a report.

## Scenario 5: Use Vault as LLM Context

An LLM agent reads the vault through filesystem access, Obsidian MCP, or a future retrieval index. It uses frontmatter, headings, and links to answer questions or generate project outputs.

Expected outcome:

- Notes are chunk-friendly.
- Source provenance is machine-readable.
- Entity aliases help retrieval.
