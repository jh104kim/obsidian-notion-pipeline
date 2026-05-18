# Agent Guide

## Project

This repository stores the 2026 Oze trekking planning workflow that connects Obsidian and Notion. It is also being refactored into an automated LLM wiki vault builder.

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
- `AGENTS.md`: agent-facing guide for the LLM wiki refactor
- `agent.md`: project instructions and reusable skill registry
- `docs/`: domain definition, PRD, scenarios, data model, vault architecture, and refactor plan
- `pipeline/`: CLI automation for topic collection and vault generation
- `sources/`: topic manifests and collected source records
- `vault/`: generated topic vaults
- `runs/`: execution logs
- `2026-oze-trekking/`: trip-specific working set
- `obsidian_mcp_proxy.py`: Obsidian MCP bridge for WSL
- `run-obsidian-mcp.cmd`: Windows launcher for the bridge

## Working Rules

- Treat the image itinerary as the canonical schedule source.
- Keep the documented flight times exactly as recorded in the trip CSV.
- Preserve the distinction between source notes, generated CSVs, and verification notes.
- Keep Notion as the execution database and Obsidian as the source/reference vault.
- When local MCP access is unreliable, prefer deterministic fallbacks such as CSV exports, Markdown notes, and REST checks.
- For the LLM wiki refactor, treat source data as canonical input and generated vault notes as reproducible output.
- Keep manually curated notes separate from generated notes once the `vault/` structure is introduced.
- Use `python pipeline/cli.py collect "[topic]"` or `run-llm-wiki.cmd collect "[topic]"` for the MVP collection pipeline.
- Prefer `python pipeline/cli.py run "[topic]" --resume` for operational runs.
- Keep API keys in environment variables or ignored `.env` files only.
- Sync generated topic vaults to `F:\ai-obsidian\지식창고` when `LLM_WIKI_EXTERNAL_VAULT_ROOT` is configured.
- After collection, generate an HTML report in `F:\ai-app-dev\01-harness` and upload the Notion Markdown as `토픽[주제]` when Notion MCP is available.
- Topic reports must follow `docs/report-writing-rules.md`.

## Skill Registry

Use these skill files as the project vocabulary for future work:

- [`skills/travel-oze-trip-itinerary-ingest/SKILL.md`](./skills/travel-oze-trip-itinerary-ingest/SKILL.md)
- [`skills/travel-oze-notion-mcp-bootstrap/SKILL.md`](./skills/travel-oze-notion-mcp-bootstrap/SKILL.md)
- [`skills/travel-oze-obsidian-mcp-wsl-bridge/SKILL.md`](./skills/travel-oze-obsidian-mcp-wsl-bridge/SKILL.md)
- [`skills/travel-oze-packing-list-builder/SKILL.md`](./skills/travel-oze-packing-list-builder/SKILL.md)
- [`skills/travel-oze-github-publish-initial/SKILL.md`](./skills/travel-oze-github-publish-initial/SKILL.md)

## Current Trip Documents

- [`2026-oze-trekking/README.md`](./2026-oze-trekking/README.md)
- [`2026-oze-trekking/00_original-itinerary.md`](./2026-oze-trekking/00_original-itinerary.md)
- [`2026-oze-trekking/01_notion-schema.md`](./2026-oze-trekking/01_notion-schema.md)
- [`2026-oze-trekking/02_itinerary-db.csv`](./2026-oze-trekking/02_itinerary-db.csv)
- [`2026-oze-trekking/03_packing-list.csv`](./2026-oze-trekking/03_packing-list.csv)
- [`2026-oze-trekking/04_mcp-setup.md`](./2026-oze-trekking/04_mcp-setup.md)
- [`2026-oze-trekking/05_check-required.md`](./2026-oze-trekking/05_check-required.md)
- [`2026-oze-trekking/06_yashiro-hut-notes.md`](./2026-oze-trekking/06_yashiro-hut-notes.md)

## LLM Wiki Refactor Documents

- [`AGENTS.md`](./AGENTS.md)
- [`docs/README.md`](./docs/README.md)
- [`docs/domain-definition.md`](./docs/domain-definition.md)
- [`docs/prd.md`](./docs/prd.md)
- [`docs/scenarios.md`](./docs/scenarios.md)
- [`docs/data-model.md`](./docs/data-model.md)
- [`docs/vault-architecture.md`](./docs/vault-architecture.md)
- [`docs/refactor-plan.md`](./docs/refactor-plan.md)
- [`docs/automation-trigger.md`](./docs/automation-trigger.md)
- [`docs/collection-policy.md`](./docs/collection-policy.md)
- [`docs/quality-standard.md`](./docs/quality-standard.md)
- [`docs/report-writing-rules.md`](./docs/report-writing-rules.md)
- [`docs/operations-roadmap.md`](./docs/operations-roadmap.md)
- [`pipeline/README.md`](./pipeline/README.md)

## Notes

- The Obsidian bridge in this repo is a WSL-friendly proxy, not the upstream `mcp-obsidian` process.
- The Notion workspace already contains the created databases and notes page for `2026 오제트레킹`.
- The Obsidian bridge expects `OBSIDIAN_API_KEY` in the environment; the repository does not store that secret.
