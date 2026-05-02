---
name: travel-oze-github-publish-initial
description: Use when initializing this project as a Git repository, creating the first commit, and pushing the travel-oze workspace to its GitHub remote.
---

# GitHub Publish Initial

Use this skill when the goal is to publish the initial repository state for the Oze planning workspace.

## Workflow

1. Initialize the repo if needed.
2. Add the project docs, scripts, and generated exports.
3. Create an intentional initial commit.
4. Configure the remote.
5. Push the default branch.

## Project References

- [`README.md`](../../README.md)
- [`agent.md`](../../agent.md)

## Guardrails

- Avoid committing secrets.
- Keep the initial commit focused on the current project state.
- If WSL auth fails, use the Windows Git path or another authenticated Git client.

