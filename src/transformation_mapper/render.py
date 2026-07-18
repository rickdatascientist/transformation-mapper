from __future__ import annotations

import html
from pathlib import Path


def render_html(portfolio: dict, output: Path) -> None:
    cards = "".join(
        f'<article><span>{html.escape(item["recommendation"])}</span><h2>{html.escape(item["title"])}</h2>'
        f'<p class="score">{DecimalText(item["score"])} / 100</p><p><b>Owner:</b> {html.escape(item["owner"])}</p>'
        f'<p><b>KPI:</b> {html.escape(item["kpi"])}</p><p><b>Baseline:</b> {html.escape(item["baseline"])}</p>'
        f'<p>Evidence coverage {DecimalText(item["evidence_coverage"])} · unsupported claims {DecimalText(item["unsupported_claim_rate"])}</p></article>'
        for item in portfolio["opportunities"]
    )
    document = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Transformation Mapper</title><style>
body{{font-family:system-ui;background:#f4f2ed;color:#18312b;margin:0}}header,main{{max-width:1100px;margin:auto;padding:2rem}}header{{background:#18312b;color:white;max-width:none}}header div{{max-width:1100px;margin:auto}}.notice{{background:#f2c14e;color:#332600;padding:.75rem}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1rem}}article{{background:white;border:1px solid #ccd5d1;border-radius:12px;padding:1.2rem}}span{{font-size:.75rem;font-weight:700;letter-spacing:.08em}}.score{{font-size:1.7rem;font-weight:700}}a{{color:inherit}}@media(max-width:600px){{header,main{{padding:1rem}}}}
</style></head><body><header><div><p>PUBLIC ALPHA · SYNTHETIC</p><h1>Transformation Mapper</h1><p>Evidence → opportunity → transparent score → build, partner, pilot, or no-build.</p></div></header><div class="notice">Conformance demonstration only. Scores are not investment advice or proof of business value.</div><main><div class="grid">{cards}</div></main></body></html>'''
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(document, encoding="utf-8")


def DecimalText(value: str) -> str:
    return f"{float(value):.1f}"
