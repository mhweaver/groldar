#!/usr/bin/env python3
"""Generate original SVG diagram for Element 1 Key Topic 19: Antennas.

Outputs:
  assets/diagrams/e1-kt19/whip-vs-longwire.svg
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from style import ACCENT, AMBER, BG, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text  # noqa: E402


def build_svg() -> str:
    w, h = 760, 290
    parts: list[str] = []

    # Left panel: Vertical whip omnidirectional circular horizontal pattern
    parts.append(panel(20, 18, 250, 254, "Vertical Whip (Top View)", "Omnidirectional circular pattern"))
    cx1, cy1 = 145, 162
    for r in (26, 52, 76):
        parts.append(f'  <circle cx="{cx1}" cy="{cy1}" r="{r}" fill="none" stroke="{GRID}" stroke-width="1" stroke-dasharray="3,3"/>')
    parts.append(f'  <circle cx="{cx1}" cy="{cy1}" r="66" fill="{TEAL}" fill-opacity="0.16" stroke="{TEAL}" stroke-width="2.2"/>')
    parts.append(f'  <circle cx="{cx1}" cy="{cy1}" r="6" fill="{INK}" stroke="{SURFACE}" stroke-width="1.5"/>')
    parts.append(text(cx1, cy1 - 74, "Equal gain", size=9.6, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(cx1, cy1 + 88, "Circular pattern (360°)", size=10.2, weight="700", fill=INK, anchor="middle"))

    # Middle panel: Long-wire directional pattern (top view)
    parts.append(panel(285, 18, 240, 254, "Long Wire (Top View)", "Directional lobes; nulls off ends"))
    cx2, cy2 = 405, 162
    for r in (36, 70):
        parts.append(f'  <circle cx="{cx2}" cy="{cy2}" r="{r}" fill="none" stroke="{GRID}" stroke-width="1" stroke-dasharray="3,3"/>')
    # Wire axis horizontal
    parts.append(f'  <line x1="{cx2 - 74}" y1="{cy2}" x2="{cx2 + 74}" y2="{cy2}" stroke="{CORE_STROKE}" stroke-width="2.4"/>')
    # Two lobes (upper and lower)
    pts_top: list[str] = []
    pts_bot: list[str] = []
    for deg in range(0, 181, 5):
        rad = math.radians(deg)
        mag = 62 * (math.sin(rad) ** 1.35)
        x = cx2 + mag * math.cos(rad)
        y_t = cy2 - mag * math.sin(rad)
        y_b = cy2 + mag * math.sin(rad)
        pts_top.append(f"{x:.1f},{y_t:.1f}")
        pts_bot.append(f"{x:.1f},{y_b:.1f}")
    parts.append(f'  <polygon points="{" ".join(pts_top)}" fill="{ACCENT}" fill-opacity="0.16" stroke="{ACCENT}" stroke-width="2"/>')
    parts.append(f'  <polygon points="{" ".join(pts_bot)}" fill="{ACCENT}" fill-opacity="0.16" stroke="{ACCENT}" stroke-width="2"/>')
    parts.append(text(cx2, cy2 - 74, "Stronger broadside", size=9.4, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(cx2, cy2 + 88, "Uneven coverage by heading", size=10.2, weight="700", fill=MUTED, anchor="middle"))

    # Right panel: Antenna tuner block diagram
    parts.append(panel(540, 18, 200, 254, "Antenna Tuner Role", "Electrical matching only"))
    boxes = [
        (564, 80, 152, 42, "MF/HF Transceiver", "50 Ω RF output", ACCENT),
        (564, 142, 152, 46, "Antenna Tuner", "Alters electrical Z (L/C)", AMBER),
        (564, 208, 152, 42, "Vertical Whip", "Fixed physical length", TEAL),
    ]
    for i, (bx, by, bw, bh, title_txt, sub_txt, color) in enumerate(boxes):
        parts.append(f'  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="{BG}" stroke="{color}" stroke-width="1.5"/>')
        parts.append(text(bx + bw / 2, by + 18, title_txt, size=10.5, weight="800", fill=color, anchor="middle"))
        parts.append(text(bx + bw / 2, by + 32, sub_txt, size=9.4, fill=MUTED, anchor="middle"))
        if i < 2:
            parts.append(
                f'  <line x1="{bx + bw / 2}" y1="{by + bh}" x2="{bx + bw / 2}" y2="{by + bh + 20}" '
                f'stroke="{INK}" stroke-width="1.6" marker-end="url(#e1kt19-arr-accent)"/>'
            )

    parts.append(text(640, 263, "Vertically polarized over seawater", size=9.2, fill=MUTED, anchor="middle"))

    return svg_doc(
        w,
        h,
        "Vertical Whip vs. Long Wire Radiation Patterns and Antenna Tuner",
        "Horizontal plane comparison showing a vertical whip antenna's circular omnidirectional radiation pattern versus a long-wire antenna's directional lobes, plus a block diagram of an antenna tuner electrically matching a transceiver to a fixed-length whip.",
        "\n".join(parts),
        marker_prefix="e1kt19",
    )


def main() -> None:
    out = REPO_ROOT / "assets" / "diagrams" / "e1-kt19" / "whip-vs-longwire.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(), encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
