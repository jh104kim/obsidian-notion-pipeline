---
name: llm-wiki-quality-review
description: Use to review generated topic vaults for source coverage, broken links, missing provenance, and low-confidence claims.
---

# LLM Wiki Quality Review

## Workflow

1. Inspect `vault/topics/{topic-slug}/`.
2. Check that each note has frontmatter.
3. Check that factual notes include source links.
4. Verify official claims use official sources.
5. Confirm community links are labeled as candidates.
6. List broken links, duplicate concepts, and missing provenance.
7. Update `_reports/validation.md`.
8. Confirm the HTML report and Notion upload Markdown exist after collection.
9. Confirm the required professional report sections are present.
10. Confirm `link-quality.json`, `github-quality.json`, `youtube-quality.json`, and `.state.json` when operational verification was run.

## Guardrails

- Do not silently promote `needs-review` to `reviewed`.
- Separate validation findings from recommendations.
- Prefer concise, actionable report entries.
- Flag missing YouTube links, missing Mermaid diagrams, and missing execution priorities.
- Confirm Notion retry artifacts exist before upload: `notion-package.json` and `notion-payload.json`.
