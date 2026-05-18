from __future__ import annotations

import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_HARNESS_ROOT = Path(r"F:\ai-app-dev\01-harness")
DEFAULT_EXTERNAL_VAULT_ROOT = Path(r"F:\ai-obsidian\지식창고")


def load_dotenv() -> None:
    for name in (".env", ".env.local"):
        path = ROOT / name
        if not path.exists():
            continue
        for raw_line in path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def harness_root() -> Path:
    return Path(os.environ.get("LLM_WIKI_HARNESS_ROOT", str(DEFAULT_HARNESS_ROOT)))


def external_vault_root() -> Path | None:
    value = os.environ.get("LLM_WIKI_EXTERNAL_VAULT_ROOT", "").strip()
    return Path(value) if value else None


def notion_destination_path() -> Path:
    return harness_root() / "config" / "notion-destination.json"


def notion_token() -> str | None:
    return os.environ.get("NOTION_TOKEN", "").strip() or None


def notion_parent_page_id() -> str | None:
    return os.environ.get("NOTION_PARENT_PAGE_ID", "").strip() or None


def slack_bot_token() -> str | None:
    return os.environ.get("SLACK_BOT_TOKEN", "").strip() or os.environ.get("SLACK_API_TOKEN", "").strip() or None


def slack_default_channel() -> str:
    return os.environ.get("LLM_WIKI_SLACK_CHANNEL", "").strip() or "교육"


def slack_default_channel_id() -> str | None:
    return os.environ.get("LLM_WIKI_SLACK_CHANNEL_ID", "").strip() or None


def report_public_base_url() -> str | None:
    value = os.environ.get("LLM_WIKI_REPORT_PUBLIC_BASE_URL", "").strip()
    return value.rstrip("/") if value else None


def report_public_dir() -> Path:
    value = os.environ.get("LLM_WIKI_REPORT_PUBLIC_DIR", "").strip()
    return Path(value) if value else harness_root() / "public" / "reports"


def github_token() -> str | None:
    return os.environ.get("GITHUB_TOKEN", "").strip() or None


def youtube_api_key() -> str | None:
    return os.environ.get("YOUTUBE_API_KEY", "").strip() or None


def youtube_access_token() -> str | None:
    return os.environ.get("YOUTUBE_ACCESS_TOKEN", "").strip() or None
