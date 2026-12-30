"""Build a run's report.html from a JSON outline of saved tables and charts.

Optional helper for the Data Investigation and Exploration Playbook. Standard library only.
It reuses the styles in ../assets/report.html, embeds SVG charts so the report is self-contained,
and escapes all text. Show aggregate results only.

Usage (from anywhere):
    python3 build_report.py <run_dir> [--outline report_outline.json] [--output report.html]

Keep one outline per run. Each build replaces report.html, so exploration adds its sections to the
same outline rather than starting a new one.

Paths inside the outline are relative to <run_dir>. Outline format:
{
  "title": "Short run title",
  "meta": "Plan and revision · stage · run folder · date · review point",
  "question": "Business question in one sentence.",
  "this_round": "How this round serves it, and its depth.",
  "summary": {
    "bottom_line": "One or two sentences.",
    "items": [{"flag": "blocks|caveat|open|fine", "check": "...", "result": "...", "section": "s1"}],
    "decisions": ["Decision. Options. Recommended: ..."],
    "defaults": ["Minor choice"],
    "next_step": "Optional recommended next step"
  },
  "sections": [{
    "id": "s1", "title": "1. Section name", "flag": "fine", "takeaway": "One line with the key number.",
    "blocks": [
      {"chart": "charts/name.svg", "alt": "What it shows", "png": "charts/name.png",
       "caption": "Population, period, and one caveat"},
      {"table": "evidence/name.csv", "formats": {"column": "count|pct|share|usd|dec|text"},
       "rename": {"column": "Label"}, "max_rows": 10},
      {"text": "Short paragraph"}
    ],
    "details": {"text": "Method, population, denominator", "blocks": [], "sources": ["queries/name.sql"]}
  }],
  "run_details": {"inputs": [["Plan", "path and revision"]], "text": "Harness, model, how to reproduce"}
}

Table formats: count (1,234), pct for values already on a 0-100 scale (12.3 -> 12.3%),
share for proportions on a 0-1 scale (0.123 -> 12.3%), usd (USD 1,234.56), dec (1,234.56), text.
Columns without a format are shown exactly as in the CSV, so IDs and codes such as 00123 keep their form.
"""
import argparse
import base64
import csv
import html
import json
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / 'assets' / 'report.html'
FLAGS = {'blocks': ('blocks', '🔴', 'Blocks'), 'caveat': ('caveat', '🟡', 'Caveat'),
         'open': ('caveat', '🟡', 'Open'), 'fine': ('fine', '✅', 'Fine')}
SIZE_WARNING_BYTES = 5 * 1024 * 1024


def esc(text):
    """Escape text for HTML."""
    return html.escape(str(text))


def fmt(raw, kind=None):
    """Format a CSV cell: count, pct (0-100), share (0-1), usd, dec, or text. Blank cells show N/A."""
    if raw is None or str(raw).strip() == '':
        return 'N/A'
    if kind == 'text':
        return esc(raw)
    try:
        number = float(raw)
    except ValueError:
        return esc(raw)
    if kind == 'pct':
        return f'{number:.1f}%'
    if kind == 'share':
        return f'{number * 100:.1f}%'
    if kind == 'usd':
        return f'USD {number:,.2f}'
    if kind == 'dec':
        return f'{number:,.2f}'
    return f'{number:,.0f}'


def flag_cell(flag):
    """Return (css class, label) for a flag name."""
    if flag not in FLAGS:
        sys.exit(f'Unknown flag {flag!r}; use one of {sorted(FLAGS)}')
    css, symbol, word = FLAGS[flag]
    return css, f'{symbol} {word}'


def render_table(run_dir, block):
    """Render a CSV as a table; rows beyond max_rows are left to the details view."""
    path = run_dir / block['table']
    if not path.exists():
        sys.exit(f'Missing table: {path}')
    with path.open(newline='', encoding='utf-8') as source:
        rows = list(csv.DictReader(source))
    columns = list(rows[0].keys()) if rows else []
    formats, rename = block.get('formats', {}), block.get('rename', {})
    limit = block.get('max_rows')
    shown = rows[:limit] if limit else rows
    head = ''.join(f'<th>{esc(rename.get(c, c))}</th>' for c in columns)
    body_rows = []
    for row in shown:
        cells = []
        for column in columns:
            kind = formats.get(column, 'text')
            css = ' class="num"' if kind != 'text' else ''
            cells.append(f'<td{css}>{fmt(row[column], kind)}</td>')
        body_rows.append('<tr>' + ''.join(cells) + '</tr>')
    body = ''.join(body_rows)
    note = f'<p class="note">Showing {len(shown)} of {len(rows)} rows.</p>' if limit and len(rows) > limit else ''
    return f'<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>{note}'


def render_chart(run_dir, block):
    """Embed an SVG chart as a data URI, with an optional caption and link to its PNG export."""
    path = run_dir / block['chart']
    if not path.exists() or path.suffix.lower() != '.svg':
        sys.exit(f'Chart must be an existing .svg file: {path}')
    encoded = base64.b64encode(path.read_bytes()).decode('ascii')
    parts = []
    if block.get('caption'):
        parts.append(esc(block['caption']))
    if block.get('png'):
        parts.append(f'<a href="{esc(block["png"])}">PNG (300 DPI)</a>')
    caption = f'<figcaption>{" ".join(parts)}</figcaption>' if parts else ''
    return f'<figure><img src="data:image/svg+xml;base64,{encoded}" alt="{esc(block.get("alt", ""))}">{caption}</figure>'


def render_blocks(run_dir, blocks):
    """Render a list of chart, table, and text blocks."""
    parts = []
    for block in blocks:
        if 'chart' in block:
            parts.append(render_chart(run_dir, block))
        elif 'table' in block:
            parts.append(render_table(run_dir, block))
        elif 'text' in block:
            parts.append(f'<p>{esc(block["text"])}</p>')
        else:
            sys.exit(f'Unknown block: {block}')
    return ''.join(parts)


def render_section(run_dir, section):
    """One section: flagged takeaway, main blocks, and expandable details."""
    css, label = flag_cell(section['flag'])
    parts = [f'<h2 id="{esc(section["id"])}">{esc(section["title"])}</h2>',
             f'<p class="takeaway"><span class="flag {css}">{label.split()[0]}</span> {esc(section["takeaway"])}</p>',
             render_blocks(run_dir, section.get('blocks', []))]
    details = section.get('details')
    if details:
        sources = ' · '.join(f'<a href="{esc(s)}">{esc(s)}</a>' for s in details.get('sources', []))
        parts.append('<details><summary>Details: full tables, method, and evidence</summary>'
                     + (f'<p>{esc(details["text"])}</p>' if details.get('text') else '')
                     + render_blocks(run_dir, details.get('blocks', []))
                     + (f'<p class="note">Sources: {sources}</p>' if sources else '') + '</details>')
    return ''.join(parts)


def render_summary(summary):
    """Question-led one-screen summary with flags, decisions, and defaults."""
    rows = ''.join(
        f'<tr><td class="flag {flag_cell(i["flag"])[0]}">{flag_cell(i["flag"])[1]}</td><td>{esc(i["check"])}</td>'
        f'<td>{esc(i["result"])}</td><td><a href="#{esc(i["section"])}">Section</a></td></tr>'
        for i in summary.get('items', []))
    decisions = ''.join(f'<li>{esc(d)}</li>' for d in summary.get('decisions', [])) or '<li>None block the next step.</li>'
    defaults = ''.join(f'<li>{esc(d)}</li>' for d in summary.get('defaults', []))
    next_step = f'<h3>Recommended next step</h3><p>{esc(summary["next_step"])}</p>' if summary.get('next_step') else ''
    return (f'<h2 id="summary">Summary</h2><p class="bottom-line">{esc(summary["bottom_line"])}</p>'
            f'<table><thead><tr><th>Flag</th><th>Check or finding</th><th>Result in one line</th><th></th></tr></thead>'
            f'<tbody>{rows}</tbody></table><h3>Decisions needed</h3><ol>{decisions}</ol>'
            + (f'<h3>Defaults I will use unless you object</h3><ul>{defaults}</ul>' if defaults else '') + next_step)


def build(run_dir, outline):
    """Return the full report HTML for an outline."""
    style = re.search(r'<style>.*?</style>', TEMPLATE.read_text(encoding='utf-8'), re.S).group(0)
    sections = outline.get('sections', [])
    run = outline.get('run_details', {})
    nav = ''.join(f'<a href="#{esc(s["id"])}">{esc(s["title"])}</a>' for s in sections)
    if run:
        nav += '<a href="#run-details">Run details</a>'
    inputs = ''.join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>' for a, b in run.get('inputs', []))
    run_html = ('<h2 id="run-details">Run details</h2><details><summary>Inputs, environment, and how to reproduce</summary>'
                + (f'<table><thead><tr><th>Input</th><th>Path or version</th></tr></thead><tbody>{inputs}</tbody></table>' if inputs else '')
                + (f'<p class="note">{esc(run["text"])}</p>' if run.get('text') else '') + '</details>') if run else ''
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(outline["title"])}</title>'
            f'{style}</head><body><main><h1>{esc(outline["title"])}</h1>'
            f'<p class="question"><strong>Question:</strong> {esc(outline["question"])} '
            f'<strong>This round:</strong> {esc(outline.get("this_round", ""))}</p>'
            f'<p class="meta">{esc(outline.get("meta", ""))}</p><nav class="meta"><a href="#summary">Summary</a>{nav}</nav>'
            + render_summary(outline['summary']) + ''.join(render_section(run_dir, s) for s in sections)
            + run_html + '</main></body></html>\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('run_dir', type=Path)
    parser.add_argument('--outline', default='report_outline.json', help='Path relative to run_dir')
    parser.add_argument('--output', type=Path, help='Defaults to <run_dir>/report.html')
    args = parser.parse_args()
    run_dir = args.run_dir.resolve()
    outline = json.loads((run_dir / args.outline).read_text(encoding='utf-8'))
    for key in ('title', 'question', 'summary'):
        if key not in outline:
            sys.exit(f'Outline needs "{key}".')
    page = build(run_dir, outline)
    output = args.output or run_dir / 'report.html'
    output.write_text(page, encoding='utf-8')
    size = len(page.encode('utf-8'))
    print(f'Wrote {output} ({size / 1024:,.0f} KB, {len(outline.get("sections", []))} sections)')
    if size > SIZE_WARNING_BYTES:
        print('Warning: report is over 5 MB; consider fewer or simpler charts.')


if __name__ == '__main__':
    main()
