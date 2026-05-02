# Agent Guide

## Project

This repository stores the 2026 Oze trekking planning workflow that connects Obsidian and Notion.

Primary trip context:

- Trip: 2026 Oze highland marsh trekking, 3 nights and 4 days
- Dates: 2026-05-30 to 2026-06-02
- Core outputs:
  - Original itinerary transcription
  - Notion schedule database export
  - Notion packing list export
  - Check-required tracker
  - Hut notes and packing guidance

## Repository Layout

- `README.md`: repository entry point
- `agent.md`: project instructions and reusable skill registry
- `2026-oze-trekking/`: trip-specific working set
- `obsidian_mcp_proxy.py`: Obsidian MCP bridge for WSL
- `run-obsidian-mcp.cmd`: Windows launcher for the bridge

## Working Rules

- Treat the image itinerary as the canonical schedule source.
- Keep the documented flight times exactly as recorded in the trip CSV.
- Preserve the distinction between source notes, generated CSVs, and verification notes.
- Keep Notion as the execution database and Obsidian as the source/reference vault.
- When local MCP access is unreliable, prefer deterministic fallbacks such as CSV exports, Markdown notes, and REST checks.

## Skill Registry

Use these skill names as the project vocabulary for future work:

### `trip_itinerary_ingest`

Use when converting an itinerary image or PDF into structured Markdown and CSV.

Outputs:

- source transcription
- day-by-day Markdown
- Notion-ready itinerary CSV
- items needing confirmation

### `notion_mcp_bootstrap`

Use when connecting Codex to Notion, creating databases, or loading rows into Notion.

Includes:

- `codex mcp add notion`
- OAuth login
- page access verification
- database creation
- bulk row population

### `obsidian_mcp_wsl_bridge`

Use when Obsidian runs on Windows but Codex is operating from WSL.

Includes:

- Local REST API verification
- Windows localhost versus WSL localhost diagnosis
- proxy setup for MCP calls
- vault file listing and content reads

### `packing_list_builder`

Use when building or expanding a trip packing checklist from destination-specific guidance.

Includes:

- mandatory versus recommended items
- day-specific packing
- hut or lodge etiquette
- weather and terrain risk items

### `github_publish_initial`

Use when preparing a local workspace for a first commit, pushing to a new remote, and documenting the repo.

Includes:

- repo initialization
- commit staging
- remote setup
- push verification

## Current Trip Documents

- [`2026-oze-trekking/README.md`](./2026-oze-trekking/README.md)
- [`2026-oze-trekking/00_original-itinerary.md`](./2026-oze-trekking/00_original-itinerary.md)
- [`2026-oze-trekking/01_notion-schema.md`](./2026-oze-trekking/01_notion-schema.md)
- [`2026-oze-trekking/02_itinerary-db.csv`](./2026-oze-trekking/02_itinerary-db.csv)
- [`2026-oze-trekking/03_packing-list.csv`](./2026-oze-trekking/03_packing-list.csv)
- [`2026-oze-trekking/04_mcp-setup.md`](./2026-oze-trekking/04_mcp-setup.md)
- [`2026-oze-trekking/05_check-required.md`](./2026-oze-trekking/05_check-required.md)
- [`2026-oze-trekking/06_yashiro-hut-notes.md`](./2026-oze-trekking/06_yashiro-hut-notes.md)

## Notes

- The Obsidian bridge in this repo is a WSL-friendly proxy, not the upstream `mcp-obsidian` process.
- The Notion workspace already contains the created databases and notes page for `2026 오제트레킹`.
- The Obsidian bridge expects `OBSIDIAN_API_KEY` in the environment; the repository does not store that secret.
