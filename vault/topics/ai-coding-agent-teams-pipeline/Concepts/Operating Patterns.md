---
id: ai-coding-agent-teams-pipeline-operating-patterns
type: concept
topic: ai-coding-agent-teams-pipeline
title: "Operating Patterns"
aliases: []
tags:
  - "workflow"
source_ids: []
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T08:44:21+09:00
---

<!-- generated: do not edit directly; update source or curated note instead -->

# Operating Patterns

## Recommended Handling

- Use single-agent work for short sequential tasks.
- Use subagents for focused research or review where only a final summary matters.
- Use team-style orchestration when workers need to coordinate or challenge each other.
- Keep generated vault notes separate from curated notes.
- Store source manifests and run logs so the vault can be regenerated.

## Project Automation Pattern

This repository treats `sources/` as canonical input, `runs/` as execution history, and `vault/topics/` as generated output.
