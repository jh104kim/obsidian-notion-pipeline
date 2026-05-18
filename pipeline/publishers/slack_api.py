from __future__ import annotations

import json
import urllib.error
import urllib.request
from pathlib import Path

from pipeline.config import ROOT, slack_bot_token, slack_default_channel_id
from pipeline.io_utils import write_json


def load_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def project_slack_config_path() -> Path:
    return ROOT / "config" / "slack-channels.json"


def global_slack_config_path() -> Path:
    return Path.home() / ".codex" / "config" / "slack-channels.json"


def load_channel_config() -> dict:
    for path in (project_slack_config_path(), global_slack_config_path()):
        data = load_json(path)
        if data:
            return data
    return {}


def resolve_channel_id(channel: str | None) -> tuple[str | None, str]:
    env_channel_id = slack_default_channel_id()
    if env_channel_id and not channel:
        return env_channel_id, "env:LLM_WIKI_SLACK_CHANNEL_ID"

    requested = (channel or "교육").strip()
    if requested.startswith("C"):
        return requested, "direct_id"
    if env_channel_id and requested in {"교육", "#교육", "learn", "study", "tutorial"}:
        return env_channel_id, "env:LLM_WIKI_SLACK_CHANNEL_ID"

    config = load_channel_config()
    channels = config.get("channels", {}) if isinstance(config.get("channels"), dict) else {}
    needle = requested.lstrip("#").lower()
    for name, item in channels.items():
        aliases = item.get("aliases", []) if isinstance(item, dict) else []
        candidates = [name, f"#{name}", *aliases]
        if any(str(candidate).lstrip("#").lower() == needle for candidate in candidates):
            return item.get("id"), f"config:{name}"
    return None, "unresolved"


def slack_request(path: str, payload: dict, token: str, timeout_seconds: int = 30) -> dict:
    request = urllib.request.Request(
        f"https://slack.com/api/{path}",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=utf-8",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout_seconds) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        return {"ok": False, "error": f"http_{exc.code}", "detail": detail}
    except urllib.error.URLError as exc:
        return {"ok": False, "error": "url_error", "detail": str(exc)}
    except TimeoutError as exc:
        return {"ok": False, "error": "timeout", "detail": str(exc)}


def post_slack_package(package_path: Path, channel: str | None = None, timeout_seconds: int = 30) -> dict:
    token = slack_bot_token()
    package = load_json(package_path)
    result_path = package_path.parent / "slack-post-result.json"
    channel_id, channel_source = resolve_channel_id(channel or package.get("channel"))
    base_result = {
        "channel": channel or package.get("channel") or "교육",
        "channel_id": channel_id,
        "channel_source": channel_source,
        "source_package": str(package_path),
    }
    if not token:
        result = {**base_result, "ok": False, "status": "skipped_missing_token", "error": "SLACK_BOT_TOKEN is not configured."}
        write_json(result_path, result)
        return result
    if not channel_id:
        result = {**base_result, "ok": False, "status": "skipped_missing_channel", "error": "Slack channel could not be resolved."}
        write_json(result_path, result)
        return result

    response = slack_request(
        "chat.postMessage",
        {"channel": channel_id, "text": package.get("text", ""), "mrkdwn": True, "unfurl_links": False, "unfurl_media": False},
        token,
        timeout_seconds=timeout_seconds,
    )
    if response.get("ok"):
        result = {
            **base_result,
            "ok": True,
            "status": "posted",
            "ts": response.get("ts"),
            "slack_response": response,
        }
    else:
        result = {
            **base_result,
            "ok": False,
            "status": "failed",
            "error": response.get("error") or "unknown_error",
            "slack_response": response,
        }
    write_json(result_path, result)
    return result
