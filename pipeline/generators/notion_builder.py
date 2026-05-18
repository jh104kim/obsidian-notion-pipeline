from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from pipeline.config import notion_destination_path
from pipeline.io_utils import write_json
from pipeline.models.notion import NotionPackage


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0)


def load_notion_parent() -> dict:
    path = notion_destination_path()
    if not path.exists():
        return {"type": "workspace"}
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("default_parent") or {"type": "workspace"}


def build_notion_package(
    topic: str,
    slug: str,
    run_dir: Path,
    html_report_path: Path | None = None,
    hyperframe_html_report_path: Path | None = None,
    hyperframe_public_url: str | None = None,
) -> NotionPackage:
    markdown_path = run_dir / "notion-upload.md"
    if hyperframe_html_report_path and markdown_path.exists():
        marker = "<!-- hyperframe-report-link -->"
        markdown = markdown_path.read_text(encoding="utf-8")
        if marker not in markdown:
            markdown = markdown.rstrip() + f"""

## Hyperframe Dynamic HTML Report

{marker}

- Hyperframe HTML: `{hyperframe_html_report_path}`
- Hyperframe Public URL: {hyperframe_public_url or "미설정"}
- Static HTML: `{html_report_path or ""}`
- 용도: Notion 업로드 전 Markdown 보고서를 동적 슬라이드형 HTML로 변환한 검토 산출물입니다.
- 참고: Public URL이 설정된 경우 Notion embed block으로 삽입할 수 있습니다. 미설정 상태에서는 로컬 파일 경로만 보존합니다.
"""
            markdown_path.write_text(markdown.rstrip() + "\n", encoding="utf-8")
    package = NotionPackage(
        topic=topic,
        slug=slug,
        title=f"토픽[{topic}]",
        parent=load_notion_parent(),
        content_markdown_path=markdown_path,
        html_report_path=html_report_path,
        hyperframe_html_report_path=hyperframe_html_report_path,
        hyperframe_public_url=hyperframe_public_url,
        blocks=[],
        created_at=now(),
    )
    write_json(run_dir / "notion-package.json", package.model_dump(mode="json"))
    write_json(
        run_dir / "notion-payload.json",
        {
            "parent": package.parent,
            "pages": [
                {
                    "properties": {"title": package.title},
                    "content_markdown_path": str(package.content_markdown_path),
                    "html_report_path": str(package.html_report_path) if package.html_report_path else None,
                    "hyperframe_html_report_path": str(package.hyperframe_html_report_path) if package.hyperframe_html_report_path else None,
                    "hyperframe_public_url": package.hyperframe_public_url,
                }
            ],
        },
    )
    return package
