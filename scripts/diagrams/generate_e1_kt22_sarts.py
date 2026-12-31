#!/usr/bin/env python3
"""Generate original SVG diagram for Element 1 Key Topic 22: SARTs.

Outputs:
  assets/diagrams/e1-kt22/sart-radar-display.svg
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from style import ACCENT, AMBER, BG, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text  # noqa: E402


def build_svg() -> str:
    w, h = 760, 310
    parts: list[str] = []

    # Left panel: X-band interrogation link
    parts.append(panel(20, 18, 360, 274, "9 GHz SART Interrogation Cycle", "Responds only when illuminated by X-band radar"))

    # Rescuing ship box
    parts.append(f'  <rect x="44" y="102" width="110" height="62" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>')
    parts.append(text(99, 126, "RESCUE SHIP", size=10.5, weight="800", fill=ACCENT, anchor="middle"))
    parts.append(text(99, 142, "X-Band Radar", size=9.8, weight="600", fill=INK, anchor="middle"))
    parts.append(text(99, 155, "(9 GHz)", size=9.2, fill=MUTED, anchor="middle", mono=True))

    # Survival craft + raised SART mast
    parts.append(f'  <rect x="252" y="114" width="106" height="50" rx="7" fill="{BG}" stroke="{TEAL}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="305" y1="114" x2="305" y2="82" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(f'  <circle cx="305" cy="78" r="7" fill="{AMBER}" stroke="{INK}" stroke-width="1.2"/>')
    parts.append(text(305, 65, "Held as HIGH", size=9.4, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(305, 134, "SURVIVAL CRAFT", size=9.4, weight="800", fill=TEAL, anchor="middle"))
    parts.append(text(305, 149, "SART switched ON", size=9.2, fill=MUTED, anchor="middle"))

    # Interrogation arrows
    parts.append(f'  <line x1="156" y1="118" x2="248" y2="118" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e1kt22-arr-accent)"/>')
    parts.append(text(202, 111, "1. 9 GHz pulse", size=9.2, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(f'  <line x1="248" y1="146" x2="156" y2="146" stroke="{RED}" stroke-width="1.8" marker-end="url(#e1kt22-arr-red)"/>')
    parts.append(text(202, 160, "2. 12-dot reply", size=9.2, weight="700", fill=RED, anchor="middle"))

    # Key facts box inside left panel
    parts.append(f'  <rect x="44" y="188" width="314" height="84" rx="7" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>')
    parts.append(text(58, 210, "• Band: 9 GHz (9.2–9.5 GHz) — X-band ONLY", size=10.2, weight="600", fill=INK))
    parts.append(text(58, 229, "• Standby until hit by a 9 GHz radar sweep", size=10.2, fill=MUTED))
    parts.append(text(58, 248, "• Audible tone: alerts survivors help may be near", size=10.2, fill=MUTED))
    parts.append(text(58, 265, "• Max range: mount/hold as HIGH as possible", size=10.2, fill=TEAL, weight="700"))

    # Right panel: Radar PPI display showing 12 equally spaced dots
    parts.append(panel(400, 18, 340, 274, "X-Band Radar PPI Display", "12 equally spaced dots leading away"))
    cx, cy = 570, 174
    for r in (36, 70, 102):
        parts.append(f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRID}" stroke-width="1.1"/>')
    parts.append(f'  <circle cx="{cx}" cy="{cy}" r="102" fill="{BG}" fill-opacity="0.45" stroke="{CORE_STROKE}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="{cx - 102}" y1="{cy}" x2="{cx + 102}" y2="{cy}" stroke="{GRID}" stroke-width="0.9"/>')
    parts.append(f'  <line x1="{cx}" y1="{cy - 102}" x2="{cx}" y2="{cy + 102}" stroke="{GRID}" stroke-width="0.9"/>')
    # Own ship center dot
    parts.append(f'  <circle cx="{cx}" cy="{cy}" r="3.5" fill="{ACCENT}"/>')

    # 12 equally spaced radial dots at bearing 40 deg (northeast)
    ang = math.radians(-50)  # SVG angle
    for i in range(12):
        dist = 24 + i * 6.6
        dx = cx + dist * math.cos(ang)
        dy = cy + dist * math.sin(ang)
        col = RED if i == 0 else AMBER
        parts.append(f'  <circle cx="{dx:.1f}" cy="{dy:.1f}" r="2.7" fill="{col}"/>')

    # Pointer label to innermost dot (actual SART position)
    d0x, d0y = cx + 24 * math.cos(ang), cy + 24 * math.sin(ang)
    parts.append(f'  <line x1="{cx + 50}" y1="{cy + 18}" x2="{d0x + 4:.1f}" y2="{d0y + 4:.1f}" stroke="{RED}" stroke-width="1.1"/>')
    parts.append(text(cx + 52, cy + 22, "Dot 1 = SART", size=9.6, weight="800", fill=RED))
    parts.append(text(cx, cy + 114, "Line of 12 dots points radially outward (~0.64 nm apart)", size=9.2, fill=MUTED, anchor="middle"))

    return svg_doc(
        w,
        h,
        "9 GHz SART Interrogation and 12-Dot Radar Display",
        "Diagram showing a searching vessel's 9 GHz X-band radar interrogating an active SART held high on a survival craft, paired with a radar PPI scope displaying a radial line of 12 equally spaced dots starting at the SART location.",
        "\n".join(parts),
        marker_prefix="e1kt22",
    )


def main() -> None:
    out = REPO_ROOT / "assets" / "diagrams" / "e1-kt22" / "sart-radar-display.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(), encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
