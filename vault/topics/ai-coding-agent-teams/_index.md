---
id: ai-coding-agent-teams-index
type: map
topic: ai-coding-agent-teams
title: AI Coding Agent Teams
aliases:
  - Claude Code Teams and Subagents
  - Codex and Gemini CLI Subagents
tags:
  - ai-agents
  - coding-agents
  - claude-code
  - codex
  - gemini-cli
source_ids:
  - anthropic-agent-teams
  - anthropic-subagents
  - openai-codex-subagents
  - google-gemini-cli-subagents
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T00:00:00+09:00
---

<!-- generated: do not edit directly; update source or curated note instead -->

# AI Coding Agent Teams

This topic compares Claude Code agent teams, Claude Code subagents, OpenAI Codex subagents, and Gemini CLI subagents.

## Start Here

- [[Concepts/Claude Code Agent Teams]]
- [[Concepts/Claude Code Subagents]]
- [[Concepts/OpenAI Codex Subagents]]
- [[Concepts/Gemini CLI Subagents]]
- [[Concepts/Operating Patterns]]
- [[Sources/source-links]]
- [[Learning/learning-links]]
- [[_reports/validation]]

## Short Take

Claude Code now has two different delegation layers:

- Subagents: lightweight workers inside one session that return results to the caller.
- Agent teams: experimental multi-session collaboration with a lead, teammates, shared tasks, and direct teammate messaging.

Codex and Gemini CLI also support subagent-style expansion, but their operating models differ. Codex emphasizes explicit spawning, custom agent TOML files, sandbox/approval inheritance, AGENTS.md, skills, MCP, and plugin workflows. Gemini CLI emphasizes Markdown-defined agents, `@agent` invocation, tool/MCP isolation, extensions, and built-in Google Search/web tooling.

## Recommended Handling

For this project, use a topic-contained vault path:

```text
vault/topics/ai-coding-agent-teams/
```

This is easier to regenerate, archive, move into a real Obsidian vault, or publish as a single topic pack. Cross-topic linking can be added later with a global index.
