#!/usr/bin/env python3
"""Generate original SVG diagram for Element 1 Key Topic 10: Distress Communications.

Outputs:
  assets/diagrams/e1-kt10/distress-priority-sequence.svg
"""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from style import ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text  # noqa: E402


def build_svg() -> str:
    w, h = 760, 310
    parts: list[str] = []

    # Left panel: Priority Hierarchy
    parts.append(panel(20, 18, 330, 274, "Maritime Priority Hierarchy", "47 CFR § 80.91 — Highest priority at top"))

    tiers = [
        (40, 74, 290, 44, RED, "1. DISTRESS  —  MAYDAY (×3)", "Grave & imminent danger; immediate help"),
        (40, 128, 290, 44, AMBER, "2. URGENCY  —  PAN-PAN (×3)", "Very urgent safety of vessel or person"),
        (40, 182, 290, 44, TEAL, "3. SAFETY  —  SECURITE (×3)", "Important nav or weather warning"),
        (40, 236, 290, 40, ACCENT, "4. ROUTINE  —  Working Traffic", "Normal ship-to-ship & shore comms"),
    ]
    for tx, ty, tw, th, color, head, sub in tiers:
        parts.append(
            f'  <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="7" '
            f'fill="{BG}" stroke="{color}" stroke-width="1.8"/>'
        )
        parts.append(f'  <rect x="{tx}" y="{ty}" width="8" height="{th}" rx="4" fill="{color}"/>')
        parts.append(text(tx + 18, ty + 18, head, size=11.2, weight="800", fill=color))
        parts.append(text(tx + 18, ty + 33, sub, size=10.2, fill=MUTED))

    # Right panel: Radiotelephone MAYDAY Sequence
    parts.append(panel(370, 18, 370, 274, "MAYDAY Call & Message Sequence", "47 CFR § 80.320 — Speak slowly & distinctly"))

    steps = [
        (392, 74, "STEP 1", "Distress Signal", '"MAYDAY, MAYDAY, MAYDAY"', RED),
        (392, 124, "STEP 2", "Station Identity", '"This is [vessel name / call sign] (×3)"', RED),
        (392, 174, "STEP 3", "Position & Hazard", "Lat/Lon + nature of distress + help needed", AMBER),
        (392, 224, "STEP 4", "Rescue Details", "POB, vessel length/color/type, wait for ack", TEAL),
    ]
    for i, (sx, sy, tag, label, detail, color) in enumerate(steps):
        parts.append(
            f'  <rect x="{sx}" y="{sy}" width="326" height="40" rx="7" '
            f'fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>'
        )
        parts.append(f'  <rect x="{sx + 8}" y="{sy + 9}" width="54" height="22" rx="4" fill="{color}" fill-opacity="0.16" stroke="{color}" stroke-width="0.9"/>')
        parts.append(text(sx + 35, sy + 24, tag, size=9.5, weight="800", fill=color, anchor="middle"))
        parts.append(text(sx + 72, sy + 18, label, size=11.2, weight="700", fill=INK))
        parts.append(text(sx + 72, sy + 32, detail, size=10, fill=MUTED))
        if i < len(steps) - 1:
            ax = sx + 163
            parts.append(
                f'  <line x1="{ax}" y1="{sy + 40}" x2="{ax}" y2="{sy + 50}" '
                f'stroke="{MUTED}" stroke-width="1.5" marker-end="url(#e1kt10-arr-accent)"/>'
            )

    parts.append(text(555, 280, "Repeat call & message at intervals until acknowledged", size=9.8, fill=MUTED, anchor="middle"))

    return svg_doc(
        w,
        h,
        "Maritime Communication Priority Hierarchy and MAYDAY Message Sequence",
        "Four-tier maritime priority ladder from Distress (MAYDAY) through Urgency (PAN-PAN), Safety (SECURITE), and Routine traffic, paired with the four-step radiotelephone MAYDAY call and message sequence.",
        "\n".join(parts),
        marker_prefix="e1kt10",
    )


def main() -> None:
    out = REPO_ROOT / "assets" / "diagrams" / "e1-kt10" / "distress-priority-sequence.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(), encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
