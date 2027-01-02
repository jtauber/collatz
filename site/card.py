# /// script
# requires-python = ">=3.12"
# ///
"""Draw the site's social card, pantry/card.png, at 1200 × 630.

Link previews (Mastodon, Bluesky, Slack, iMessage and so on) show this image; every page
points to it with og:image. The card is HTML drawn by headless Chrome, so it uses the
site's own fonts and Euleri's dark palette. Rerun this script when the headline numbers
in STATS change:

    uv run site/card.py
"""

import subprocess
import tempfile
from html import escape
from math import log2
from pathlib import Path

SITE_DIR = Path(__file__).parent
OUT = SITE_DIR / "pantry" / "card.png"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 1200, 630

# The headline bounds, as on the overview's tiles: (number, colour, what it counts).
STATS = [
    ("106", "rose", "climbs in any nontrivial cycle, proved in Lean with no hypothesis"),
    ("144", "amber", "climbs, proved in Lean, if every <i>n</i> below 2<sup>71</sup> reaches 1"),
    ("15", "teal", "papers accepted on rStation, on cycles, stopping times and survivor histories"),
]

START = 27  # the trajectory drawn behind the text


def trajectory(n: int) -> list[int]:
    values = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        values.append(n)
    return values


def path_svg() -> str:
    """The trajectory of START on a log scale, filling the right of the card."""
    values = trajectory(START)
    left, right, bottom, top = 860, 1150, 380, 70
    peak = log2(max(values))
    points = [(left + (right - left) * i / (len(values) - 1), bottom - (bottom - top) * log2(v) / peak)
              for i, v in enumerate(values)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6"/>'
                   for (x, y), v in zip(points, values) if v % 2)
    px, py = max(zip(points, values), key=lambda p: p[1])[0]
    # the stopping time: the first step at which the orbit is below its start
    drop = next(i for i, v in enumerate(values) if i and v < START)
    (sx, sy), (dx, dy) = points[0], points[drop]
    return (f'<svg class="path" viewBox="0 0 {W} {H}" aria-hidden="true">'
            f'<line class="level" x1="{sx:.1f}" y1="{sy:.1f}" x2="{dx:.1f}" y2="{sy:.1f}"/>'
            f'<polyline points="{line}"/><g>{dots}</g>'
            f'<circle class="drop" cx="{dx:.1f}" cy="{dy:.1f}" r="5.5"/>'
            f'<text class="drop" x="{dx - 14:.1f}" y="{dy + 32:.1f}" text-anchor="end">first below {START}: step {drop}</text>'
            f'<text x="{px + 14:.1f}" y="{py + 6:.1f}">{max(values):,}</text>'
            f'<text class="start" x="{points[0][0] - 12:.1f}" y="{points[0][1] + 6:.1f}" text-anchor="end">{START}</text>'
            f'</svg>')


def card_html() -> str:
    stats = "".join(f'<div class="stat"><span class="v {colour}">{escape(number)}</span>'
                    f'<span class="l">{label}</span></div>' for number, colour, label in STATS)
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=STIX+Two+Text:ital,wght@0,400;1,400&display=block">
<style>
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#1a0f1f}}
.card{{position:relative;width:{W}px;height:{H}px;padding:64px 72px;box-sizing:border-box;color:#f6eef8;font-family:Inter,sans-serif;
  background:radial-gradient(900px 520px at 88% 30%,rgb(143 122 168 / .16),transparent 70%),#1a0f1f}}
.path{{position:absolute;inset:0;width:{W}px;height:{H}px}}
.path polyline{{fill:none;stroke:#ff8fa3;stroke-opacity:.42;stroke-width:2;stroke-linejoin:round}}
.path circle{{fill:#ff8fa3;fill-opacity:.55}}
.path text{{fill:#a08bb9;font:500 20px Inter,sans-serif;font-variant-numeric:tabular-nums}}
.path line.level{{stroke:#5cbeba;stroke-opacity:.6;stroke-width:1.5;stroke-dasharray:5 6}}
.path circle.drop{{fill:#5cbeba;fill-opacity:1}}
.path text.drop{{fill:#5cbeba;font-size:17px}}
.text{{position:relative;display:flex;flex-direction:column;height:100%}}
.site{{margin:0;color:#f4be7a;font-size:20px;font-weight:600;letter-spacing:.09em;text-transform:uppercase}}
h1{{margin:26px 0 0;font-size:88px;font-weight:300;letter-spacing:-.025em;line-height:1}}
h1 i,.l i{{font-family:'STIX Two Text',serif;font-style:italic;color:#a9cbff}}
h1 i{{font-size:1.06em}}
.sub{{margin:22px 0 0;max-width:15em;color:#a08bb9;font-size:34px;font-weight:400;line-height:1.3}}
.stats{{display:flex;gap:44px;margin-top:auto}}
.stat{{display:flex;flex-direction:column;max-width:300px}}
.v{{font-size:84px;font-weight:300;letter-spacing:-.03em;line-height:1;font-variant-numeric:tabular-nums}}
.rose{{color:#ff8fa3}}.amber{{color:#f4be7a}}.teal{{color:#5cbeba}}
.l{{margin-top:10px;color:rgba(246,238,248,.8);font-size:21px;line-height:1.35}}
.l sup{{font-size:.68em;line-height:0}}
</style></head>
<body><div class="card">{path_svg()}
<div class="text">
<p class="site">collatz.jtauber.com</p>
<h1>The 3<i>n</i> + 1 problem</h1>
<p class="sub">Cycles, stopping times and machine-checked proofs</p>
<div class="stats">{stats}</div>
</div></div></body></html>
"""


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "card.html"
        page.write_text(card_html(), encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={W},{H}", "--virtual-time-budget=10000", f"--screenshot={OUT}", page.as_uri()],
                       check=True, capture_output=True)
    print(f"{OUT}: {OUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
