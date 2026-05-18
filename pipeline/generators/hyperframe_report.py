from __future__ import annotations

import datetime as dt
import html
import json
import re
from pathlib import Path

from pipeline.io_utils import write_json


def date_part() -> str:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime("%Y%m%d")


def strip_markdown(value: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    text = re.sub(r"[*_`>#|]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_section(markdown: str, heading: str, limit: int = 360) -> str:
    pattern = re.compile(rf"^##\s+{re.escape(heading)}\s*$", re.MULTILINE)
    match = pattern.search(markdown)
    if not match:
        return ""
    next_match = re.search(r"^##\s+", markdown[match.end() :], re.MULTILINE)
    end = match.end() + next_match.start() if next_match else len(markdown)
    return strip_markdown(markdown[match.end() : end])[:limit]


def extract_bullets(markdown: str, max_items: int = 5) -> list[str]:
    bullets = []
    for line in markdown.splitlines():
        if line.startswith("- ") and len(line) > 4:
            text = strip_markdown(line[2:])
            if text and text not in bullets:
                bullets.append(text[:150])
        if len(bullets) >= max_items:
            break
    return bullets


def extract_table_rows(markdown: str, heading: str, max_rows: int = 5) -> list[list[str]]:
    pattern = re.compile(rf"^###?\s+{re.escape(heading)}\s*$", re.MULTILINE)
    match = pattern.search(markdown)
    search_area = markdown[match.end() :] if match else markdown
    lines = [line.strip() for line in search_area.splitlines()]
    table_lines: list[str] = []
    started = False
    for line in lines:
        if line.startswith("|") and line.endswith("|"):
            table_lines.append(line)
            started = True
            continue
        if started:
            break
    rows: list[list[str]] = []
    for line in table_lines:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if cells and not all(re.fullmatch(r":?-{3,}:?", cell or "") for cell in cells):
            rows.append(cells)
    return rows[:max_rows]


def extract_execution_priorities(markdown: str, max_items: int = 5) -> list[str]:
    match = re.search(r"### 실행 우선순위\s*(.+?)(?:\n## |\Z)", markdown, flags=re.DOTALL)
    if not match:
        return []
    items = []
    for line in match.group(1).splitlines():
        ordered = re.match(r"\d+\.\s+(.+)", line.strip())
        if ordered:
            items.append(strip_markdown(ordered.group(1))[:150])
        if len(items) >= max_items:
            break
    return items


def executive_cells(markdown: str) -> dict[str, str]:
    rows = extract_table_rows(markdown, "0. Executive Summary", 8)
    result: dict[str, str] = {}
    for row in rows[1:]:
        if len(row) >= 2:
            result[strip_markdown(row[0])] = strip_markdown(row[1])
    return result


def build_slides(topic: str, slug: str, markdown: str, source_count: int, official_count: int, html_path: Path | None) -> list[dict]:
    summary = executive_cells(markdown)
    one_liner = summary.get("한 줄 결론") or extract_section(markdown, "1. 주제 개요", 260)
    practical = summary.get("실무 적용성") or "작게 시작하고, 반복 패턴을 규칙과 검증으로 고정한 뒤 운영화합니다."
    concept_rows = extract_table_rows(markdown, "2.1 핵심 개념", 6)
    component_rows = extract_table_rows(markdown, "2.2 구성 요소", 6)
    priorities = extract_execution_priorities(markdown) or [
        "공식 문서 3개 이상 확인",
        "최소 예제 실행",
        "작은 업무 시나리오에 적용",
        "검증 명령과 리뷰 기준 작성",
        "반복 작업만 자동화로 승격",
    ]
    concept_table = concept_rows[1:] if len(concept_rows) > 1 else [
        ["AGENTS.md", "repo별 작업 규칙", "반복 작업 기준 고정"],
        ["Skill", "업무 지식 패키지", "반복 업무 표준화"],
        ["Automation", "일정/조건 기반 실행", "정기 업무 자동화"],
        ["Human review", "사람 승인 단계", "자동화 리스크 제어"],
    ]
    component_table = component_rows[1:] if len(component_rows) > 1 else [
        ["Input", "문서/이슈/코드 수집", "작업 brief"],
        ["Instruction", "AGENTS.md/Skill", "실행 지시"],
        ["Execution", "Codex 도구 실행", "diff/report"],
        ["Verification", "테스트/리뷰", "승인/수정"],
        ["Publishing", "PR/Notion/HTML", "공유 산출물"],
    ]
    return [
        {
            "id": "hero",
            "type": "hero",
            "title": topic,
            "content": one_liner[:300],
            "theme": "light",
        },
        {
            "id": "operating-model",
            "type": "flow",
            "title": "운영 모델",
            "steps": ["Input", "Instruction", "Execution", "Verification", "Publishing"],
            "content": practical[:320],
            "theme": "dark",
        },
        {
            "id": "core-concepts",
            "type": "table",
            "title": "핵심 운영 요소",
            "headers": ["요소", "설명", "실무적 의미"],
            "rows": concept_table[:5],
            "content": "",
            "theme": "light",
        },
        {
            "id": "system-components",
            "type": "table",
            "title": "자동화 구성 계층",
            "headers": ["계층", "역할", "산출물"],
            "rows": [row[:3] for row in component_table[:5]],
            "content": "",
            "theme": "parchment",
        },
        {
            "id": "priorities",
            "type": "insights",
            "title": "실행 우선순위",
            "insights": priorities,
            "reportPath": "",
            "theme": "dark",
        },
    ]


def render_html(topic: str, slug: str, slides: list[dict], data_path: Path) -> str:
    payload = json.dumps(slides, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hyperframe Report - {html.escape(topic)}</title>
  <style>
    @import url('https://cdn.jsdelivr.net/gh/fonts-archive/Paperlogy/Paperlogy.css');
    :root {{ --blue:#034EA2; --ink:#1d1d1f; --paper:#f5f5f7; --line:#d2d2d7; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:#000; font-family:Paperlogy, 'Malgun Gothic', sans-serif; color:var(--ink); overflow:hidden; }}
    #stage {{ width:100vw; height:100vh; display:grid; place-items:center; }}
    .slide {{ width:min(100vw, 1920px); height:min(56.25vw, 100vh); min-height:620px; background:#fff; padding:72px 90px; display:none; position:relative; overflow:hidden; }}
    .slide.active {{ display:flex; flex-direction:column; justify-content:center; }}
    .slide.dark {{ background:#1d1d1f; color:#fff; }}
    .slide.parchment {{ background:var(--paper); }}
    h1 {{ font-size:72px; line-height:1.08; margin:0 0 28px; letter-spacing:0; }}
    h2 {{ font-size:56px; line-height:1.12; margin:0 0 38px; letter-spacing:0; }}
    p {{ font-size:28px; line-height:1.58; max-width:1420px; color:#424245; }}
    .dark p {{ color:#f5f5f7; }}
    .kpis {{ display:grid; grid-template-columns:repeat(3, 1fr); gap:24px; }}
    .kpi {{ border:1px solid var(--line); border-radius:8px; padding:32px; background:rgba(255,255,255,.08); }}
    .kpi strong {{ display:block; font-size:76px; color:var(--blue); }}
    .kpi span {{ font-size:24px; }}
    .flow {{ display:grid; grid-template-columns:repeat(5, 1fr); gap:14px; align-items:center; }}
    .step {{ background:var(--blue); color:#fff; border-radius:8px; padding:28px 18px; min-height:124px; display:grid; place-items:center; text-align:center; font-size:24px; font-weight:800; }}
    table {{ width:100%; border-collapse:collapse; font-size:24px; background:#fff; }}
    th,td {{ border-bottom:1px solid var(--line); padding:20px; text-align:left; vertical-align:top; }}
    th {{ background:var(--paper); }}
    .insights {{ display:grid; gap:18px; max-width:1450px; }}
    .insight {{ font-size:30px; line-height:1.45; border-left:8px solid var(--blue); padding:18px 24px; background:rgba(3,78,162,.08); border-radius:8px; }}
    .dark .insight {{ background:rgba(255,255,255,.08); }}
    .hud {{ position:fixed; left:24px; right:24px; bottom:20px; display:flex; align-items:center; justify-content:space-between; color:#fff; font-size:14px; }}
    .bar {{ height:5px; background:rgba(255,255,255,.25); flex:1; margin:0 18px; border-radius:999px; overflow:hidden; }}
    .bar > div {{ height:100%; width:0%; background:var(--blue); }}
    button {{ background:var(--blue); color:#fff; border:0; border-radius:999px; padding:10px 16px; font-weight:800; cursor:pointer; }}
  </style>
</head>
<body>
  <div id="stage"></div>
  <div class="hud">
    <button onclick="prev()">Prev</button>
    <div class="bar"><div id="progress"></div></div>
    <button onclick="next()">Next</button>
  </div>
  <script type="application/json" id="slides-data">{payload}</script>
  <script>
    const slides = JSON.parse(document.getElementById('slides-data').textContent);
    let index = 0;
    const stage = document.getElementById('stage');
    function esc(v) {{ return String(v ?? '').replace(/[&<>"']/g, s => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[s])); }}
    function renderSlide(slide) {{
      const cls = `slide ${{slide.theme || 'light'}}`;
      if (slide.type === 'kpi') return `<section class="${{cls}}"><h2>${{esc(slide.title)}}</h2><div class="kpis">${{(slide.kpis||[]).map(k=>`<div class="kpi"><strong>${{esc(k.value)}}</strong><span>${{esc(k.label)}}</span></div>`).join('')}}</div><div class="insights">${{(slide.insights||[]).map(i=>`<div class="insight">${{esc(i)}}</div>`).join('')}}</div></section>`;
      if (slide.type === 'flow') return `<section class="${{cls}}"><h2>${{esc(slide.title)}}</h2><div class="flow">${{(slide.steps||[]).map(s=>`<div class="step">${{esc(s)}}</div>`).join('')}}</div><p>${{esc(slide.content||'')}}</p></section>`;
      if (slide.type === 'table') return `<section class="${{cls}}"><h2>${{esc(slide.title)}}</h2><table><thead><tr>${{(slide.headers||[]).map(h=>`<th>${{esc(h)}}</th>`).join('')}}</tr></thead><tbody>${{(slide.rows||[]).map(r=>`<tr>${{r.map(c=>`<td>${{esc(c)}}</td>`).join('')}}</tr>`).join('')}}</tbody></table><p>${{esc(slide.content||'')}}</p></section>`;
      if (slide.type === 'insights') return `<section class="${{cls}}"><h2>${{esc(slide.title)}}</h2><div class="insights">${{(slide.insights||[]).map(i=>`<div class="insight">${{esc(i)}}</div>`).join('')}}</div><p>${{esc(slide.reportPath||'')}}</p></section>`;
      return `<section class="${{cls}}"><h1>${{esc(slide.title)}}</h1><p>${{esc(slide.content)}}</p></section>`;
    }}
    function draw() {{
      stage.innerHTML = slides.map(renderSlide).join('');
      [...stage.children].forEach((el, i) => el.classList.toggle('active', i === index));
      document.getElementById('progress').style.width = `${{((index + 1) / slides.length) * 100}}%`;
      location.hash = `slide-${{index + 1}}`;
    }}
    function next() {{ index = Math.min(slides.length - 1, index + 1); draw(); }}
    function prev() {{ index = Math.max(0, index - 1); draw(); }}
    document.addEventListener('keydown', e => {{ if (e.key === 'ArrowRight' || e.key === ' ') next(); if (e.key === 'ArrowLeft') prev(); }});
    draw();
  </script>
  <!-- Hyperframes-compatible dynamic report. Data source: {html.escape(str(data_path))} -->
</body>
</html>"""


def build_hyperframe_report(
    topic: str,
    slug: str,
    markdown_path: Path,
    harness_root: Path,
    source_count: int,
    official_count: int,
    static_html_path: Path | None = None,
) -> Path:
    markdown = markdown_path.read_text(encoding="utf-8")
    data_dir = harness_root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    html_path = harness_root / f"Hyperframe_{slug}_{date_part()}.html"
    data_path = data_dir / f"hyperframe_{slug}_{date_part()}.json"
    slides = build_slides(topic, slug, markdown, source_count, official_count, static_html_path)
    write_json(data_path, slides)
    html_path.write_text(render_html(topic, slug, slides, data_path), encoding="utf-8")
    return html_path
