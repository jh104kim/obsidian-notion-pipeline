# Vault Architecture

## Principles

- Generated notes must be easy to delete and regenerate.
- Curated notes must be protected from automated overwrite.
- Source provenance must be visible in each note.
- Folder names should reflect user navigation, not implementation internals.
- Filenames should be stable, readable, and collision-resistant.

## Proposed Vault Layout

```text
vault/
  .obsidian/
  Home.md
  Sources/
  Entities/
    Documents/
    Projects/
    People/
    Organizations/
    Places/
    Events/
    Tasks/
    Concepts/
    Items/
  Maps/
  Curated/
  _attachments/
  _reports/
```

## Note Types

- Source notes: summarize or mirror source material.
- Entity notes: one page per normalized entity.
- Map notes: index pages such as project maps, timeline maps, and topic maps.
- Curated notes: user-authored synthesis pages.
- Report notes: generated validation and change reports.

## Generated Note Sections

Recommended section order:

1. Summary
2. Key Properties
3. Related Notes
4. Source Evidence
5. Review Notes

## Link Rules

- Use Obsidian wikilinks for known entities.
- Use aliases when display names differ from filenames.
- Avoid generating speculative links without confidence metadata.
- Write unresolved link candidates into `_reports/link-candidates.md`.

## Manual Edit Rule

Generated notes should include a marker such as:

```markdown
<!-- generated: do not edit directly; update source or curated note instead -->
```

Curated notes should not include this marker and should never be overwritten by the generation pipeline.
