#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 12 (Waveforms)."""

from __future__ import annotations

import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt12"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def instantaneous_sine_angles() -> str:
    body = []
    body.append(s.text(440, 32, "Instantaneous Sine Wave Amplitudes (5 V Peak)", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "e(θ) = E_peak × sin(θ) evaluated at 60° (π/3 rad), 150°, and 240°", size=12, fill=s.MUTED, anchor="middle"))

    body.append(s.panel(24, 70, 832, 376, "One Complete 360° (2π rad) Cycle", "Positive half-cycle (0°–180°) and negative half-cycle (180°–360°)"))

    x0, y_mid, w, amp = 96, 266, 700, 125

    def px(deg: float) -> float:
        return x0 + (deg / 360.0) * w

    def py(volts: float) -> float:
        return y_mid - (volts / 5.0) * amp

    # Half-cycle shading
    body.append(f'  <rect x="{x0}" y="{py(5)}" width="{w/2}" height="{amp}" fill="{s.TEAL}" fill-opacity="0.06"/>')
    body.append(f'  <rect x="{x0 + w/2}" y="{y_mid}" width="{w/2}" height="{amp}" fill="{s.RED}" fill-opacity="0.06"/>')
    body.append(s.text(px(90), py(5) - 8, "Positive Half-Cycle (+)", size=11, weight="600", fill=s.TEAL, anchor="middle"))
    body.append(s.text(px(270), py(-5) + 18, "Negative Half-Cycle (−)", size=11, weight="600", fill=s.RED, anchor="middle"))

    # Horizontal grid lines
    for v in [5.0, 4.3, 2.5, 0.0, -2.5, -4.3, -5.0]:
        yy = py(v)
        stroke = s.INK if v == 0 else s.GRID
        sw = 1.6 if v == 0 else 1.0
        dash = "" if v == 0 else ' stroke-dasharray="4,3"'
        body.append(f'  <line x1="{x0}" y1="{yy:.1f}" x2="{x0 + w}" y2="{yy:.1f}" stroke="{stroke}" stroke-width="{sw}"{dash}/>')
        sign = "+" if v > 0 else ""
        lbl = f"{sign}{v:.1f} V" if v not in (5.0, -5.0, 0.0) else (f"{sign}{int(v)} V")
        body.append(s.text(x0 - 10, yy + 4, lbl, size=11, weight="700" if v in (5, -5, 0) else "600", fill=s.INK if v in (5, -5, 0) else s.MUTED, anchor="end", mono=True))

    # Vertical ticks every 90 deg
    for deg, lbl in [(0, "0°"), (90, "90° (π/2)"), (180, "180° (π)"), (270, "270° (3π/2)"), (360, "360° (2π)")]:
        xx = px(deg)
        body.append(f'  <line x1="{xx:.1f}" y1="{py(5):.1f}" x2="{xx:.1f}" y2="{py(-5):.1f}" stroke="{s.GRID}" stroke-width="1"/>')
        if deg != 270:
            body.append(s.text(xx, y_mid + 16 if deg in (0, 180, 360) else py(5) + 12, lbl, size=10.5, fill=s.MUTED, anchor="middle"))
    body.append(s.text(px(270), y_mid - 8, "270° (3π/2)", size=10.5, fill=s.MUTED, anchor="middle"))

    # Sine wave
    pts = []
    for i in range(181):
        deg = i * 2.0
        v = 5.0 * math.sin(math.radians(deg))
        pts.append(f"{px(deg):.1f},{py(v):.1f}")
    body.append(f'  <polyline points="{" ".join(pts)}" fill="none" stroke="{s.ACCENT}" stroke-width="3"/>')

    # Key exam dots
    markers = [
        (60, 5.0 * math.sin(math.radians(60)), s.TEAL, "60° (π/3 rad) → +4.3 V", "5 × sin 60° = +4.33 V", -18, -14, "end"),
        (150, 5.0 * math.sin(math.radians(150)), s.AMBER, "150° → +2.5 V", "5 × sin 150° = +2.50 V", 14, -12, "start"),
        (240, 5.0 * math.sin(math.radians(240)), s.RED, "240° → −4.3 V", "5 × sin 240° = −4.33 V", -14, 16, "end"),
    ]
    for deg, v, color, title, sub, dx, dy, anchor in markers:
        xx, yy = px(deg), py(v)
        body.append(f'  <line x1="{xx:.1f}" y1="{y_mid:.1f}" x2="{xx:.1f}" y2="{yy:.1f}" stroke="{color}" stroke-width="1.6" stroke-dasharray="3,3"/>')
        body.append(f'  <circle cx="{xx:.1f}" cy="{yy:.1f}" r="6.5" fill="{color}" stroke="{s.SURFACE}" stroke-width="2"/>')
        tx = xx + dx
        ty = yy + dy
        body.append(s.text(tx, ty, title, size=11.5, weight="700", fill=color, anchor=anchor))
        body.append(s.text(tx, ty + 14, sub, size=10.5, fill=s.MUTED, anchor=anchor, mono=True))

    body.append(s.text(440, 434, "Convert radians to degrees:  deg = rad × (180° / π)   →   π/3 rad = 60°", size=11.5, weight="600", fill=s.ACCENT, anchor="middle", mono=True))

    return s.svg_doc(
        880,
        466,
        "Instantaneous Sine Wave Amplitudes at 60, 150, and 240 Degrees",
        "One cycle of a 5 V peak sine wave marking +4.3 V at 60 degrees (pi/3 rad), +2.5 V at 150 degrees, and -4.3 V at 240 degrees.",
        "\n".join(body),
        marker_prefix="e3kt12",
    )


if __name__ == "__main__":
    out = OUT_DIR / "instantaneous-sine-angles.svg"
    out.write_text(instantaneous_sine_angles(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
