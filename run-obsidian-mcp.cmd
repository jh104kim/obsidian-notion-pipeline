@echo off
if "%OBSIDIAN_API_KEY%"=="" (
  echo OBSIDIAN_API_KEY is required.
  exit /b 1
)
wsl.exe env OBSIDIAN_API_KEY=%OBSIDIAN_API_KEY% python3 /mnt/f/ai-app-dev/03-obsidian-notion/obsidian_mcp_proxy.py
