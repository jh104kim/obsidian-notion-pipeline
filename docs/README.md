# LLM Wiki Vault Builder Docs

This folder defines the target product, domain model, scenarios, and refactor plan for turning this repository into an automated LLM wiki vault builder.

## Documents

- `domain-definition.md`: domain concepts, boundaries, glossary, and assumptions
- `prd.md`: product requirements for the vault builder
- `scenarios.md`: user and system scenarios
- `data-model.md`: source, entity, note, and relation model
- `vault-architecture.md`: generated Obsidian vault structure and note conventions
- `refactor-plan.md`: phased migration plan from the current travel workflow
- `automation-trigger.md`: trigger phrase and default automation flow
- `collection-policy.md`: source collection and provenance rules
- `quality-standard.md`: output quality and validation rules
- `report-writing-rules.md`: required Korean professional learning report structure and source rules
- `operations-roadmap.md`: operational pipeline plan for verification, resume, Notion packaging, and subagents
- `../pipeline/README.md`: implemented CLI usage and environment variables

## Current Position

The current repository already has a useful sample dataset in `2026-oze-trekking/`, a local Obsidian MCP proxy, project-specific Codex skills, and an MVP topic collection CLI.

The first generated topic vault is `vault/topics/ai-coding-agent-teams/`.
