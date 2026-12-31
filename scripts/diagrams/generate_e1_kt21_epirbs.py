#!/usr/bin/env python3
"""Generate original SVG diagram for Element 1 Key Topic 21: EPIRBs.

Outputs:
  assets/diagrams/e1-kt21/cospas-sarsat-epirb.svg
"""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from style import ACCENT, AMBER, BG, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text  # noqa: E402


def build_svg() -> str:
    w, h = 760, 260
    parts: list[str] = []

    parts.append(panel(20, 18, 720, 224, "406 MHz EPIRB → COSPAS-SARSAT Distress Alerting Chain", "Automated global satellite search-and-rescue alerting from a float-free beacon to rescuers"))

    nodes = [
        (38, 92, 144, 78, RED, "406 MHz EPIRB", "Floats free & activates", "Digital vessel ID + flag"),
        (216, 92, 148, 78, ACCENT, "COSPAS-SARSAT", "SAR Satellites", "Relays 406 MHz burst"),
        (398, 92, 148, 78, AMBER, "LUT / MCC", "Ground Station", "Locates & decodes ID"),
        (580, 92, 142, 78, TEAL, "RCC / USCG", "Rescue Center", "Dispatches SAR units"),
    ]
    for i, (nx, ny, nw, nh, color, title_txt, line1, line2) in enumerate(nodes):
        parts.append(f'  <rect x="{nx}" y="{ny}" width="{nw}" height="{nh}" rx="8" fill="{BG}" stroke="{color}" stroke-width="1.8"/>')
        parts.append(f'  <rect x="{nx}" y="{ny}" width="{nw}" height="24" rx="8" fill="{color}" fill-opacity="0.16"/>')
        parts.append(f'  <rect x="{nx}" y="{ny + 16}" width="{nw}" height="8" fill="{color}" fill-opacity="0.16"/>')
        parts.append(text(nx + nw / 2, ny + 16.5, title_txt, size=10.5, weight="800", fill=color, anchor="middle"))
        parts.append(text(nx + nw / 2, ny + 44, line1, size=10.2, weight="700", fill=INK, anchor="middle"))
        parts.append(text(nx + nw / 2, ny + 61, line2, size=9.4, fill=MUTED, anchor="middle"))
        if i < len(nodes) - 1:
            ax1 = nx + nw
            ax2 = ax1 + 34
            ay = ny + nh / 2
            parts.append(f'  <line x1="{ax1}" y1="{ay}" x2="{ax2}" y2="{ay}" stroke="{color}" stroke-width="1.8" marker-end="url(#e1kt21-arr-accent)"/>')

    # Bottom note strip
    parts.append(f'  <rect x="38" y="188" width="684" height="36" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>')
    parts.append(text(380, 204, "121.5 MHz homing beacon helps aircraft/vessels close the final miles to survivors", size=10.2, weight="700", fill=INK, anchor="middle"))
    parts.append(text(380, 218, "False alert? Notify the U.S. Coast Guard or Rescue Coordination Center (RCC) AT ONCE — never ignore it!", size=9.5, weight="600", fill=RED, anchor="middle"))

    return svg_doc(
        w,
        h,
        "406 MHz EPIRB to COSPAS-SARSAT Alerting Chain",
        "Flow diagram tracing a float-free 406 MHz EPIRB distress signal through COSPAS-SARSAT satellites to a Local User Terminal and Mission Control Center (LUT/MCC), then to a Rescue Coordination Center (RCC/USCG) for rescue dispatch.",
        "\n".join(parts),
        marker_prefix="e1kt21",
    )


def main() -> None:
    out = REPO_ROOT / "assets" / "diagrams" / "e1-kt21" / "cospas-sarsat-epirb.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(), encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
