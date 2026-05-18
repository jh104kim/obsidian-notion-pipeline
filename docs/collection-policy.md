# Collection Policy

## Principles

- Collect enough source context to make the vault useful without copying full articles or documentation pages.
- Keep links to primary sources in every generated note.
- Distinguish official, primary, community, and inferred content.
- Store raw or captured material only when licensing and project needs allow it.
- Prefer concise extracted notes over large copied source text.

## Allowed Source Types

- Local files: Markdown, CSV, JSON, YAML, PDFs, exports
- Notion databases and pages
- Obsidian vaults
- Web pages
- Official documentation sites
- GitHub repositories, issues, discussions, and changelogs
- YouTube or webinar pages for learning references
- DB/API exports provided by the user

## Web Collection Rules

- Use official links first.
- Use Firecrawl for search and page extraction when a page needs structured capture.
- Use Tavily when configured for broad web discovery or secondary search.
- Use general web search as a fallback or cross-check.
- Do not treat third-party blog posts as authoritative when official docs exist.
- Mark community learning links separately from official references.

## YouTube and Learning Links

Learning links should be stored with:

- title
- creator or host
- URL
- official or community classification
- why it is useful
- date if visible

Do not summarize a full video unless transcript content is available and the source permits it. Prefer describing why the video is relevant.

## Local Secret Handling

API keys must not be committed. Use environment variables or ignored local `.env` files:

```text
TAVILY_API_KEY=...
LLM_WIKI_EXTERNAL_VAULT_ROOT=F:\ai-obsidian\지식창고
LLM_WIKI_HARNESS_ROOT=F:\ai-app-dev\01-harness
```

The repository includes `.env.example` only.

When `LLM_WIKI_EXTERNAL_VAULT_ROOT` is configured, generated topic vaults are synced directly under that root:

```text
F:\ai-obsidian\지식창고\{topic-slug}\
```

## Provenance Fields

Each source entry should include:

```yaml
title:
url:
source_type:
publisher:
official: true
captured_at:
notes:
```
