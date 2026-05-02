---
name: travel-oze-trip-itinerary-ingest
description: Use when converting an Oze trip itinerary image or PDF into structured Markdown, Notion-ready CSV, packing inputs, and confirmation items while preserving the canonical flight times from the source schedule.
---

# Trip Itinerary Ingest

Use this skill when the user provides a trip schedule image, PDF, or pasted itinerary and wants it converted into a reusable Obsidian/Notion workflow.

## Workflow

1. Transcribe the source into day-by-day Markdown first.
2. Preserve source flight times exactly as written in the trip schedule.
3. Split output into:
   - itinerary notes
   - Notion schedule CSV
   - packing list inputs
   - confirmation items
4. Keep source notes and generated tables separate.

## Project References

- [`2026-oze-trekking/00_original-itinerary.md`](../../2026-oze-trekking/00_original-itinerary.md)
- [`2026-oze-trekking/01_notion-schema.md`](../../2026-oze-trekking/01_notion-schema.md)
- [`2026-oze-trekking/02_itinerary-db.csv`](../../2026-oze-trekking/02_itinerary-db.csv)
- [`2026-oze-trekking/05_check-required.md`](../../2026-oze-trekking/05_check-required.md)

## Guardrails

- Do not invent times, accommodations, or transport details.
- If the source is ambiguous, mark the row as `확인 필요`.
- Keep the output structure compatible with Notion import.

