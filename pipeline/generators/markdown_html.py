from __future__ import annotations

import html
import re


def render_inline(text: str) -> str:
    placeholders: list[str] = []

    def stash(value: str) -> str:
        placeholders.append(value)
        return f"\u0000{len(placeholders) - 1}\u0000"

    escaped = html.escape(text)
    escaped = re.sub(
        r"\[([^\]]+)\]\((https?://[^)]+)\)",
        lambda match: stash(f'<a href="{html.escape(match.group(2), quote=True)}">{html.escape(match.group(1))}</a>'),
        escaped,
    )
    escaped = re.sub(r"`([^`]+)`", lambda match: stash(f"<code>{match.group(1)}</code>"), escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    for index, value in enumerate(placeholders):
        escaped = escaped.replace(f"\u0000{index}\u0000", value)
    return escaped


def is_table_line(line: str) -> bool:
    stripped = line.strip()
    return stripped.startswith("|") and stripped.endswith("|") and stripped.count("|") >= 2


def is_separator(line: str) -> bool:
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell or "") for cell in cells)


def render_table(lines: list[str]) -> str:
    rows: list[list[str]] = []
    for line in lines:
        if is_separator(line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells:
            rows.append(cells)
    if not rows:
        return ""
    width = len(rows[0])
    normalized = []
    for row in rows:
        if len(row) > width:
            row = row[: width - 1] + [" | ".join(row[width - 1 :])]
        normalized.append(row + [""] * (width - len(row)))
    head = "".join(f"<th>{render_inline(cell)}</th>" for cell in normalized[0])
    body = "\n".join(
        "<tr>" + "".join(f"<td>{render_inline(cell)}</td>" for cell in row) + "</tr>"
        for row in normalized[1:]
    )
    return f"<div class=\"table-wrap\"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>"


def markdown_to_html(markdown: str) -> str:
    html_parts: list[str] = []
    lines = markdown.splitlines()
    index = 0
    in_code = False
    code_lang = ""
    code_lines: list[str] = []
    in_ul = False
    in_ol = False

    def close_lists() -> None:
        nonlocal in_ul, in_ol
        if in_ul:
            html_parts.append("</ul>")
            in_ul = False
        if in_ol:
            html_parts.append("</ol>")
            in_ol = False

    while index < len(lines):
        line = lines[index].rstrip()
        fence = re.match(r"^```([A-Za-z0-9_-]+)?\s*$", line)
        if fence:
            if in_code:
                html_parts.append(
                    f'<pre class="code-block language-{html.escape(code_lang or "text")}"><code>{html.escape(chr(10).join(code_lines))}</code></pre>'
                )
                code_lines = []
                code_lang = ""
                in_code = False
            else:
                close_lists()
                in_code = True
                code_lang = fence.group(1) or "text"
            index += 1
            continue
        if in_code:
            code_lines.append(line)
            index += 1
            continue
        if not line.strip():
            close_lists()
            index += 1
            continue
        if is_table_line(line):
            close_lists()
            table_lines = [line]
            index += 1
            while index < len(lines) and is_table_line(lines[index].rstrip()):
                table_lines.append(lines[index].rstrip())
                index += 1
            html_parts.append(render_table(table_lines))
            continue
        heading = re.match(r"^(#{1,4})\s+(.+)$", line)
        if heading:
            close_lists()
            level = len(heading.group(1))
            html_parts.append(f"<h{level}>{render_inline(heading.group(2))}</h{level}>")
            index += 1
            continue
        if line.startswith("- "):
            if in_ol:
                html_parts.append("</ol>")
                in_ol = False
            if not in_ul:
                html_parts.append("<ul>")
                in_ul = True
            html_parts.append(f"<li>{render_inline(line[2:].strip())}</li>")
            index += 1
            continue
        ordered = re.match(r"^\d+\.\s+(.+)$", line)
        if ordered:
            if in_ul:
                html_parts.append("</ul>")
                in_ul = False
            if not in_ol:
                html_parts.append("<ol>")
                in_ol = True
            html_parts.append(f"<li>{render_inline(ordered.group(1).strip())}</li>")
            index += 1
            continue
        close_lists()
        html_parts.append(f"<p>{render_inline(line)}</p>")
        index += 1
    close_lists()
    if code_lines:
        html_parts.append(f'<pre class="code-block"><code>{html.escape(chr(10).join(code_lines))}</code></pre>')
    return "\n".join(part for part in html_parts if part)
