from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

from pipeline.io_utils import ensure_dir, write_json, write_text


MAX_SLACK_TEXT = 3500


def now() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0).isoformat()


def strip_markdown(value: str) -> str:
    value = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1: \2", value)
    value = re.sub(r"`([^`]+)`", r"\1", value)
    value = value.replace("**", "")
    return re.sub(r"\s+", " ", value).strip()


def section_text(markdown: str, heading: str, limit: int = 900) -> str:
    pattern = re.compile(
        rf"^##\s+{re.escape(heading)}\s*$([\s\S]*?)(?=^##\s+|\Z)",
        flags=re.MULTILINE,
    )
    match = pattern.search(markdown)
    if not match:
        return ""
    text = strip_markdown(match.group(1))
    return text[: limit - 1].rstrip() + "..." if len(text) > limit else text


def section_lines(markdown: str, heading: str, max_lines: int = 4) -> list[str]:
    pattern = re.compile(
        rf"^##\s+{re.escape(heading)}\s*$([\s\S]*?)(?=^##\s+|\Z)",
        flags=re.MULTILINE,
    )
    match = pattern.search(markdown)
    if not match:
        return []
    lines: list[str] = []
    in_code = False
    for raw_line in match.group(1).splitlines():
        line = raw_line.strip()
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not line:
            continue
        if line.startswith("|") or line.startswith("```") or line.startswith("### Top"):
            continue
        if line.startswith("### "):
            continue
        line = re.sub(r"^\d+\.\s+", "", line)
        line = re.sub(r"^-\s+", "", line)
        line = strip_markdown(line)
        if line:
            lines.append(line)
        if len(lines) >= max_lines:
            break
    return lines


def bullets(items: list[str], fallback: str, max_chars_per_item: int = 180) -> list[str]:
    selected = items or [fallback]
    result = []
    for item in selected:
        item = item[: max_chars_per_item - 1].rstrip() + "..." if len(item) > max_chars_per_item else item
        result.append(f"- {item}")
    return result


def first_table_value(markdown: str, label: str) -> str:
    for line in markdown.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0] == label:
            return strip_markdown(cells[1])
    return ""


def first_heading(markdown: str) -> str:
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return "Topic Learning Report"


def load_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def link_line(label: str, url: str | None) -> str:
    if url and url.startswith("http"):
        return f"- {label}: <{url}|열기>"
    return ""


def artifact_line(label: str, path: Path | str | None) -> str:
    if not path:
        return ""
    return f"- {label}: `{path}`"


def compact_lines(lines: list[str], max_chars: int = MAX_SLACK_TEXT) -> str:
    text = "\n".join(line for line in lines if line.strip()).strip()
    if len(text) <= max_chars:
        return text
    return text[: max_chars - 20].rstrip() + "\n...(truncated)"


def build_slack_message(topic: str, slug: str, run_dir: Path) -> dict:
    markdown_path = run_dir / "notion-upload.md"
    markdown = markdown_path.read_text(encoding="utf-8") if markdown_path.exists() else ""
    notion_result = load_json(run_dir / "notion-upload-result.json")
    hyperframe_publish = load_json(run_dir / "hyperframe-publish.json")
    notion_url = notion_result.get("url")
    hyperframe_public_url = hyperframe_publish.get("public_url")
    hyperframe_html_path = hyperframe_publish.get("source_html_path") or hyperframe_publish.get("published_html_path")

    title = topic or first_heading(markdown).replace(" Professional Learning Report", "")
    one_liner = first_table_value(markdown, "한 줄 결론") or section_text(markdown, "0. Executive Summary", 320)
    concept_lines = section_lines(markdown, "1. 주제 개요", 3)
    structure_lines = section_lines(markdown, "3. 아키텍처 / 구조 분석", 3)
    practice_lines = section_lines(markdown, "12. 실습 과제", 4)
    priority_lines = section_lines(markdown, "14. 최종 요약", 4)

    lines = [
        f"*교육 자료 업데이트*",
        f"*토픽*: {title}",
        "",
        "*개념*",
        f"- {one_liner}" if one_liner else f"- {title} 보고서가 생성되었습니다.",
        *bullets(concept_lines, "보고서에서 주제 개요와 적용 배경을 확인합니다.")[:2],
        "",
        "*구조*",
        *bullets(structure_lines, "Obsidian vault, HTML report, Notion page 산출물이 생성되었습니다.")[:3],
        "",
        "*실습 순서*",
        *bullets(practice_lines, "Notion 보고서 확인 -> 체크리스트 실행 -> 산출물 리뷰 순서로 진행합니다.")[:4],
        "",
        "*다음 학습*",
        *bullets(priority_lines, "실행 우선순위와 후속 주제를 보고 다음 실습을 고릅니다.")[:4],
        "",
        "*링크*",
        link_line("Notion", notion_url),
        link_line("Hyperframe", hyperframe_public_url),
        artifact_line("로컬 Hyperframe HTML", hyperframe_html_path if not hyperframe_public_url else None),
        artifact_line("Run log", run_dir),
    ]
    text = compact_lines(lines)
    package = {
        "topic": topic,
        "slug": slug,
        "channel": "교육",
        "text": text,
        "notion_url": notion_url,
        "hyperframe_public_url": hyperframe_public_url,
        "hyperframe_html_path": hyperframe_html_path,
        "content_markdown_path": str(markdown_path),
        "created_at": now(),
        "retry_note": "Use `python pipeline/cli.py slack-post topic-slug --channel 교육` after Slack token configuration.",
    }
    write_text(run_dir / "slack-message.md", text)
    write_json(run_dir / "slack-payload.json", package)
    return package
