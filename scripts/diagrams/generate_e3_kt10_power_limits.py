#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 10 (Ohm's Law-2)."""

from __future__ import annotations

import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt10"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def power_wheel_limits() -> str:
    body = []
    body.append(s.text(440, 32, "Power-Resistance Limits & RF Peak-to-Peak Conversion", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Converting transmitter power into oscilloscope Vpp and finding the weakest-link parallel resistor ceiling", size=12, fill=s.MUTED, anchor="middle"))

    # Left panel: 100 W into 50 ohm chain
    body.append(s.panel(24, 70, 404, 376, "100 W into 50 Ω Scope Chain (3-10B1)", "Step-by-step RMS → Peak → Peak-to-Peak"))
    steps = [
        ("Step 1 · RMS Voltage", "V_RMS = √(P × R) = √(100 × 50) = 70.7 V", s.ACCENT, 130),
        ("Step 2 · Peak Voltage", "V_pk = 70.7 × 1.414 = 100 V", s.TEAL, 200),
        ("Step 3 · Peak-to-Peak", "V_pp = 2 × 100 = 200 V_pp", s.AMBER, 270),
    ]
    for idx, (label, eq, color, y) in enumerate(steps):
        body.append(f'  <rect x="44" y="{y}" width="364" height="50" rx="7" fill="{s.BG}" stroke="{color}" stroke-width="1.6"/>')
        body.append(s.text(58, y + 19, label, size=11.5, weight="700", fill=color))
        body.append(s.text(58, y + 39, eq, size=12.5, weight="700", fill=s.INK, mono=True))
        if idx < 2:
            body.append(f'  <line x1="226" y1="{y + 50}" x2="226" y2="{y + 68}" stroke="{color}" stroke-width="2" marker-end="url(#e3kt10-arr-accent)"/>')

    # Mini sine wave showing Vpp = 200 V
    gx0, gy_mid, gw, amp = 78, 384, 240, 38
    body.append(f'  <line x1="{gx0}" y1="{gy_mid}" x2="{gx0 + gw}" y2="{gy_mid}" stroke="{s.GRID}" stroke-width="1.4"/>')
    pts = []
    for i in range(61):
        t = i / 60.0
        x = gx0 + t * gw
        y = gy_mid - amp * math.sin(2 * math.pi * t)
        pts.append(f"{x:.1f},{y:.1f}")
    body.append(f'  <polyline points="{" ".join(pts)}" fill="none" stroke="{s.ACCENT}" stroke-width="2.4"/>')
    # Dashed bounds
    body.append(f'  <line x1="{gx0}" y1="{gy_mid - amp}" x2="{gx0 + gw + 10}" y2="{gy_mid - amp}" stroke="{s.AMBER}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    body.append(f'  <line x1="{gx0}" y1="{gy_mid + amp}" x2="{gx0 + gw + 10}" y2="{gy_mid + amp}" stroke="{s.AMBER}" stroke-width="1.2" stroke-dasharray="4,3"/>')
    # Vpp vertical arrow
    ax = gx0 + gw + 6
    body.append(f'  <line x1="{ax}" y1="{gy_mid - amp + 2}" x2="{ax}" y2="{gy_mid + amp - 2}" stroke="{s.AMBER}" stroke-width="2" marker-start="url(#e3kt10-arr-amber)" marker-end="url(#e3kt10-arr-amber)"/>')
    body.append(s.text(ax + 10, gy_mid - 14, "+100 V", size=10.5, fill=s.TEAL, mono=True))
    body.append(s.text(ax + 10, gy_mid + 4, "200 V_pp", size=11.5, weight="700", fill=s.AMBER, mono=True))
    body.append(s.text(ax + 10, gy_mid + 22, "−100 V", size=10.5, fill=s.TEAL, mono=True))
    body.append(s.text(226, 434, "Shortcut:  V_pp = √(8 × P × R) = √40,000 = 200 V", size=11, weight="600", fill=s.MUTED, anchor="middle", mono=True))

    # Right panel: Parallel Resistor Weakest Link
    body.append(s.panel(448, 70, 408, 376, "Parallel Resistor Weakest Link (3-10B3)", "Parallel components share full supply voltage — lowest E_max governs"))

    # Schematic rails
    body.append(f'  <line x1="504" y1="166" x2="774" y2="166" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <line x1="504" y1="278" x2="774" y2="278" stroke="{s.INK}" stroke-width="2.2"/>')
    body.append(f'  <circle cx="504" cy="166" r="4.5" fill="{s.SURFACE}" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <circle cx="504" cy="278" r="4.5" fill="{s.SURFACE}" stroke="{s.INK}" stroke-width="2"/>')
    body.append(s.text(494, 218, "E = ?", size=13, weight="700", fill=s.INK, anchor="end", mono=True))
    body.append(s.text(494, 234, "Shared", size=10.5, fill=s.MUTED, anchor="end"))

    # R1 branch (500 ohm, 2 W)
    x1 = 588
    body.append(f'  <line x1="{x1}" y1="166" x2="{x1}" y2="188" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="{x1}" y1="256" x2="{x1}" y2="278" stroke="{s.INK}" stroke-width="2"/>')
    pts1 = f"{x1},188 {x1-11},196 {x1+11},208 {x1-11},220 {x1+11},232 {x1-11},244 {x1+11},250 {x1},256"
    body.append(f'  <polyline points="{pts1}" fill="none" stroke="{s.TEAL}" stroke-width="2.6" stroke-linejoin="round"/>')
    body.append(s.text(x1, 152, "R1 = 500 Ω, 2 W", size=11.5, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(f'  <rect x="524" y="294" width="128" height="48" rx="6" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="2"/>')
    body.append(s.text(588, 314, "√(2 × 500) = 31.6 V", size=11, weight="700", fill=s.TEAL, anchor="middle", mono=True))
    body.append(s.text(588, 331, "GOVERNS LIMIT ✓", size=10.5, weight="700", fill=s.TEAL, anchor="middle"))

    # R2 branch (1500 ohm, 1 W)
    x2 = 740
    body.append(f'  <line x1="{x2}" y1="166" x2="{x2}" y2="188" stroke="{s.INK}" stroke-width="2"/>')
    body.append(f'  <line x1="{x2}" y1="256" x2="{x2}" y2="278" stroke="{s.INK}" stroke-width="2"/>')
    pts2 = f"{x2},188 {x2-11},196 {x2+11},208 {x2-11},220 {x2+11},232 {x2-11},244 {x2+11},250 {x2},256"
    body.append(f'  <polyline points="{pts2}" fill="none" stroke="{s.AMBER}" stroke-width="2.4" stroke-linejoin="round"/>')
    body.append(s.text(x2, 152, "R2 = 1500 Ω, 1 W", size=11.5, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(f'  <rect x="676" y="294" width="128" height="48" rx="6" fill="{s.BG}" stroke="{s.AMBER}" stroke-width="1.5" stroke-dasharray="4,3"/>')
    body.append(s.text(740, 314, "√(1 × 1500) = 38.7 V", size=11, weight="700", fill=s.AMBER, anchor="middle", mono=True))
    body.append(s.text(740, 331, "Overloads R1!", size=10.5, weight="600", fill=s.RED, anchor="middle"))

    # Bottom formula box
    body.append(f'  <rect x="472" y="362" width="360" height="66" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.3"/>')
    body.append(s.text(652, 384, "E_max = √(P × R)      I_max = √(P / R)", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(652, 405, "At 38.7 V, R1 dissipates 38.7² / 500 = 3.0 W (> 2 W rating).", size=11, fill=s.MUTED, anchor="middle"))
    body.append(s.text(652, 420, "Safe parallel ceiling = lowest individual E_max (31.6 V).", size=11, weight="600", fill=s.TEAL, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Power-Resistance Limits and RF Peak-to-Peak Conversion",
        "Left panel shows the 3-step conversion from 100 W into 50 ohms to 200 Vpp on an oscilloscope. Right panel shows why the lowest voltage rating governs parallel resistors.",
        "\n".join(body),
        marker_prefix="e3kt10",
    )


if __name__ == "__main__":
    out = OUT_DIR / "power-wheel-limits.svg"
    out.write_text(power_wheel_limits(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
