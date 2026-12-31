#!/usr/bin/env python3
"""Generate original SVG diagram for Element 1 Key Topic 12: GMDSS Sea Areas.

Outputs:
  assets/diagrams/e1-kt12/gmdss-sea-areas.svg
"""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from style import ACCENT, AMBER, BG, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text  # noqa: E402


def build_svg() -> str:
    w, h = 760, 290
    parts: list[str] = []

    parts.append(panel(20, 18, 720, 254, "GMDSS Sea Areas & Primary Alerting Bands", "Range-based architecture linking ships in distress with shore SAR authorities & nearby shipping"))

    # Shore landmass bar on left
    parts.append(f'  <rect x="40" y="96" width="76" height="122" rx="6" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="1.3"/>')
    parts.append(text(78, 148, "SHORE", size=11, weight="800", fill=INK, anchor="middle"))
    parts.append(text(78, 163, "RCC / SAR", size=9.8, weight="600", fill=MUTED, anchor="middle"))
    parts.append(text(78, 178, "Coast Stn", size=9.5, fill=MUTED, anchor="middle"))

    # Sea Area bands side by side
    areas = [
        (124, 96, 134, 122, TEAL, "AREA A1", "~20–30 nm", "VHF Coast Stn", "Ch 70 DSC", "Ch 16 Voice"),
        (264, 96, 140, 122, ACCENT, "AREA A2", "~100–150 nm", "MF Coast Stn", "2187.5 kHz DSC", "2182 kHz Voice"),
        (410, 96, 162, 122, AMBER, "AREA A3", "~76°N to 76°S", "Satellite Coverage", "Inmarsat / Iridium*", "MF/HF Backup"),
        (578, 96, 142, 122, RED, "AREA A4", "Polar (>76°)", "Outside A1–A3", "HF DSC / NBDP", "406 MHz EPIRB"),
    ]
    for ax, ay, aw, ah, color, name, rng, cov, band1, band2 in areas:
        parts.append(f'  <rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="7" fill="{BG}" stroke="{color}" stroke-width="1.6"/>')
        parts.append(f'  <rect x="{ax}" y="{ay}" width="{aw}" height="28" rx="7" fill="{color}" fill-opacity="0.16"/>')
        parts.append(f'  <rect x="{ax}" y="{ay + 20}" width="{aw}" height="8" fill="{color}" fill-opacity="0.16"/>')
        parts.append(text(ax + aw / 2, ay + 19, name, size=11.5, weight="800", fill=color, anchor="middle"))
        parts.append(text(ax + aw / 2, ay + 47, rng, size=10.2, weight="700", fill=INK, anchor="middle"))
        parts.append(text(ax + aw / 2, ay + 64, cov, size=9.6, fill=MUTED, anchor="middle"))
        parts.append(f'  <line x1="{ax + 12}" y1="{ay + 74}" x2="{ax + aw - 12}" y2="{ay + 74}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(text(ax + aw / 2, ay + 92, band1, size=9.6, weight="700", fill=INK, anchor="middle", mono=True))
        parts.append(text(ax + aw / 2, ay + 109, band2, size=9.4, fill=MUTED, anchor="middle", mono=True))

    # Top linking bracket: Ship-to-shore & ship-to-ship alerting
    parts.append(f'  <line x1="78" y1="80" x2="649" y2="80" stroke="{ACCENT}" stroke-width="1.5" stroke-dasharray="5,4" marker-start="url(#e1kt12-arr-accent)" marker-end="url(#e1kt12-arr-accent)"/>')
    parts.append(f'  <rect x="242" y="68" width="256" height="20" rx="4" fill="{SURFACE}"/>')
    parts.append(text(370, 82, "Automated Distress Alerting: Shore ↔ Nearby Ships", size=10, weight="700", fill=ACCENT, anchor="middle"))

    # Footnote bar
    parts.append(text(40, 240, "Applies to: SOLAS ships ≥ 300 gross tons & passenger ships (> 12 passengers) on international voyages.", size=10.2, weight="600", fill=INK))
    parts.append(text(40, 256, "*Geostationary Inmarsat covers ~76°N–76°S (A3); IMO later added Iridium polar satellite coverage. U.S. has not declared Area A2.", size=9.2, fill=MUTED))

    return svg_doc(
        w,
        h,
        "GMDSS Sea Areas A1 through A4",
        "Diagram illustrating the four GMDSS Sea Areas moving offshore from shore RCC/SAR: Area A1 (VHF Ch 70 DSC), Area A2 (MF 2187.5 kHz DSC), Area A3 (recognized mobile satellite coverage), and Area A4 (polar regions outside A1-A3 using HF DSC and 406 MHz EPIRB).",
        "\n".join(parts),
        marker_prefix="e1kt12",
    )


def main() -> None:
    out = REPO_ROOT / "assets" / "diagrams" / "e1-kt12" / "gmdss-sea-areas.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(), encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
