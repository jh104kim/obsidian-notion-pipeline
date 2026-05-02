@echo off
if "%OBSIDIAN_API_KEY%"=="" (
  echo OBSIDIAN_API_KEY is required.
  exit /b 1
)
"C:\Users\user\.local\bin\uvx.exe" mcp-obsidian
