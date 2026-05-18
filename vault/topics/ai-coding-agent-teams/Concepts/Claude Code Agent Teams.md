---
id: claude-code-agent-teams
type: concept
topic: ai-coding-agent-teams
title: Claude Code Agent Teams
aliases:
  - Claude agent teams
  - Claude Code teams
tags:
  - claude-code
  - agent-teams
  - experimental
source_ids:
  - anthropic-agent-teams
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T00:00:00+09:00
---

<!-- generated: do not edit directly; update source or curated note instead -->

# Claude Code Agent Teams

Claude Code agent teams coordinate multiple Claude Code sessions as a team. The official Anthropic docs describe one session as the team lead and other sessions as teammates. Teammates each have their own context window and can communicate with each other directly.

Official source: https://code.claude.com/docs/en/agent-teams

## Availability

Agent teams are experimental, disabled by default, and require Claude Code v2.1.32 or later. Enable them with:

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

or equivalent environment configuration.

## How It Works

Core components:

- Team lead: the main Claude Code session coordinating the team.
- Teammates: independent Claude Code sessions.
- Shared task list: shared work queue with pending, in-progress, and completed states.
- Mailbox: direct message channel between agents.

Teams store runtime state locally under paths such as `~/.claude/teams/{team-name}/config.json` and task data under `~/.claude/tasks/{team-name}/`.

## When To Use

Use agent teams when workers need to communicate, challenge each other, or coordinate:

- parallel code review by security, performance, and test lenses
- competing-hypothesis debugging
- cross-layer work split across frontend, backend, tests, and docs
- architecture exploration where disagreement improves the result

## When Not To Use

Avoid agent teams for:

- sequential tasks
- small tasks where coordination overhead dominates
- same-file edits by multiple agents
- work that needs one consistent implementation thread
- cost-sensitive work with little parallel value

## Practical Tips

- Start with 3 teammates, not a large team.
- Give each teammate a clear role and file boundary.
- Require plan approval for risky implementation.
- Tell the lead to wait for teammates before synthesizing.
- Use research and review workflows before trying parallel code edits.
- Clean up the team through the lead when finished.

## Main Difference From Subagents

Subagents report back to the main session. Agent teams are separate sessions with a lead, shared tasks, and direct communication between teammates. Agent teams cost more tokens but are better for collaborative exploration.
