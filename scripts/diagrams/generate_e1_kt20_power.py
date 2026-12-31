#!/usr/bin/env python3
"""Generate original SVG diagram for Element 1 Key Topic 20: Power Sources.

Outputs:
  assets/diagrams/e1-kt20/gmdss-power-architecture.svg
"""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from style import ACCENT, AMBER, BG, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text  # noqa: E402


def build_svg() -> str:
    w, h = 760, 270
    parts: list[str] = []

    parts.append(panel(20, 18, 720, 234, "Three-Tier GMDSS Shipboard Power Architecture", "47 CFR § 80.1099 — Defense in depth so distress communications survive total ship blackout"))

    # Three source boxes on left/center
    sources = [
        (44, 78, 196, 68, ACCENT, "TIER 1: MAIN POWER", "Ship's Service Generators", "Normal underway supply"),
        (282, 78, 196, 68, AMBER, "TIER 2: EMERGENCY POWER", "Emergency Diesel Generator", "Backup when main fails"),
        (520, 78, 196, 68, TEAL, "TIER 3: RESERVE (RSE)", "Independent Battery Bank", "Independent of ship electrical sys"),
    ]
    for i, (sx, sy, sw, sh, color, tier, label, sub) in enumerate(sources):
        parts.append(f'  <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="8" fill="{BG}" stroke="{color}" stroke-width="1.8"/>')
        parts.append(text(sx + sw / 2, sy + 21, tier, size=10.2, weight="800", fill=color, anchor="middle"))
        parts.append(text(sx + sw / 2, sy + 39, label, size=11, weight="700", fill=INK, anchor="middle"))
        parts.append(text(sx + sw / 2, sy + 55, sub, size=9.4, fill=MUTED, anchor="middle"))
        if i < 2:
            parts.append(
                f'  <line x1="{sx + sw}" y1="{sy + sh / 2}" x2="{sx + sw + 42}" y2="{sy + sh / 2}" '
                f'stroke="{RED}" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#e1kt20-arr-red)"/>'
            )
            parts.append(text(sx + sw + 21, sy + sh / 2 - 7, "if fails", size=8.6, weight="700", fill=RED, anchor="middle"))

    # Downward arrows into GMDSS Console bus
    for cx, color in ((142, ACCENT), (380, AMBER), (618, TEAL)):
        parts.append(
            f'  <line x1="{cx}" y1="146" x2="{cx}" y2="178" '
            f'stroke="{color}" stroke-width="1.8" marker-end="url(#e1kt20-arr-accent)"/>'
        )

    # Bottom GMDSS Radio Console load bar
    parts.append(f'  <rect x="64" y="180" width="632" height="44" rx="8" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.6"/>')
    parts.append(text(380, 199, "GMDSS RADIO INSTALLATION — DISTRESS & SAFETY COMMUNICATIONS", size=11.5, weight="800", fill=INK, anchor="middle"))
    parts.append(text(380, 215, "VHF-DSC  ·  MF/HF-DSC  ·  Inmarsat / Satellite  ·  Emergency Lighting", size=9.8, fill=MUTED, anchor="middle"))

    # Footnote
    parts.append(text(44, 242, "All newly constructed GMDSS ships require BOTH emergency power AND an independent Reserve Source of Energy (RSE).", size=9.6, weight="600", fill=MUTED))

    return svg_doc(
        w,
        h,
        "Three-Tier GMDSS Shipboard Power Architecture",
        "Diagram showing Tier 1 Main Power, Tier 2 Emergency Diesel Generator, and Tier 3 independent Reserve Source of Energy (RSE) battery bank feeding the GMDSS radio installation so distress communications stay alive during a total ship blackout.",
        "\n".join(parts),
        marker_prefix="e1kt20",
    )


def main() -> None:
    out = REPO_ROOT / "assets" / "diagrams" / "e1-kt20" / "gmdss-power-architecture.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(), encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
