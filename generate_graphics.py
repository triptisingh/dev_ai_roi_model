from __future__ import annotations

import json
from dev_ai_roi_model import calculate_roi, SCENARIOS

W, H = 1200, 628
BG = "#0f172a"
CARD_BG = "#1e293b"
WHITE = "#f8fafc"
MUTED = "#94a3b8"
SCENARIO_COLOURS = ["#ef4444", "#f59e0b", "#22c55e"]

CHART_LEFT = 300
CHART_RIGHT = 960
CHART_TOP = 190
BAR_HEIGHT = 64
BAR_GAP = 28


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build_svg(results: list[dict]) -> str:
    scenarios = [
        {
            "label": r["scenario"],
            "adoption": r["assumptions"]["adoption_pct"],
            "value_m": r["metrics"]["capacity_value_pa_gbp"] / 1_000_000,
            "roi": r["metrics"]["roi_multiple"],
            "colour": SCENARIO_COLOURS[i],
        }
        for i, r in enumerate(results)
    ]

    tool_cost_m = results[0]["assumptions"]["tool_cost_pa_gbp"] / 1_000_000
    max_value_m = max(s["value_m"] for s in scenarios)
    chart_width = CHART_RIGHT - CHART_LEFT

    def x_for(value_m: float) -> float:
        return CHART_LEFT + (value_m / max_value_m) * chart_width

    tool_cost_x = x_for(tool_cost_m)

    lines: list[str] = []

    lines.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">'
    )
    lines.append(f'  <title id="title">Developer AI ROI: Why Adoption Is Everything</title>')
    lines.append(
        f'  <desc id="desc">Horizontal bar chart comparing capacity value and ROI multiple '
        f'across three adoption scenarios for a developer AI programme.</desc>'
    )

    lines.append(f'  <rect width="{W}" height="{H}" fill="{BG}"/>')

    lines.append(
        f'  <text x="60" y="70" font-family="Helvetica,Arial,sans-serif" '
        f'font-size="38" font-weight="700" fill="{WHITE}">'
        f'Buying licences &#x2260; ROI. Adoption is.</text>'
    )
    lines.append(
        f'  <text x="60" y="106" font-family="Helvetica,Arial,sans-serif" '
        f'font-size="17" fill="{MUTED}">'
        f'30,000 developers &#xB7; GBP 15m annual programme cost &#xB7; same tool &#xB7; three adoption outcomes</text>'
    )

    lines.append(
        f'  <line x1="{CHART_LEFT}" y1="130" x2="{CHART_RIGHT}" y2="130" '
        f'stroke="#334155" stroke-width="1"/>'
    )

    for col_label, col_x in [("GBP 0", CHART_LEFT), ("GBP 200m", x_for(200)), ("GBP 396m", CHART_RIGHT)]:
        lines.append(
            f'  <text x="{col_x:.1f}" y="148" text-anchor="middle" '
            f'font-family="Helvetica,Arial,sans-serif" font-size="12" fill="{MUTED}">{_esc(col_label)}</text>'
        )

    for i, s in enumerate(scenarios):
        bar_y = CHART_TOP + i * (BAR_HEIGHT + BAR_GAP)
        bar_w = (s["value_m"] / max_value_m) * chart_width
        bar_x2 = CHART_LEFT + bar_w
        label_y = bar_y + BAR_HEIGHT / 2 + 6

        lines.append(
            f'  <rect x="{CHART_LEFT}" y="{bar_y}" width="{bar_w:.1f}" height="{BAR_HEIGHT}" '
            f'rx="6" fill="{s["colour"]}" opacity="0.85"/>'
        )

        adopt_label = f"{s['adoption']:.0%} adoption"
        lines.append(
            f'  <text x="{CHART_LEFT - 12}" y="{label_y:.1f}" text-anchor="end" '
            f'font-family="Helvetica,Arial,sans-serif" font-size="16" font-weight="600" fill="{WHITE}">'
            f'{_esc(adopt_label)}</text>'
        )

        value_label = f"GBP {s['value_m']:.0f}m"
        roi_label = f"{s['roi']}x ROI"
        lines.append(
            f'  <text x="{bar_x2 + 14:.1f}" y="{bar_y + 26:.1f}" '
            f'font-family="Helvetica,Arial,sans-serif" font-size="17" font-weight="700" fill="{s["colour"]}">'
            f'{_esc(value_label)}</text>'
        )
        lines.append(
            f'  <text x="{bar_x2 + 14:.1f}" y="{bar_y + 48:.1f}" '
            f'font-family="Helvetica,Arial,sans-serif" font-size="14" fill="{MUTED}">'
            f'{_esc(roi_label)}</text>'
        )

    lines.append(
        f'  <line x1="{tool_cost_x:.1f}" y1="168" x2="{tool_cost_x:.1f}" y2="{CHART_TOP + 3 * BAR_HEIGHT + 2 * BAR_GAP}" '
        f'stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/>'
    )
    lines.append(
        f'  <text x="{tool_cost_x:.1f}" y="163" text-anchor="middle" '
        f'font-family="Helvetica,Arial,sans-serif" font-size="12" fill="#64748b">'
        f'&#x2014; tool cost GBP 15m &#x2014;</text>'
    )

    callout_y = CHART_TOP + 3 * (BAR_HEIGHT + BAR_GAP) + 22
    callout_h = 84
    lines.append(
        f'  <rect x="60" y="{callout_y}" width="{W - 120}" height="{callout_h}" '
        f'rx="10" fill="{CARD_BG}"/>'
    )
    lines.append(
        f'  <text x="80" y="{callout_y + 30}" '
        f'font-family="Helvetica,Arial,sans-serif" font-size="16" font-weight="700" fill="{WHITE}">'
        f'Same investment. 5&#xD7; the outcome.</text>'
    )
    lines.append(
        f'  <text x="80" y="{callout_y + 56}" '
        f'font-family="Helvetica,Arial,sans-serif" font-size="14" fill="{MUTED}">'
        f'The difference is not the tool &#x2014; it&#x2019;s whether your developers actually use it.</text>'
    )
    lines.append(
        f'  <text x="80" y="{callout_y + 74}" '
        f'font-family="Helvetica,Arial,sans-serif" font-size="13" fill="#475569">'
        f'Assumptions: 30,000 developers &#xB7; GBP 80 fully-loaded hourly cost &#xB7; 50 working weeks &#xB7; GBP 15m annual programme</text>'
    )

    lines.append("</svg>")
    return "\n".join(lines)


def main() -> None:
    with open("roi_scenarios.json", encoding="utf-8") as f:
        data = json.load(f)

    svg = build_svg(data["scenarios"])

    out = "linkedin_graphic.svg"
    with open(out, "w", encoding="utf-8") as f:
        f.write(svg)

    print(f"Written {out}  ({W}x{H}px)")


if __name__ == "__main__":
    main()
