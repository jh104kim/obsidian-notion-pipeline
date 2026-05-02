# travel-oze

Repository for the 2026 Oze trekking trip planning workflow.

## What is in here

- `2026-oze-trekking/`: source notes, CSV exports, setup notes, and reference material
- `skills/`: repo-local Codex skill definitions for this workflow
- `obsidian_mcp_proxy.py`: WSL-friendly MCP proxy for Obsidian Local REST API
- `run-obsidian-mcp.cmd`: Windows launcher for the Obsidian MCP proxy

## Main outputs

- Obsidian source notes and reference docs
- Notion-ready itinerary and packing CSV exports
- MCP setup notes for Notion and Obsidian
- Packing guidance and hut notes for the Oze trip

## Start here

1. Read [`agent.md`](./agent.md) for the project map and working rules.
2. Review [`2026-oze-trekking/README.md`](./2026-oze-trekking/README.md) for the trip-specific document set.
3. Use the CSV files in `2026-oze-trekking/` for Notion import or regeneration.
4. Review the skill files in `skills/` when you want Codex to reuse the same workflow.
5. For the Obsidian bridge, set `OBSIDIAN_API_KEY` in your shell before running `run-obsidian-mcp.cmd`.
