# AGENTS

## Project Identity

This repository is evolving from a trip-specific Obsidian and Notion workflow into an LLM wiki vault builder.

The target system collects source data from files, databases, Notion, Obsidian, and web references, normalizes it into stable intermediate records, and generates a new Obsidian vault that can be used as a human-readable wiki and as LLM/RAG-ready knowledge material.

## Working Model

- Treat source data as canonical input.
- Treat generated vault notes as reproducible output.
- Preserve source references, timestamps, and confidence notes in frontmatter or source sections.
- Keep domain schema, product intent, and user scenarios in `docs/`.
- Keep automation code in `pipeline/` once implementation begins.
- Keep final generated Obsidian content in `vault/`.
- Avoid manually editing generated vault notes unless the note is explicitly marked as hand-authored.

## Target Repository Layout

```text
03-obsidian-notion/
  README.md
  AGENTS.md
  agent.md
  docs/
    README.md
    domain-definition.md
    prd.md
    refactor-plan.md
    automation-trigger.md
    collection-policy.md
    quality-standard.md
    scenarios.md
    data-model.md
    vault-architecture.md
  sources/
    markdown/
    csv/
    notion/
    db/
    web/
  schemas/
    source.schema.json
    entity.schema.json
    note-template.md
    mapping.yaml
  pipeline/
    ingest.py
    normalize.py
    build_vault.py
    link_notes.py
  vault/
    topics/
      {topic-slug}/
        _index.md
        Concepts/
        Sources/
        Learning/
        Reports/
        _reports/
  runs/
    {date}-{topic-slug}/
  skills/
```

## Agent Responsibilities

- Understand the domain before changing schemas or generated output.
- Prefer deterministic transforms for ingestion, normalization, and file generation.
- Use LLM steps for summarization, classification, tagging, title generation, and link suggestions, but record enough provenance to review the result.
- Keep the existing `2026-oze-trekking/` folder as a sample source set until the migration plan explicitly moves it.
- Do not remove existing travel workflow files during the refactor unless asked.

## Refactor Priorities

1. Define the domain and product shape in `docs/`.
2. Introduce `sources/`, `schemas/`, `pipeline/`, and `vault/` gradually.
3. Migrate `2026-oze-trekking/` into the new source model as the first sample dataset.
4. Build a repeatable vault generation command.
5. Add validation checks for missing source references, duplicate notes, and broken wikilinks.

## Automation Trigger

When the user asks `[주제] 데이터를 수집해줘`, use the topic collection workflow:

1. Register the topic in `sources/topics/{topic-slug}/manifest.yaml`.
2. Collect official and supporting sources.
3. Generate `vault/topics/{topic-slug}/`.
4. Write run logs under `runs/{date}-{topic-slug}/`.
5. Mark generated content as `needs-review`.
6. Generate the professional learning report according to `docs/report-writing-rules.md`.

The implemented CLI is:

```bash
python pipeline/cli.py collect "[topic]"
python pipeline/cli.py build-vault topic-slug
python pipeline/cli.py validate topic-slug
python pipeline/cli.py report topic-slug
```

Use `run-llm-wiki.cmd` on Windows. Read `TAVILY_API_KEY` from the environment or ignored `.env`; never commit API keys. If `LLM_WIKI_EXTERNAL_VAULT_ROOT` is set, sync the generated topic vault there as well.

Current local defaults:

- External vault: `F:\ai-obsidian\지식창고`
- Harness/report workspace: `F:\ai-app-dev\01-harness`

After `collect`, upload `runs/{date}-{topic-slug}/notion-upload.md` to Notion using the parent configured in `F:\ai-app-dev\01-harness\config\notion-destination.json`. The Notion page title must be `토픽[주제]`.

## Report Writing Contract

All topic reports must:

- Be written in Korean.
- Include English technical terms with Korean explanations.
- Progress from beginner to intermediate to advanced.
- Prefer practical judgment criteria over abstract explanation.
- Include tables, checklists, and Mermaid diagrams.
- Use real YouTube links found through search, prioritizing Korean videos.
- Prioritize official documentation.
- Mark old or unverified material as `구버전 기준 가능성 있음` or `최신성 검토 필요`.
- Never invent links.
- Clearly label assumptions.
- End with execution priorities.

The required section structure is defined in `docs/report-writing-rules.md`. Use the same report body for the Obsidian report note, HTML report, and Notion upload Markdown.
