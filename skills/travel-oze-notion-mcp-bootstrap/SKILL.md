---
name: travel-oze-notion-mcp-bootstrap
description: Use when setting up Notion MCP for the Oze project, verifying page access, creating the trip databases, and loading the prepared CSV exports into the target Notion workspace.
---

# Notion MCP Bootstrap

Use this skill when the task is to connect Codex to Notion and materialize the Oze trip data in a workspace.

## Workflow

1. Register Notion MCP with Codex.
2. Authenticate with OAuth.
3. Verify access to the parent page `2026 오제트레킹`.
4. Create or update these databases:
   - schedule
   - packing list
   - check-required
5. Load the prepared CSV exports.
6. Record the resulting database/page URLs.

## Project References

- [`2026-oze-trekking/04_mcp-setup.md`](../../2026-oze-trekking/04_mcp-setup.md)
- [`2026-oze-trekking/02_itinerary-db.csv`](../../2026-oze-trekking/02_itinerary-db.csv)
- [`2026-oze-trekking/03_packing-list.csv`](../../2026-oze-trekking/03_packing-list.csv)
- [`2026-oze-trekking/05_check-required.md`](../../2026-oze-trekking/05_check-required.md)
- [`2026-oze-trekking/notion-upload-result.md`](../../2026-oze-trekking/notion-upload-result.md)

## Guardrails

- Keep the trip title and dates aligned with the source schedule.
- Preserve the schedule CSV values exactly.
- If a row does not fit the target schema, keep it as a note instead of forcing a bad mapping.

