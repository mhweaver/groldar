#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 14 (RC Time Constants-1)."""

from __future__ import annotations

import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt14"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def universal_time_constant_curves() -> str:
    body = []
    body.append(s.text(440, 32, "Universal RC & RL Time Constant Curves (1τ to 5τ)", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Exponential charging / build-up (1 − e⁻ⁿ) and discharging / decay (e⁻ⁿ) across 5 time constants", size=12, fill=s.MUTED, anchor="middle"))

    body.append(s.panel(24, 70, 832, 376, "Percentage of Supply / Maximum Value vs. Elapsed Time Constants", "RC: τ = R × C (voltage)   |   RL: τ = L / R (current)"))

    x0, y_bot, w, h = 92, 388, 690, 240

    def px(n: float) -> float:
        return x0 + (n / 5.0) * w

    def py(pct: float) -> float:
        return y_bot - (pct / 100.0) * h

    # Grid lines
    for pct in [0, 20, 40, 60, 80, 100]:
        yy = py(pct)
        body.append(f'  <line x1="{x0}" y1="{yy:.1f}" x2="{x0 + w}" y2="{yy:.1f}" stroke="{s.INK if pct == 0 else s.GRID}" stroke-width="{1.6 if pct == 0 else 1.0}"/>')
        body.append(s.text(x0 - 10, yy + 4, f"{pct}%", size=11, weight="600", fill=s.MUTED, anchor="end", mono=True))

    for n in range(6):
        xx = px(n)
        body.append(f'  <line x1="{xx:.1f}" y1="{py(100):.1f}" x2="{xx:.1f}" y2="{y_bot:.1f}" stroke="{s.INK if n == 0 else s.GRID}" stroke-width="{1.6 if n == 0 else 1.0}"{"" if n == 0 else " stroke-dasharray=\"4,3\""}/>')
        body.append(s.text(xx, y_bot + 18, f"{n}τ", size=11.5, weight="700", fill=s.INK, anchor="middle", mono=True))

    # Charging curve (1 - e^-n)
    c_pts = []
    d_pts = []
    for i in range(101):
        n = (i / 100.0) * 5.0
        c_pts.append(f"{px(n):.1f},{py(100.0 * (1.0 - math.exp(-n))):.1f}")
        d_pts.append(f"{px(n):.1f},{py(100.0 * math.exp(-n)):.1f}")
    body.append(f'  <polyline points="{" ".join(c_pts)}" fill="none" stroke="{s.ACCENT}" stroke-width="3"/>')
    body.append(f'  <polyline points="{" ".join(d_pts)}" fill="none" stroke="{s.AMBER}" stroke-width="2.6" stroke-dasharray="7,4"/>')

    # Landmark dots
    landmarks = [
        (1, 63.2, 36.8, "63.2%", "36.8%"),
        (2, 86.5, 13.5, "86.5%", "13.5%"),
        (3, 95.0, 5.0, "95.0%", "5.0%"),
        (4, 98.2, 1.8, "98.2%", "1.8%"),
        (5, 99.3, 0.7, "99.3%", "0.7%"),
    ]
    for n, cp, dp, cl, dl in landmarks:
        xx = px(n)
        cy, dy = py(cp), py(dp)
        body.append(f'  <circle cx="{xx:.1f}" cy="{cy:.1f}" r="5" fill="{s.ACCENT}" stroke="{s.SURFACE}" stroke-width="1.6"/>')
        body.append(f'  <circle cx="{xx:.1f}" cy="{dy:.1f}" r="5" fill="{s.AMBER}" stroke="{s.SURFACE}" stroke-width="1.6"/>')
        body.append(s.text(xx + (6 if n < 5 else -6), cy - 10, cl, size=10.5, weight="700", fill=s.ACCENT, anchor="start" if n < 5 else "end", mono=True))
        if n in (1, 2, 3, 5):
            body.append(s.text(xx + (6 if n < 5 else -6), dy - 9 if n >= 3 else dy + 16, dl, size=10.5, weight="700", fill=s.AMBER, anchor="start" if n < 5 else "end", mono=True))

    # Formula badge top right
    body.append(f'  <rect x="502" y="84" width="332" height="32" rx="6" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(668, 105, "RC: τ = R × C   |   RL: τ = L / R", size=11.5, weight="700", fill=s.INK, anchor="middle", mono=True))

    # Legend
    body.append(f'  <line x1="278" y1="262" x2="314" y2="262" stroke="{s.ACCENT}" stroke-width="3"/>')
    body.append(s.text(322, 266, "Charging / Build-up:  1 − e⁻ⁿ", size=11.5, weight="700", fill=s.ACCENT))
    body.append(f'  <line x1="278" y1="284" x2="314" y2="284" stroke="{s.AMBER}" stroke-width="2.6" stroke-dasharray="7,4"/>')
    body.append(s.text(322, 288, "Discharging / Decay:  e⁻ⁿ", size=11.5, weight="700", fill=s.AMBER))

    body.append(s.text(440, 434, "Key Exam Landmarks:  1τ = 63.2% charged / 36.8% left   •   2τ = 86.5% / 13.5%   •   5τ ≈ 99.3% complete", size=11.2, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Universal RC and RL Time Constant Curves",
        "Plot of exponential charging (1 - e^-n) and discharging (e^-n) curves from 0 to 5 time constants with callouts at 1t (63.2%/36.8%), 2t (86.5%/13.5%), 3t (95%/5%), and 5t (99.3%/0.7%).",
        "\n".join(body),
        marker_prefix="e3kt14",
    )


if __name__ == "__main__":
    out = OUT_DIR / "universal-time-constant-curves.svg"
    out.write_text(universal_time_constant_curves(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
