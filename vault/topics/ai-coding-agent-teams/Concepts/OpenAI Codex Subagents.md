---
id: openai-codex-subagents
type: concept
topic: ai-coding-agent-teams
title: OpenAI Codex Subagents
aliases:
  - Codex subagents
  - Codex custom agents
tags:
  - codex
  - subagents
  - custom-agents
source_ids:
  - openai-codex-cli
  - openai-codex-subagents
  - openai-codex-agents-md
  - openai-codex-skills
  - openai-codex-mcp
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T00:00:00+09:00
---

<!-- generated: do not edit directly; update source or curated note instead -->

# OpenAI Codex Subagents

Codex supports subagent workflows by spawning specialized agents in parallel and collecting their results. Official docs state that Codex only spawns subagents when explicitly asked.

Official sources:

- https://developers.openai.com/codex/cli
- https://developers.openai.com/codex/subagents
- https://developers.openai.com/codex/guides/agents-md
- https://developers.openai.com/codex/skills
- https://developers.openai.com/codex/mcp

## Built-In Roles

Codex ships with built-in agent roles:

- `default`: general-purpose fallback.
- `worker`: execution-focused implementation and fixes.
- `explorer`: read-heavy codebase exploration.

## Custom Agents

Custom agents are standalone TOML files:

- Personal scope: `~/.codex/agents/`
- Project scope: `.codex/agents/`

Required fields:

- `name`
- `description`
- `developer_instructions`

Optional fields can control model, reasoning effort, sandbox mode, MCP servers, and skills.

## Operating Model

Codex emphasizes explicit orchestration:

- Ask Codex to spawn one agent per research or implementation slice.
- Codex waits for results and consolidates the final response.
- Subagents inherit the parent sandbox and approval policy unless overridden.
- `/agent` can switch between active threads in the CLI.

## Extension Points

For this project, Codex maps well to:

- `AGENTS.md` for project-level operating rules.
- Skills for repeatable workflows such as topic collection and vault generation.
- MCP for Tavily, Firecrawl, Notion, Slack, GitHub, Obsidian, and other external tools.
- Custom agents for repeatable role separation such as collector, normalizer, vault-builder, and reviewer.

## Practical Tips

- Ask explicitly for subagents; do not assume Codex will spawn them.
- Keep custom agent files small and role-focused.
- Use read-only explorer agents for codebase or document discovery.
- Use worker agents only with clear file ownership.
- Cap parallelism for cost and predictability.
