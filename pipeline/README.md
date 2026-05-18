# Pipeline

Automation code lives here.

Planned modules:

- `collect/`: source discovery and capture
- `ingest/`: file and connector ingestion
- `normalize/`: entity and relation normalization
- `generate/`: Obsidian Markdown generation
- `validate/`: source, link, and quality checks

CLI:

```bash
python pipeline/cli.py collect "topic"
python pipeline/cli.py build-vault topic-slug
python pipeline/cli.py validate topic-slug
python pipeline/cli.py report topic-slug
```

Windows wrapper:

```cmd
run-llm-wiki.cmd collect "Claude Code subagents"
```

## Environment

Create a local `.env` from `.env.example` or set these variables in your shell:

```text
TAVILY_API_KEY=...
LLM_WIKI_EXTERNAL_VAULT_ROOT=F:\ai-obsidian\지식창고
LLM_WIKI_HARNESS_ROOT=F:\ai-app-dev\01-harness
```

`TAVILY_API_KEY` enables automatic web search through Tavily. `LLM_WIKI_EXTERNAL_VAULT_ROOT` is optional; when set, the generated topic vault is copied to that external Obsidian vault root under `topics/{topic-slug}/`. `LLM_WIKI_HARNESS_ROOT` points to the HTML report automation workspace.

## Current Behavior

`collect` performs the MVP workflow:

1. Creates `sources/topics/{topic-slug}/`.
2. Creates `runs/{date}-{topic-slug}/`.
3. Uses Tavily when `TAVILY_API_KEY` is available.
4. Writes normalized source records.
5. Generates `vault/topics/{topic-slug}/`.
6. Syncs to `LLM_WIKI_EXTERNAL_VAULT_ROOT` when configured.
7. Generates an HTML report in `LLM_WIKI_HARNESS_ROOT`.
8. Writes Notion upload Markdown to `runs/{date}-{topic-slug}/notion-upload.md`.

The report body follows `docs/report-writing-rules.md` and is reused across:

- `vault/topics/{topic-slug}/Reports/Professional Learning Report.md`
- `Topic_{topic-slug}_{yyyymmdd}.html`
- `runs/{date}-{topic-slug}/notion-upload.md`

## Notion Upload

The Python CLI does not call the Notion MCP directly. After `collect`, use the generated `notion-upload.md` with the configured Notion parent from:

```text
F:\ai-app-dev\01-harness\config\notion-destination.json
```

The page title convention is:

```text
토픽[주제]
```
