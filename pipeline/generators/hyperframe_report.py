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


def build_slides(topic: str, slug: str, markdown: str, source_count: int, official_count: int, html_path: Path | None) -> list[dict]:
    summary = extract_section(markdown, "0. Executive Summary") or extract_section(markdown, "1. 주제 개요")
    architecture = extract_section(markdown, "3. 아키텍처 / 구조 분석")
    references = extract_section(markdown, "11. 참고 자료")
    priorities = extract_section(markdown, "14. 최종 요약")
    bullets = extract_bullets(markdown)
    return [
        {
            "id": "hero",
            "type": "hero",
            "title": topic,
            "content": summary[:260] or "수집 자료 기반 LLM Wiki 전문 학습 보고서입니다.",
            "theme": "light",
        },
        {
            "id": "kpi",
            "type": "kpi",
            "title": "수집 품질 요약",
            "kpis": [
                {"value": str(source_count), "label": "수집 소스"},
                {"value": str(official_count), "label": "공식/1차 소스"},
                {"value": f"{round((official_count / source_count) * 100) if source_count else 0}%", "label": "공식 자료 비율"},
            ],
            "insights": bullets[:3] or ["공식 자료와 검증 결과를 기준으로 보고서를 재구성했습니다."],
            "theme": "dark",
        },
        {
            "id": "architecture",
            "type": "flow",
            "title": "Workflow",
            "steps": ["Source 수집", "품질 검증", "Obsidian Vault", "Hyperframe HTML", "Notion 업로드"],
            "content": architecture[:320],
            "theme": "parchment",
        },
        {
            "id": "references",
            "type": "table",
            "title": "참고 자료 판단 기준",
            "headers": ["구분", "판단 기준", "운영 의미"],
            "rows": [
                ["공식/1차", "제품/원문/공식 repo", "정의와 핵심 주장 우선 근거"],
                ["GitHub", "최근 push, archived 여부", "실습 예제 도입 가능성 판단"],
                ["YouTube", "실링크, 업로드 날짜", "학습 보조 자료로 분리"],
            ],
            "content": references[:260],
            "theme": "light",
        },
        {
            "id": "priorities",
            "type": "insights",
            "title": "실행 우선순위",
            "insights": bullets or [priorities[:160], "작은 PoC 후 lint와 품질 검증을 운영 루프로 고정합니다."],
            "reportPath": str(html_path) if html_path else "",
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
