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

Set `TAVILY_API_KEY` to enable automatic Tavily search. Set `LLM_WIKI_EXTERNAL_VAULT_ROOT` to also copy generated topic vaults into a separate Obsidian vault. Current local external vault path is `F:\ai-obsidian\지식창고`; generated topic vaults are copied directly below it as `F:\ai-obsidian\지식창고\{topic-slug}\`.

After collection, the pipeline writes static and Hyperframe HTML reports into `F:\ai-app-dev\01-harness`, prepares retryable Notion payloads, and can publish the report with `python pipeline/cli.py notion-upload topic-slug` when `NOTION_TOKEN` is configured. The title format is `토픽[주제]`.

The same report can also produce a short education-channel Slack summary:

```cmd
python pipeline/cli.py slack-package topic-slug
python pipeline/cli.py slack-post topic-slug --channel 교육
```

Slack posting uses `SLACK_BOT_TOKEN` and the configured `교육` channel. If the token is missing or invalid, the pipeline writes `slack-post-result.json` and continues unless `--strict` is used.

To embed the dynamic Hyperframe report in Notion, expose the generated HTML through a public HTTPS URL and publish it before upload:

```cmd
python pipeline/cli.py publish-hyperframe topic-slug --base-url https://your-domain.example/reports
python pipeline/cli.py notion-upload topic-slug --include-hyperframe-embed
```

Reports follow [`docs/report-writing-rules.md`](./docs/report-writing-rules.md): Korean professional learning reports with official references, real YouTube links, comparison tables, Mermaid diagrams, practice tasks, and execution priorities.

For operational runs with checkpoint/resume and optional GitHub/YouTube quality verification:

```cmd
python pipeline/cli.py run "옵시디언 사용법" --resume --deep-verify
```

To include direct Notion publishing in the same run:

```cmd
python pipeline/cli.py run "옵시디언 사용법" --resume --deep-verify --publish-hyperframe --include-hyperframe-embed --upload-notion --post-slack
```

See [`docs/operations-roadmap.md`](./docs/operations-roadmap.md) for the verification, Pydantic data contract, Notion packaging, and subagent orchestration plan.

## Start here

1. Read [`agent.md`](./agent.md) for the project map and working rules.
2. Read [`AGENTS.md`](./AGENTS.md) for the LLM wiki refactor operating guide.
3. Review [`docs/README.md`](./docs/README.md) for the domain definition, PRD, scenarios, and refactor plan.
4. Review [`docs/automation-trigger.md`](./docs/automation-trigger.md) for the `[topic] 데이터를 수집해줘` workflow.
5. Review [`vault/topics/ai-coding-agent-teams/_index.md`](./vault/topics/ai-coding-agent-teams/_index.md) for the first generated topic vault.
6. Review [`pipeline/README.md`](./pipeline/README.md) for the CLI.
7. Review [`docs/operations-roadmap.md`](./docs/operations-roadmap.md) for the operational pipeline roadmap.
8. Review [`2026-oze-trekking/README.md`](./2026-oze-trekking/README.md) for the trip-specific sample dataset.
9. Use the CSV files in `2026-oze-trekking/` for Notion import or regeneration.
10. Review the skill files in `skills/` when you want Codex to reuse the same workflow.
11. For the Obsidian bridge, set `OBSIDIAN_API_KEY` in your shell before running `run-obsidian-mcp.cmd`.
12. The Codex Obsidian entry uses the local stdio proxy, so `Auth: Unsupported` is expected.
