# travel-oze / LLM Wiki Vault Builder

Repository for the 2026 Oze trekking trip planning workflow and the early refactor toward an automated LLM wiki vault builder.

## What is in here

- `2026-oze-trekking/`: source notes, CSV exports, setup notes, and reference material
- `docs/`: domain definition, PRD, scenarios, data model, vault architecture, and refactor plan for the LLM wiki direction
- `sources/`: canonical topic source inputs and manifests
- `vault/`: generated Obsidian wiki output, organized by topic
- `runs/`: collection and generation execution logs
- `pipeline/`: automation pipeline for topic collection and vault generation
- `skills/`: repo-local Codex skill definitions for this workflow
- `AGENTS.md`: agent-facing operating guide for the refactor
- `obsidian_mcp_proxy.py`: WSL-friendly MCP proxy for Obsidian Local REST API
- `run-obsidian-mcp.cmd`: Windows launcher for the Obsidian MCP proxy

## Main outputs

- Obsidian source notes and reference docs
- Notion-ready itinerary and packing CSV exports
- MCP setup notes for Notion and Obsidian
- Packing guidance and hut notes for the Oze trip
- Refactor documentation for generating a new Obsidian vault from gathered source data

## Topic Collection

Run the MVP pipeline with:

```cmd
run-llm-wiki.cmd collect "Claude Code agent teams와 subagents 운영 방식"
```

or:

```bash
python pipeline/cli.py collect "Claude Code agent teams와 subagents 운영 방식"
```

Set `TAVILY_API_KEY` to enable automatic Tavily search. Set `LLM_WIKI_EXTERNAL_VAULT_ROOT` to also copy generated topic vaults into a separate Obsidian vault. Current local external vault path is `F:\ai-obsidian\지식창고`.

After collection, the pipeline also writes an HTML report into `F:\ai-app-dev\01-harness` and prepares `runs/{date}-{topic-slug}/notion-upload.md` for Notion MCP upload with the title format `토픽[주제]`.

Reports follow [`docs/report-writing-rules.md`](./docs/report-writing-rules.md): Korean professional learning reports with official references, real YouTube links, comparison tables, Mermaid diagrams, practice tasks, and execution priorities.

## Start here

1. Read [`agent.md`](./agent.md) for the project map and working rules.
2. Read [`AGENTS.md`](./AGENTS.md) for the LLM wiki refactor operating guide.
3. Review [`docs/README.md`](./docs/README.md) for the domain definition, PRD, scenarios, and refactor plan.
4. Review [`docs/automation-trigger.md`](./docs/automation-trigger.md) for the `[topic] 데이터를 수집해줘` workflow.
5. Review [`vault/topics/ai-coding-agent-teams/_index.md`](./vault/topics/ai-coding-agent-teams/_index.md) for the first generated topic vault.
6. Review [`pipeline/README.md`](./pipeline/README.md) for the CLI.
7. Review [`2026-oze-trekking/README.md`](./2026-oze-trekking/README.md) for the trip-specific sample dataset.
8. Use the CSV files in `2026-oze-trekking/` for Notion import or regeneration.
9. Review the skill files in `skills/` when you want Codex to reuse the same workflow.
10. For the Obsidian bridge, set `OBSIDIAN_API_KEY` in your shell before running `run-obsidian-mcp.cmd`.
11. The Codex Obsidian entry uses the local stdio proxy, so `Auth: Unsupported` is expected.
