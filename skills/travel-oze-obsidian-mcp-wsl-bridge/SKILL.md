---
name: travel-oze-obsidian-mcp-wsl-bridge
description: Use when Obsidian runs on Windows but Codex runs in WSL, and you need to bridge to the vault through the Local REST API, a proxy, or direct file placement.
---

# Obsidian MCP WSL Bridge

Use this skill when Obsidian is installed on Windows but Codex is working from WSL and cannot reach the vault directly.

## Workflow

1. Verify the Obsidian Local REST API is enabled.
2. Confirm whether the API is reachable from WSL or only from Windows localhost.
3. If direct access fails, use the repo proxy script or Windows launcher.
4. Read or write vault files through the REST API or deterministic file copies.
5. Verify the vault contents after each write.

## Project References

- [`obsidian_mcp_proxy.py`](../../obsidian_mcp_proxy.py)
- [`run-obsidian-mcp.cmd`](../../run-obsidian-mcp.cmd)
- [`2026-oze-trekking/04_mcp-setup.md`](../../2026-oze-trekking/04_mcp-setup.md)

## Guardrails

- Treat Windows `127.0.0.1` and WSL `127.0.0.1` as different network scopes.
- Do not store the Obsidian API key in the repository.
- Prefer a small proxy when the upstream MCP server cannot see the Windows API directly.

