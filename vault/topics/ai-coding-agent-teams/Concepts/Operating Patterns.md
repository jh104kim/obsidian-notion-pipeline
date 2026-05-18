---
id: ai-coding-agent-operating-patterns
type: concept
topic: ai-coding-agent-teams
title: Operating Patterns
aliases:
  - agent operating patterns
  - coding agent workflow patterns
tags:
  - ai-agents
  - workflow
  - operations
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

# Operating Patterns

## Recommended Choice Model

Use this decision rule:

- Single main agent: sequential work, small fixes, high-context coherence.
- Subagent: focused research, review, or side work where only the result matters.
- Forked subagent: side work that needs the current conversation state.
- Agent team: parallel work where agents benefit from direct communication.
- Worktrees/manual parallel sessions: large implementation work with isolated file trees.

## Claude Code Pattern

Use Claude Code subagents for normal specialist delegation:

- Explore codebase.
- Review security.
- Draft test cases.
- Research a library.

Use Claude Code agent teams for collaboration-heavy work:

- competing root-cause hypotheses
- multi-lens PR review
- frontend/backend/test split
- design critique with multiple viewpoints

## Codex Pattern

Use Codex as the orchestrator for this repository:

- `AGENTS.md` defines the operating contract.
- Skills define repeatable collection and vault-building procedures.
- Subagents split collection, normalization, generation, and review.
- MCP tools provide external data access.

Suggested role split:

- `topic-collector`: gathers official links and raw source notes.
- `source-normalizer`: turns source material into entity/relation records.
- `vault-builder`: writes Obsidian notes from templates.
- `quality-reviewer`: checks source coverage and broken links.

## Gemini CLI Pattern

Use Gemini CLI subagents or extensions when the workflow benefits from:

- Google Search grounding
- custom Markdown agent definitions
- MCP isolation per agent
- shareable extension bundles

Potential extension:

```text
llm-wiki-gemini-extension/
  gemini-extension.json
  agents/
    topic-collector.md
    vault-reviewer.md
  commands/
    collect-topic.md
```

## Project Recommendation

For this repo, the easiest long-term handling model is:

1. Canonical source records in `sources/topics/{topic-slug}`.
2. One generated vault package per topic in `vault/topics/{topic-slug}`.
3. Run logs in `runs/{date}-{topic-slug}`.
4. Codex skills for automation.
5. Optional Gemini/Claude agent definitions generated from the same role model.

This avoids mixing generated outputs from unrelated topics and makes it possible to regenerate a single topic without touching the rest of the vault.
