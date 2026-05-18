from __future__ import annotations

from datetime import datetime
from pathlib import Path

from pydantic import BaseModel, Field


class NotionPackage(BaseModel):
    topic: str
    slug: str
    title: str
    parent: dict
    content_markdown_path: Path
    html_report_path: Path | None = None
    hyperframe_html_report_path: Path | None = None
    hyperframe_public_url: str | None = None
    blocks: list[dict] = Field(default_factory=list)
    created_at: datetime
    retry_note: str = "Use this package to retry upload if Notion upload fails."
