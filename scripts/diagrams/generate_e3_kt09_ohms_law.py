#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 9 (Ohm's Law-1)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt09"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def ohms_law_triangle() -> str:
    body = []
    body.append(s.text(440, 32, "Ohm's Law Triangle & Series Dropping Resistor", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Relating voltage (E), current (I), and resistance (R) in a DC loop", size=12, fill=s.MUTED, anchor="middle"))

    # Left panel: Ohm's Law triangle
    body.append(s.panel(24, 70, 316, 376, "Ohm's Law Triangle", "Cover the unknown to read the formula"))
    cx = 182
    top_y, mid_y, bot_y = 132, 214, 290
    half_bot = 112
    half_mid = 58
    # Outer triangle
    body.append(f'  <polygon points="{cx},{top_y} {cx-half_bot},{bot_y} {cx+half_bot},{bot_y}" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="2.4" stroke-linejoin="round"/>')
    # Dividers
    body.append(f'  <line x1="{cx-half_mid}" y1="{mid_y}" x2="{cx+half_mid}" y2="{mid_y}" stroke="{s.ACCENT}" stroke-width="2.2"/>')
    body.append(f'  <line x1="{cx}" y1="{mid_y}" x2="{cx}" y2="{bot_y}" stroke="{s.ACCENT}" stroke-width="2.2"/>')
    # Labels inside triangle
    body.append(s.text(cx, 184, "E", size=30, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(cx, 202, "Volts (V)", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))
    body.append(s.text(cx - 46, 256, "I", size=26, weight="700", fill=s.TEAL, anchor="middle"))
    body.append(s.text(cx - 46, 274, "Amps (A)", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))
    body.append(s.text(cx + 46, 256, "R", size=26, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(s.text(cx + 46, 274, "Ohms (Ω)", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))
    body.append(s.text(cx, 256, "×", size=18, weight="700", fill=s.MUTED, anchor="middle"))

    # Equation pills
    for idx, (eq, color) in enumerate([
        ("E = I × R", s.ACCENT),
        ("I = E / R", s.TEAL),
        ("R = E / I", s.AMBER),
    ]):
        px = 42 + idx * 96
        body.append(f'  <rect x="{px}" y="314" width="88" height="36" rx="6" fill="{s.BG}" stroke="{color}" stroke-width="1.6"/>')
        body.append(s.text(px + 44, 337, eq, size=13, weight="700", fill=color, anchor="middle", mono=True))

    # Warning pill
    body.append(f'  <rect x="62" y="368" width="240" height="36" rx="6" fill="{s.SURFACE}" stroke="{s.RED}" stroke-width="1.6" stroke-dasharray="5,3"/>')
    body.append(s.text(182, 391, "Common trap:  I ≠ R / E", size=12.5, weight="700", fill=s.RED, anchor="middle", mono=True))
    body.append(s.text(182, 424, "Always verify units: V, A, Ω (not mA or kΩ)", size=11, fill=s.MUTED, anchor="middle"))

    # Right panel: Series dropping resistor schematic
    body.append(s.panel(358, 70, 498, 376, "Series Dropping Resistor Loop (3-9B6)", "Total loop resistance limits relay current to 125 mA"))

    # Loop wires
    x_l, x_r, y_t, y_b = 434, 766, 178, 310
    body.append(f'  <rect x="{x_l}" y="{y_t}" width="{x_r - x_l}" height="{y_b - y_t}" rx="2" fill="none" stroke="{s.INK}" stroke-width="2.2"/>')

    # Battery symbol on left leg
    body.append(f'  <rect x="{x_l - 14}" y="228" width="28" height="32" fill="{s.SURFACE}"/>')
    body.append(f'  <line x1="{x_l - 16}" y1="234" x2="{x_l + 16}" y2="234" stroke="{s.INK}" stroke-width="2.8"/>')
    body.append(f'  <line x1="{x_l - 9}" y1="244" x2="{x_l + 9}" y2="244" stroke="{s.INK}" stroke-width="2.8"/>')
    body.append(f'  <line x1="{x_l - 16}" y1="254" x2="{x_l + 16}" y2="254" stroke="{s.INK}" stroke-width="2.8"/>')
    body.append(s.text(x_l - 22, 226, "+", size=15, weight="700", fill=s.RED, anchor="end"))
    body.append(s.text(x_l - 22, 266, "−", size=15, weight="700", fill=s.ACCENT, anchor="end"))
    body.append(s.text(x_l - 24, 246, "110 V", size=13, weight="700", fill=s.INK, anchor="end", mono=True))
    body.append(s.text(x_l - 24, 261, "DC", size=11, fill=s.MUTED, anchor="end"))

    # Top series resistor R_series
    body.append(f'  <rect x="556" y="{y_t - 14}" width="88" height="28" fill="{s.SURFACE}"/>')
    pts_top = "556,178 564,166 576,190 588,166 600,190 612,166 624,190 636,166 644,178"
    body.append(f'  <polyline points="{pts_top}" fill="none" stroke="{s.ACCENT}" stroke-width="2.4" stroke-linejoin="round"/>')
    body.append(s.text(600, 146, "R_series = 380 Ω", size=12.5, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    body.append(s.text(600, 161, "Drop: 47.5 V", size=11, weight="600", fill=s.TEAL, anchor="middle"))

    # Right leg relay coil R_coil
    body.append(f'  <rect x="{x_r - 14}" y="208" width="28" height="72" fill="{s.SURFACE}"/>')
    pts_right = f"{x_r},208 {x_r-12},216 {x_r+12},228 {x_r-12},240 {x_r+12},252 {x_r-12},264 {x_r+12},272 {x_r},280"
    body.append(f'  <polyline points="{pts_right}" fill="none" stroke="{s.AMBER}" stroke-width="2.4" stroke-linejoin="round"/>')
    body.append(s.text(x_r + 22, 232, "Relay Coil", size=12, weight="700", fill=s.AMBER))
    body.append(s.text(x_r + 22, 248, "500 Ω", size=12.5, weight="700", fill=s.INK, mono=True))
    body.append(s.text(x_r + 22, 264, "Drop: 62.5 V", size=11, weight="600", fill=s.TEAL))

    # Current arrow on bottom wire
    body.append(f'  <line x1="654" y1="{y_b + 16}" x2="546" y2="{y_b + 16}" stroke="{s.TEAL}" stroke-width="2.2" marker-end="url(#e3kt09-arr-teal)"/>')
    body.append(s.text(600, y_b + 34, "I = 125 mA = 0.125 A (same everywhere in series)", size=11.5, weight="700", fill=s.TEAL, anchor="middle"))

    # Calculation box
    body.append(f'  <rect x="380" y="360" width="454" height="68" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.3"/>')
    body.append(s.text(607, 381, "R_total = E / I = 110 V / 0.125 A = 880 Ω", size=12.5, weight="700", fill=s.INK, anchor="middle", mono=True))
    body.append(s.text(607, 401, "R_series = R_total − R_coil = 880 Ω − 500 Ω = 380 Ω", size=12.5, weight="700", fill=s.ACCENT, anchor="middle", mono=True))
    body.append(s.text(607, 419, "Check: 47.5 V + 62.5 V = 110.0 V  ✓", size=11, fill=s.TEAL, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Ohm's Law Triangle and Series Dropping Resistor Loop",
        "Left panel shows the E-I-R Ohm's Law triangle and formulas. Right panel shows a 110 V DC series dropping resistor of 380 ohms protecting a 500 ohm relay coil at 125 mA.",
        "\n".join(body),
        marker_prefix="e3kt09",
    )


if __name__ == "__main__":
    out = OUT_DIR / "ohms-law-triangle.svg"
    out.write_text(ohms_law_triangle(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
