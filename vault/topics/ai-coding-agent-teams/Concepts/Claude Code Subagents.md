---
id: claude-code-subagents
type: concept
topic: ai-coding-agent-teams
title: Claude Code Subagents
aliases:
  - Claude subagents
  - Claude Code forked subagents
tags:
  - claude-code
  - subagents
source_ids:
  - anthropic-subagents
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T00:00:00+09:00
---

<!-- generated: do not edit directly; update source or curated note instead -->

# Claude Code Subagents

Claude Code subagents are specialized assistants that run within a single Claude Code session. They have separate context, can have custom prompts and tool access, and return results to the caller.

Official source: https://code.claude.com/docs/en/sub-agents

## Built-In Subagents

Claude Code includes built-in subagents such as:

- Explore: read-only codebase discovery.
- Plan: read-only research used during plan mode.
- General-purpose: broader multi-step work with action capability.

## Custom Subagents

Custom subagents are Markdown files with YAML frontmatter.

Common locations:

- Project scope: `.claude/agents/`
- User scope: `~/.claude/agents/`

Basic shape:

```markdown
---
name: code-reviewer
description: Reviews code for correctness, maintainability, and security.
tools: Read, Grep, Bash
---

Review the assigned changes and return prioritized findings.
```

## Forked Subagents

Forked subagents are experimental and require Claude Code v2.1.117 or later. They are enabled with:

```text
CLAUDE_CODE_FORK_SUBAGENT=1
```

A fork inherits the current conversation so it can work from the same background without re-explaining context. The tradeoff is weaker input isolation because the fork sees the main conversation history.

## When To Use

Use subagents for:

- codebase exploration that would fill the main context
- focused review
- test planning
- parallel research where only final summaries matter
- reusable specialist roles

## Operating Tips

- Use clear `description` fields so automatic delegation is reliable.
- Use project-level agents for team-shared workflows.
- Limit tools for review/research agents.
- Prefer subagents over agent teams when workers do not need to talk to each other.
- Use forked subagents only when the side task needs the current conversation state.
