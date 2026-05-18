from __future__ import annotations

import datetime as dt
import hashlib
import re


def today() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y-%m-%d")


def slugify(text: str) -> str:
    text = text.strip().lower()
    replacements = {
        "claude": "claude",
        "codex": "codex",
        "gemini": "gemini",
        "sub agents": "subagents",
        "sub-agents": "subagents",
        "teams": "teams",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    text = re.sub(r"[^a-z0-9가-힣]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    if re.search(r"[가-힣]", text):
        digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]
        ascii_words = re.findall(r"[a-z0-9]+", text)
        prefix = "-".join(ascii_words[:6]) or "topic"
        return f"{prefix}-{digest}"
    return text[:80].strip("-") or "topic"

