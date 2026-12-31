#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 16 (Impedance Networks-1)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt16"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def complex_impedance_plane() -> str:
    body = []
    body.append(s.text(440, 32, "Rectangular Complex Impedance Plane (R ± jX)", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Real resistance (R) is always plotted horizontally (+first); inductive (+j) points up, capacitive (−j) points down", size=12, fill=s.MUTED, anchor="middle"))

    body.append(s.panel(24, 70, 832, 376, "Quadrants I (Inductive) and IV (Capacitive)", "Z = R + jX_L  (Series RL)   |   Z = R − jX_C  (Series RC)"))

    ox, oy = 116, 266
    # Axes
    body.append(f'  <line x1="{ox}" y1="{oy}" x2="540" y2="{oy}" stroke="{s.INK}" stroke-width="2" marker-end="url(#e3kt16-arr-accent)"/>')
    body.append(f'  <line x1="{ox}" y1="418" x2="{ox}" y2="122" stroke="{s.INK}" stroke-width="2" marker-end="url(#e3kt16-arr-accent)"/>')
    body.append(s.text(548, oy + 4, "Real Axis: R (Ω)", size=11.5, weight="700", fill=s.INK))
    body.append(s.text(ox + 12, 130, "+jX_L  (Inductive)", size=12, weight="700", fill=s.TEAL))
    body.append(s.text(ox + 12, 412, "−jX_C  (Capacitive)", size=12, weight="700", fill=s.AMBER))

    # Quadrant I vector: Z = 20 + j19 (scaled visually)
    vx1, vy1 = 290, 162
    body.append(f'  <line x1="{vx1}" y1="{oy}" x2="{vx1}" y2="{vy1}" stroke="{s.TEAL}" stroke-width="1.5" stroke-dasharray="4,3"/>')
    body.append(f'  <line x1="{ox}" y1="{vy1}" x2="{vx1}" y2="{vy1}" stroke="{s.TEAL}" stroke-width="1.5" stroke-dasharray="4,3"/>')
    body.append(f'  <line x1="{ox}" y1="{oy}" x2="{vx1 - 4}" y2="{vy1 + 2}" stroke="{s.TEAL}" stroke-width="3" marker-end="url(#e3kt16-arr-teal)"/>')
    body.append(s.text(vx1 + 8, vy1 - 4, "Z = 20 + j19 Ω", size=12.5, weight="700", fill=s.TEAL, mono=True))
    body.append(s.text(vx1 + 8, vy1 + 12, "Series RL (3-16B1)", size=11, fill=s.MUTED))

    # Quadrant IV vector: Z = 400 - j318 (scaled visually)
    vx2, vy2 = 436, 378
    body.append(f'  <line x1="{vx2}" y1="{oy}" x2="{vx2}" y2="{vy2}" stroke="{s.AMBER}" stroke-width="1.5" stroke-dasharray="4,3"/>')
    body.append(f'  <line x1="{ox}" y1="{vy2}" x2="{vx2}" y2="{vy2}" stroke="{s.AMBER}" stroke-width="1.5" stroke-dasharray="4,3"/>')
    body.append(f'  <line x1="{ox}" y1="{oy}" x2="{vx2 - 4}" y2="{vy2 - 2}" stroke="{s.AMBER}" stroke-width="3" marker-end="url(#e3kt16-arr-amber)"/>')
    body.append(s.text(vx2 - 8, vy2 + 16, "Z = 400 − j318 Ω", size=12.5, weight="700", fill=s.AMBER, anchor="end", mono=True))
    body.append(s.text(vx2 - 8, vy2 + 31, "Series RC (3-16B6)", size=11, fill=s.MUTED, anchor="end"))

    # Parallel vector example in Q4: 159 - j150
    vx3, vy3 = 236, 336
    body.append(f'  <line x1="{ox}" y1="{oy}" x2="{vx3 - 3}" y2="{vy3 - 2}" stroke="{s.ACCENT}" stroke-width="2.6" stroke-dasharray="6,3" marker-end="url(#e3kt16-arr-accent)"/>')
    body.append(s.text(vx3 + 8, vy3 - 2, "159 − j150 Ω", size=11.5, weight="700", fill=s.ACCENT, mono=True))
    body.append(s.text(vx3 + 8, vy3 + 12, "Parallel RC (3-16B5)", size=10.5, fill=s.MUTED))

    # Right info box
    body.append(f'  <rect x="576" y="138" width="258" height="252" rx="8" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.4"/>')
    body.append(s.text(705, 166, "Rectangular Form Rules", size=13.5, weight="700", fill=s.INK, anchor="middle"))
    body.append(f'  <line x1="594" y1="178" x2="816" y2="178" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(594, 204, "1. Real R is ALWAYS written first", size=11.5, weight="700", fill=s.INK))
    body.append(s.text(594, 226, "2. Inductive X_L uses +j", size=11.5, weight="700", fill=s.TEAL))
    body.append(s.text(594, 248, "3. Capacitive X_C uses −j", size=11.5, weight="700", fill=s.AMBER))
    body.append(f'  <line x1="594" y1="266" x2="816" y2="266" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(594, 290, "Parallel RC Conversion:", size=12, weight="700", fill=s.ACCENT))
    body.append(s.text(594, 314, "R_eq = (R · X²) / (R² + X²)", size=11, weight="600", fill=s.INK, mono=True))
    body.append(s.text(594, 336, "X_eq = (R² · X) / (R² + X²)", size=11, weight="600", fill=s.INK, mono=True))
    body.append(s.text(594, 366, "3-16B5: Z = 159 − j150 Ω", size=11.5, weight="700", fill=s.ACCENT, mono=True))

    body.append(s.text(440, 434, "Parallel equivalent impedance is always smaller than either branch component alone.", size=11.5, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "Rectangular Complex Impedance Plane",
        "Complex impedance plane plotting series RL (20 + j19 ohms), series RC (400 - j318 ohms), and parallel RC (159 - j150 ohms).",
        "\n".join(body),
        marker_prefix="e3kt16",
    )


if __name__ == "__main__":
    out = OUT_DIR / "complex-impedance-plane.svg"
    out.write_text(complex_impedance_plane(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
