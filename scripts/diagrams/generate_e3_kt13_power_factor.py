#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 13 (Power Relationships)."""

from __future__ import annotations

import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt13"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def power_factor_angles() -> str:
    body = []
    body.append(s.text(440, 32, "Power Factor (cos θ) at 30°, 45°, and 60° Phase Angles", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "For the same apparent power (radius = 1.0), a larger phase angle θ shrinks true power", size=12, fill=s.MUTED, anchor="middle"))

    body.append(s.panel(24, 70, 832, 376, "Unit Apparent-Power Quarter-Circle", "Horizontal projection = True Power / Apparent Power = cos θ"))

    ox, oy, r = 136, 386, 260
    # Axes
    body.append(f'  <line x1="{ox}" y1="{oy}" x2="{ox + r + 40}" y2="{oy}" stroke="{s.INK}" stroke-width="2" marker-end="url(#e3kt13-arr-accent)"/>')
    body.append(f'  <line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy - r - 24}" stroke="{s.INK}" stroke-width="2" marker-end="url(#e3kt13-arr-accent)"/>')
    body.append(s.text(ox + r + 46, oy + 4, "True Power (W)", size=12, weight="700", fill=s.INK))
    body.append(s.text(ox - 10, oy - r - 30, "Reactive Power (VAR)", size=12, weight="700", fill=s.INK))

    # Quarter circle arc
    body.append(f'  <path d="M {ox + r} {oy} A {r} {r} 0 0 0 {ox} {oy - r}" fill="none" stroke="{s.GRID}" stroke-width="2.2"/>')
    body.append(s.text(ox + r * 0.72, oy - r * 0.76, "Apparent Power = 1.0", size=11, weight="600", fill=s.MUTED))

    # Three phase angle rays
    rays = [
        (30, s.TEAL, "30° → PF = 0.866", 0.866),
        (45, s.ACCENT, "45° → PF = 0.707", 0.707),
        (60, s.AMBER, "60° → PF = 0.500", 0.500),
    ]
    for deg, color, lbl, pf in rays:
        rad = math.radians(deg)
        ex = ox + r * math.cos(rad)
        ey = oy - r * math.sin(rad)
        body.append(f'  <line x1="{ox}" y1="{oy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{color}" stroke-width="2.6"/>')
        body.append(f'  <line x1="{ex:.1f}" y1="{ey:.1f}" x2="{ex:.1f}" y2="{oy}" stroke="{color}" stroke-width="1.6" stroke-dasharray="4,3"/>')
        body.append(f'  <circle cx="{ex:.1f}" cy="{ey:.1f}" r="5.5" fill="{color}" stroke="{s.SURFACE}" stroke-width="1.8"/>')
        body.append(s.text(ex + 10, ey - 2, lbl, size=11.5, weight="700", fill=color))
        body.append(s.text(ex, oy + 17, f"{pf:.3f}", size=10.5, weight="700", fill=color, anchor="middle", mono=True))

    # Right summary card
    body.append(f'  <rect x="526" y="138" width="302" height="250" rx="8" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.4"/>')
    body.append(s.text(677, 166, "Key Formulas & Takeaways", size=14, weight="700", fill=s.INK, anchor="middle"))
    body.append(f'  <line x1="546" y1="178" x2="808" y2="178" stroke="{s.GRID}" stroke-width="1.2"/>')
    lines = [
        ("PF = cos(θ)", s.ACCENT, 206, True),
        ("True Power = Apparent × PF", s.INK, 232, True),
        ("PF = True Power / Apparent", s.INK, 258, True),
        ("θ = 0°  →  PF = 1.000 (Resistive)", s.TEAL, 296, False),
        ("θ = 30° →  PF = 0.866", s.TEAL, 318, False),
        ("θ = 45° →  PF = 0.707", s.ACCENT, 340, False),
        ("θ = 60° →  PF = 0.500", s.AMBER, 362, False),
    ]
    for txt, col, yy, is_mono in lines:
        body.append(s.text(548, yy, txt, size=12, weight="700" if is_mono else "600", fill=col, mono=is_mono))

    body.append(s.text(440, 434, "Purely reactive (90°) has PF = 0 (zero true power); purely resistive (0°) has PF = 1.0.", size=11.5, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Power Factor cos theta at 30, 45, and 60 Degrees",
        "First-quadrant unit circle comparing power factor cosine projections at 30 degrees (0.866), 45 degrees (0.707), and 60 degrees (0.500).",
        "\n".join(body),
        marker_prefix="e3kt13",
    )


if __name__ == "__main__":
    out = OUT_DIR / "power-factor-angles.svg"
    out.write_text(power_factor_angles(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
