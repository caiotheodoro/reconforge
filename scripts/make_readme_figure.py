#!/usr/bin/env python3
"""Draw the README figure from the paper's generated tables. Standard library only.

    python3 scripts/make_readme_figure.py           write both SVGs
    python3 scripts/make_readme_figure.py --check   exit 1 if the committed SVGs are stale

The figure is R_w for each training seed of one recipe, with the two standard
deviations and the claimed margin drawn as bars on the same scale. Every number
shown is a string read from paper/generated/tab_seeds.tex or
paper/generated/numbers.tex. Nothing is typed by hand and nothing is rounded.

Tones follow docs/brand.md: marks, labels and numbers in ink, tracks in the
second mass step, the note in muted. Light marks look heavier on a dark page,
so the dark file draws its dots and bars a step thinner. The figure carries no
title; the README caption under it says what it is.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATED = ROOT / "paper" / "generated"
OUT = ROOT / "docs" / "assets"
THEMES = {
    "light": {"ink": "#111111", "rule": "#d9d8cb", "muted": "#666660", "dot": 8, "bar": 12},
    "dark": {"ink": "#fffff5", "rule": "#2f3742", "muted": "#9a9a90", "dot": 7, "bar": 10},
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
W = 880
SIZE = 23  # labels, numbers and the note; 10 px when the figure is 390 px wide
PLOT_L, PLOT_R = 320, 770
ROW = 44
GROUP_GAP = 14  # extra space between the dots, the bars and the note
SPREAD_ROWS = ("SD of four", "SD of the three fresh runs")


def macros() -> dict[str, str]:
    text = (GENERATED / "numbers.tex").read_text()
    return dict(re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}", text))


def seed_table() -> tuple[list[tuple[str, str]], dict[str, str]]:
    """Rows of tab_seeds.tex: (seed label, R_w) per run, then the summary rows by label."""
    body = (GENERATED / "tab_seeds.tex").read_text().split("\\midrule")
    runs, summary = [], {}
    for line in body[1].strip().splitlines():
        cells = [c.strip() for c in line.replace("\\\\", "").split("&")]
        runs.append((cells[0], cells[1]))
    for line in body[2].split("\\bottomrule")[0].strip().splitlines():
        cells = [c.strip() for c in line.replace("\\\\", "").split("&")]
        summary[cells[0]] = cells[1]
    return runs, summary


def render(theme: str) -> str:
    c = THEMES[theme]
    mac = macros()
    runs, summary = seed_table()
    bars = [(label, summary[label]) for label in SPREAD_ROWS]
    bars.append(("claimed margin", mac["margin"]))

    values = [float(v) for _, v in runs]
    pad = (max(values) - min(values)) * 0.12
    lo, hi = min(values) - pad, max(values) + pad
    unit = (PLOT_R - PLOT_L) / (hi - lo)

    def text(px: float, py: float, s: str, fill: str, anchor: str = "start") -> str:
        return (
            f'<text x="{px:g}" y="{py:g}" fill="{fill}" font-size="{SIZE}" '
            f'text-anchor="{anchor}">{s}</text>'
        )

    title = "R_w by training seed, one recipe"
    note = (
        f"{mac['nPoolTasks']}-task development pool, seed {mac['devPoolSeed']}; "
        "bars use the scale of the dots"
    )
    seeds = [(f"seed {label}", value) for label, value in runs]
    described = "; ".join(f"{label} {value}" for label, value in [*seeds, *bars])
    y = 24
    height = y + ROW * (len(runs) + len(bars)) + 2 * GROUP_GAP + 18
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" role="img" '
        f'font-family="{FONT}">',
        f"<title>{title}. {note}. {described}</title>",
    ]
    for label, value in seeds:
        cx = PLOT_L + (float(value) - lo) * unit
        out += [
            text(8, y + 8, label, c["ink"]),
            f'<path fill="{c["rule"]}" d="M{PLOT_L} {y - 1}h{PLOT_R - PLOT_L}v2h-{PLOT_R - PLOT_L}z"/>',
            f'<circle cx="{cx:.1f}" cy="{y}" r="{c["dot"]}" fill="{c["ink"]}"/>',
            text(W - 8, y + 8, value, c["ink"], "end"),
        ]
        y += ROW
    y += GROUP_GAP
    for label, value in bars:
        length, thick = float(value) * unit, c["bar"]
        out += [
            text(8, y + 8, label, c["ink"]),
            f'<path fill="{c["ink"]}" d="M{PLOT_L} {y - thick / 2:g}h{length:.1f}v{thick}h-{length:.1f}z"/>',
            text(W - 8, y + 8, value, c["ink"], "end"),
        ]
        y += ROW
    out.append(text(8, y + GROUP_GAP + 8, note, c["muted"]))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main() -> int:
    stale = []
    for theme in THEMES:
        path = OUT / f"fig-seed-spread-{theme}.svg"
        svg = render(theme)
        if "--check" in sys.argv[1:]:
            if not path.exists() or path.read_text() != svg:
                stale.append(path.name)
        else:
            OUT.mkdir(parents=True, exist_ok=True)
            path.write_text(svg)
            print(f"wrote {path.relative_to(ROOT)}")
    if stale:
        print("stale: " + ", ".join(stale) + "; run python3 scripts/make_readme_figure.py")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
