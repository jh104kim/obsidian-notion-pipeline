from __future__ import annotations

import datetime as dt
import json
import shutil
from pathlib import Path
from urllib.parse import quote

from pipeline.config import report_public_base_url, report_public_dir


def now_iso() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0).isoformat()


def publish_hyperframe_report(
    slug: str,
    hyperframe_html_path: Path,
    public_dir: Path | None = None,
    public_base_url: str | None = None,
) -> dict:
    if not hyperframe_html_path.exists():
        raise FileNotFoundError(f"Hyperframe HTML not found: {hyperframe_html_path}")

    target_dir = public_dir or report_public_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / hyperframe_html_path.name
    shutil.copy2(hyperframe_html_path, target_path)

    base_url = (public_base_url or report_public_base_url() or "").rstrip("/")
    public_url = f"{base_url}/{quote(target_path.name)}" if base_url else None
    metadata = {
        "slug": slug,
        "published_at": now_iso(),
        "source_html_path": str(hyperframe_html_path),
        "published_html_path": str(target_path),
        "public_base_url": base_url or None,
        "public_url": public_url,
        "status": "published" if public_url else "staged_without_public_url",
        "note": (
            "Embed this public_url in Notion."
            if public_url
            else "Set LLM_WIKI_REPORT_PUBLIC_BASE_URL to create a Notion-embeddable URL."
        ),
    }
    (target_dir / f"{hyperframe_html_path.stem}.publish.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return metadata
