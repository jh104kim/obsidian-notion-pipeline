---
id: gemini-cli-subagents
type: concept
topic: ai-coding-agent-teams
title: Gemini CLI Subagents
aliases:
  - Gemini subagents
  - Gemini CLI custom agents
tags:
  - gemini-cli
  - subagents
  - extensions
source_ids:
  - google-gemini-cli-overview
  - google-gemini-cli-subagents
  - google-gemini-cli-blog-subagents
  - google-gemini-cli-extensions
confidence: medium
review_status: needs-review
generated: true
last_generated_at: 2026-05-18T00:00:00+09:00
---

<!-- generated: do not edit directly; update source or curated note instead -->

# Gemini CLI Subagents

Gemini CLI subagents are specialist agents inside the main Gemini CLI session. They have their own system instructions, tool sets, MCP servers, and context windows. They report back to the main agent with consolidated results.

Official sources:

- https://google-gemini.github.io/gemini-cli/
- https://github.com/google-gemini/gemini-cli/blob/main/docs/core/subagents.md
- https://developers.googleblog.com/en/subagents-have-arrived-in-gemini-cli/
- https://google-gemini.github.io/gemini-cli/docs/extensions/

## Built-In Subagents

Official docs and blog material describe built-in agents such as:

- `codebase_investigator`
- `cli_help`
- `generalist`
- `browser_agent` as an experimental browser automation agent

## Custom Subagents

Custom subagents are Markdown files with YAML frontmatter.

Common locations:

- User scope: `~/.gemini/agents`
- Project scope: `.gemini/agents`
- Extension bundle: `agents/` inside a Gemini CLI extension

Gemini CLI can explicitly route a task to an agent with `@agent`, for example:

```text
@codebase_investigator Map the authentication flow.
```

## Tool and MCP Isolation

Gemini CLI supports agent-specific tools and inline MCP server configuration in agent frontmatter. This is useful when a specialist should only access a narrow tool set or a specific external system.

## Extensions

Gemini CLI extensions package prompts, MCP servers, custom commands, and agent definitions into installable bundles. For this project, that suggests a future `llm-wiki` extension could package:

- collector agent
- source reviewer agent
- vault generator command
- Firecrawl/Tavily MCP configuration
- Obsidian output conventions

## Practical Tips

- Use `@agent` when you need deterministic delegation.
- Restrict tools for high-risk agents.
- Bundle reusable agents into extensions when sharing across projects.
- Use parallel subagents for independent research or code review, but avoid overlapping edits.
