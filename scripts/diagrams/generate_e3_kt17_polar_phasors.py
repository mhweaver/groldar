#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 17 (Impedance Networks-2)."""

from __future__ import annotations

import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt17"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def polar_coordinates_phasors() -> str:
    body = []
    body.append(s.text(440, 32, "Polar Coordinates: Magnitude ∠ Phase Angle", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Arrow length represents impedance magnitude |Z|; angle from 0° indicates phase angle θ", size=12, fill=s.MUTED, anchor="middle"))

    # Left panel: Polar grid
    body.append(s.panel(24, 70, 480, 376, "Polar Phasor Plot (3-17B6)", "Inductive = +θ (Quadrant I)   •   Capacitive = −θ (Quadrant IV)"))
    ox, oy, max_r = 148, 266, 224

    # Concentric arcs (semi-circles on right side)
    for frac, lbl in [(0.5, "250 Ω"), (1.0, "500 Ω")]:
        rr = max_r * frac
        body.append(f'  <path d="M {ox} {oy - rr:.1f} A {rr:.1f} {rr:.1f} 0 0 1 {ox} {oy + rr:.1f}" fill="none" stroke="{s.GRID}" stroke-width="1.4" stroke-dasharray="4,3"/>')
        body.append(s.text(ox + rr + 4, oy + 14, lbl, size=10, fill=s.MUTED, mono=True))

    # Radial angle lines
    for deg in (-90, -45, 0, 45, 90):
        rad = math.radians(deg)
        ex = ox + max_r * math.cos(rad)
        ey = oy - max_r * math.sin(rad)
        body.append(f'  <line x1="{ox}" y1="{oy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{s.INK if deg in (0, -90, 90) else s.GRID}" stroke-width="{1.6 if deg == 0 else 1.1}"/>')
        lx = ox + (max_r + 18) * math.cos(rad)
        ly = oy - (max_r + 18) * math.sin(rad) + 4
        sign = "+" if deg > 0 else ""
        body.append(s.text(lx, ly, f"{sign}{deg}°", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))

    # Three labeled phasors
    phasors = [
        (500, 37.0, s.TEAL, "500 Ω ∠ +37°", "Series RLC (3-17B4)"),
        (240, 36.9, s.ACCENT, "240 Ω ∠ +36.9°", "Parallel RL (3-17B5)"),
        (500, -53.1, s.AMBER, "500 Ω ∠ −53.1°", "Series RC (3-17B3)"),
    ]
    for idx, (mag, deg, color, lbl, sub) in enumerate(phasors):
        rr = max_r * (mag / 500.0)
        rad = math.radians(deg)
        ex = ox + rr * math.cos(rad)
        ey = oy - rr * math.sin(rad)
        arr = "e3kt17-arr-teal" if idx == 0 else ("e3kt17-arr-accent" if idx == 1 else "e3kt17-arr-amber")
        body.append(f'  <line x1="{ox}" y1="{oy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{color}" stroke-width="2.8" marker-end="url(#{arr})"/>')
        if idx == 0:
            body.append(s.text(ex + 6, ey - 10, lbl, size=11.5, weight="700", fill=color, mono=True))
            body.append(s.text(ex + 6, ey + 4, sub, size=10, fill=s.MUTED))
        elif idx == 1:
            body.append(s.text(ex - 2, ey + 18, lbl, size=11, weight="700", fill=color, mono=True))
            body.append(s.text(ex - 2, ey + 31, sub, size=10, fill=s.MUTED))
        else:
            body.append(s.text(ex + 8, ey - 6, lbl, size=11.5, weight="700", fill=color, mono=True))
            body.append(s.text(ex + 8, ey + 8, sub, size=10, fill=s.MUTED))

    # Right panel: Formulas
    body.append(s.panel(524, 70, 332, 376, "Series vs. Parallel Polar Formulas", "Watch the inverted tangent ratio!"))

    # Series card
    body.append(f'  <rect x="544" y="128" width="292" height="104" rx="7" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.6"/>')
    body.append(s.text(560, 152, "Series Circuits (R, X in series)", size=12.5, weight="700", fill=s.TEAL))
    body.append(s.text(560, 180, "|Z| = √(R² + X²)", size=12.5, weight="700", fill=s.INK, mono=True))
    body.append(s.text(560, 206, "θ = arctan(X / R)", size=12.5, weight="700", fill=s.TEAL, mono=True))

    # Parallel card
    body.append(f'  <rect x="544" y="246" width="292" height="104" rx="7" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="1.6"/>')
    body.append(s.text(560, 270, "Parallel Circuits (R, X in parallel)", size=12.5, weight="700", fill=s.ACCENT))
    body.append(s.text(560, 298, "|Z| = (R · X) / √(R² + X²)", size=12, weight="700", fill=s.INK, mono=True))
    body.append(s.text(560, 324, "θ = ±arctan(R / X)", size=12.5, weight="700", fill=s.ACCENT, mono=True))

    # Sign rule card
    body.append(f'  <rect x="544" y="366" width="292" height="58" rx="7" fill="{s.SURFACE}" stroke="{s.AMBER}" stroke-width="1.5"/>')
    body.append(s.text(690, 389, "Sign Rule (Always!)", size=12, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(s.text(690, 409, "Inductive (+X_L) = +θ   |   Capacitive (−X_C) = −θ", size=11, weight="700", fill=s.INK, anchor="middle", mono=True))

    return s.svg_doc(
        880,
        466,
        "Polar Coordinate Representation for Series and Parallel Impedance",
        "Polar plot of 500 ohms at +37 deg, 240 ohms at +36.9 deg, and 500 ohms at -53.1 deg, paired with series and parallel magnitude and angle formulas.",
        "\n".join(body),
        marker_prefix="e3kt17",
    )


if __name__ == "__main__":
    out = OUT_DIR / "polar-coordinates-phasors.svg"
    out.write_text(polar_coordinates_phasors(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
