from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from pathlib import Path

from pipeline.config import notion_parent_page_id, notion_token


NOTION_VERSION = "2022-06-28"
MAX_TEXT_LENGTH = 1900


def rich_text(text: str, annotations: dict | None = None) -> list[dict]:
    if not text:
        return []
    item = {"type": "text", "text": {"content": text[:2000]}}
    if annotations:
        item["annotations"] = annotations
    return [item]


def rich_text_segments(text: str) -> list[dict]:
    segments: list[dict] = []
    pattern = re.compile(r"(\*\*([^*]+)\*\*|`([^`]+)`|\[([^\]]+)\]\((https?://[^)]+)\))")
    pos = 0
    for match in pattern.finditer(text):
        if match.start() > pos:
            segments.extend(rich_text(text[pos : match.start()]))
        if match.group(2):
            segments.extend(rich_text(match.group(2), {"bold": True}))
        elif match.group(3):
            segments.extend(rich_text(match.group(3), {"code": True}))
        elif match.group(4) and match.group(5):
            segments.append({"type": "text", "text": {"content": match.group(4), "link": {"url": match.group(5)}}})
        pos = match.end()
    if pos < len(text):
        segments.extend(rich_text(text[pos:]))
    return segments or rich_text(text)


def text_block(block_type: str, text: str) -> dict:
    return {"object": "block", "type": block_type, block_type: {"rich_text": rich_text_segments(text)}}


def embed_block(url: str) -> dict:
    return {"object": "block", "type": "embed", "embed": {"url": url}}


def bookmark_block(url: str, caption: str) -> dict:
    return {
        "object": "block",
        "type": "bookmark",
        "bookmark": {"url": url, "caption": rich_text_segments(caption)},
    }


def chunk_text(text: str, size: int = MAX_TEXT_LENGTH) -> list[str]:
    chunks: list[str] = []
    remaining = text
    while remaining:
        chunks.append(remaining[:size])
        remaining = remaining[size:]
    return chunks or [""]


def is_markdown_table_line(line: str) -> bool:
    stripped = line.strip()
    return stripped.startswith("|") and stripped.endswith("|") and stripped.count("|") >= 2


def is_markdown_table_separator(line: str) -> bool:
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell or "") for cell in cells)


def parse_markdown_table(lines: list[str]) -> dict | None:
    rows: list[list[str]] = []
    for line in lines:
        if is_markdown_table_separator(line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells:
            rows.append(cells)
    if len(rows) < 2:
        return None
    width = len(rows[0])
    padded = []
    for row in rows:
        if len(row) > width:
            row = row[: width - 1] + [" | ".join(row[width - 1 :])]
        padded.append(row + [""] * (width - len(row)))
    return {
        "object": "block",
        "type": "table",
        "table": {
            "table_width": width,
            "has_column_header": True,
            "has_row_header": False,
            "children": [
                {
                    "object": "block",
                    "type": "table_row",
                    "table_row": {"cells": [rich_text_segments(cell) for cell in row]},
                }
                for row in padded
            ],
        },
    }


def markdown_to_blocks(markdown: str) -> list[dict]:
    blocks: list[dict] = []
    in_code = False
    code_lang = "plain text"
    code_lines: list[str] = []
    lines = markdown.splitlines()
    index = 0
    while index < len(lines):
        raw_line = lines[index]
        line = raw_line.rstrip()
        fence = re.match(r"^```([A-Za-z0-9_-]+)?\s*$", line)
        if fence:
            if in_code:
                code_text = "\n".join(code_lines)
                for chunk in chunk_text(code_text):
                    blocks.append(
                        {
                            "object": "block",
                            "type": "code",
                            "code": {
                                "rich_text": rich_text(chunk),
                                "language": "mermaid" if code_lang == "mermaid" else "plain text",
                            },
                        }
                )
                code_lines = []
                in_code = False
            else:
                in_code = True
                code_lang = fence.group(1) or "plain text"
            index += 1
            continue
        if in_code:
            code_lines.append(line)
            index += 1
            continue
        if not line:
            index += 1
            continue
        if is_markdown_table_line(line):
            table_lines = [line]
            index += 1
            while index < len(lines) and is_markdown_table_line(lines[index].rstrip()):
                table_lines.append(lines[index].rstrip())
                index += 1
            table = parse_markdown_table(table_lines)
            if table:
                blocks.append(table)
            else:
                for table_line in table_lines:
                    blocks.append(text_block("paragraph", table_line))
            continue
        heading = re.match(r"^(#{1,3})\s+(.+)$", line)
        if heading:
            level = len(heading.group(1))
            block_type = {1: "heading_1", 2: "heading_2", 3: "heading_3"}[level]
            blocks.append(text_block(block_type, heading.group(2)))
            index += 1
            continue
        if line.startswith("- "):
            blocks.append(text_block("bulleted_list_item", line[2:]))
            index += 1
            continue
        if re.match(r"^\d+\.\s+", line):
            blocks.append(text_block("numbered_list_item", re.sub(r"^\d+\.\s+", "", line)))
            index += 1
            continue
        for chunk in chunk_text(line):
            blocks.append(text_block("paragraph", chunk))
        index += 1
    if code_lines:
        for chunk in chunk_text("\n".join(code_lines)):
            blocks.append(
                {
                    "object": "block",
                    "type": "code",
                    "code": {"rich_text": rich_text(chunk), "language": "plain text"},
                }
            )
    return blocks


def normalize_parent(parent: dict) -> dict:
    env_parent = notion_parent_page_id()
    if env_parent:
        return {"page_id": env_parent}
    if parent.get("type") == "page_id" and parent.get("page_id"):
        return {"page_id": parent["page_id"]}
    if parent.get("type") == "database_id" and parent.get("database_id"):
        return {"database_id": parent["database_id"]}
    if parent.get("page_id"):
        return {"page_id": parent["page_id"]}
    if parent.get("database_id"):
        return {"database_id": parent["database_id"]}
    raise ValueError("Notion parent page_id or database_id is required.")


def notion_request(path: str, payload: dict | None, token: str, timeout_seconds: int = 30, method: str = "POST") -> dict:
    request = urllib.request.Request(
        f"https://api.notion.com/v1{path}",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Notion-Version": NOTION_VERSION,
        },
        method=method,
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout_seconds) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Notion API failed: {exc.code} {detail}") from exc


def append_blocks(page_id: str, blocks: list[dict], token: str, timeout_seconds: int) -> None:
    for index in range(0, len(blocks), 100):
        notion_request(
            f"/blocks/{page_id}/children",
            {"children": blocks[index : index + 100]},
            token,
            timeout_seconds=timeout_seconds,
            method="PATCH",
        )


def list_child_block_ids(page_id: str, token: str, timeout_seconds: int) -> list[str]:
    block_ids: list[str] = []
    cursor: str | None = None
    while True:
        suffix = f"?start_cursor={cursor}" if cursor else ""
        data = notion_request(f"/blocks/{page_id}/children{suffix}", None, token, timeout_seconds=timeout_seconds, method="GET")
        block_ids.extend(item["id"] for item in data.get("results", []) if item.get("id"))
        if not data.get("has_more"):
            return block_ids
        cursor = data.get("next_cursor")


def archive_children(page_id: str, token: str, timeout_seconds: int) -> int:
    block_ids = list_child_block_ids(page_id, token, timeout_seconds)
    for block_id in block_ids:
        notion_request(f"/blocks/{block_id}", {"archived": True}, token, timeout_seconds=timeout_seconds, method="PATCH")
    return len(block_ids)


def upload_markdown_page(package_path: Path, timeout_seconds: int = 30) -> dict:
    token = notion_token()
    if not token:
        raise RuntimeError("NOTION_TOKEN is not configured.")
    package = json.loads(package_path.read_text(encoding="utf-8"))
    markdown_path = Path(package["content_markdown_path"])
    markdown = markdown_path.read_text(encoding="utf-8")
    payload = {
        "parent": normalize_parent(package["parent"]),
        "properties": {
            "title": {
                "title": rich_text(package["title"]),
            }
        },
    }
    blocks = package_prefix_blocks(package) + markdown_to_blocks(markdown)
    payload["children"] = blocks[:100]
    response = notion_request("/pages", payload, token, timeout_seconds=timeout_seconds)
    page_id = response.get("id")
    if page_id and len(blocks) > 100:
        append_blocks(page_id, blocks[100:], token, timeout_seconds)
    upload_result = {
        "page_id": page_id,
        "url": response.get("url"),
        "title": package["title"],
        "blocks_uploaded": len(blocks),
        "source_package": str(package_path),
    }
    (package_path.parent / "notion-upload-result.json").write_text(
        json.dumps(upload_result, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return upload_result


def update_markdown_page(package_path: Path, page_id: str, timeout_seconds: int = 30) -> dict:
    token = notion_token()
    if not token:
        raise RuntimeError("NOTION_TOKEN is not configured.")
    package = json.loads(package_path.read_text(encoding="utf-8"))
    markdown_path = Path(package["content_markdown_path"])
    markdown = markdown_path.read_text(encoding="utf-8")
    blocks = package_prefix_blocks(package) + markdown_to_blocks(markdown)
    archived_count = archive_children(page_id, token, timeout_seconds)
    notion_request(
        f"/pages/{page_id}",
        {"properties": {"title": {"title": rich_text(package["title"])}}},
        token,
        timeout_seconds=timeout_seconds,
        method="PATCH",
    )
    append_blocks(page_id, blocks, token, timeout_seconds)
    upload_result = {
        "page_id": page_id,
        "url": f"https://www.notion.so/{page_id.replace('-', '')}",
        "title": package["title"],
        "blocks_archived": archived_count,
        "blocks_uploaded": len(blocks),
        "source_package": str(package_path),
        "mode": "update",
    }
    (package_path.parent / "notion-upload-result.json").write_text(
        json.dumps(upload_result, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return upload_result


def package_prefix_blocks(package: dict) -> list[dict]:
    url = package.get("hyperframe_public_url")
    if not url:
        pages = package.get("pages")
        if isinstance(pages, list) and pages:
            url = pages[0].get("hyperframe_public_url")
    if not isinstance(url, str) or not url.startswith("https://"):
        return []
    return [
        text_block("heading_2", "Hyperframe Dynamic HTML Report"),
        embed_block(url),
        bookmark_block(url, "동적 HTML 보고서 원문 열기"),
    ]
