#!/usr/bin/env python3
"""Generate original SVG diagram for the Introduction & Exam Guide page.

Outputs:
  assets/diagrams/intro/license-pathway.svg
"""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from style import ACCENT, AMBER, BG, CORE_STROKE, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text  # noqa: E402


def build_svg() -> str:
    w, h = 760, 310
    parts: list[str] = []

    # Top panel: Credential Stacking Pathway
    parts.append(panel(20, 18, 720, 174, "FCC Commercial License Pathway (Elements 1, 3, and 8)", "Each written exam builds cumulative operating and maintenance privileges"))

    cards = [
        (38, 76, 206, 98, TEAL, "ELEMENT 1", "24 Qs · 18 to pass (75%)", "MROP (MP)", "Maritime radio law & ops", "Operating only — no repairs"),
        (277, 76, 206, 98, ACCENT, "ELEMENTS 1 + 3", "100 Qs · 75 to pass (75%)", "GROL (PG)", "Adds Element 3 electronics", "Repair/adjust radio TX/RX"),
        (516, 76, 206, 98, AMBER, "GROL (PG) + ELEMENT 8", "50 Qs · 38 to pass (76% / ≥75%)", "Ship Radar Endorsement", "Affixed to PG, T, or DM (DB)", "Repair/adjust shipboard radar"),
    ]
    for i, (cx, cy, cw, ch, color, kicker, meta, cred, line1, line2) in enumerate(cards):
        parts.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="8" fill="{BG}" stroke="{color}" stroke-width="1.8"/>')
        parts.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="24" rx="8" fill="{color}" fill-opacity="0.16"/>')
        parts.append(f'  <rect x="{cx}" y="{cy + 16}" width="{cw}" height="8" fill="{color}" fill-opacity="0.16"/>')
        parts.append(text(cx + cw / 2, cy + 16, kicker, size=10, weight="800", fill=color, anchor="middle"))
        parts.append(text(cx + cw / 2, cy + 41, cred, size=12, weight="800", fill=INK, anchor="middle"))
        parts.append(text(cx + cw / 2, cy + 56, meta, size=9.6, weight="600", fill=color, anchor="middle", mono=True))
        parts.append(f'  <line x1="{cx + 14}" y1="{cy + 64}" x2="{cx + cw - 14}" y2="{cy + 64}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(text(cx + cw / 2, cy + 79, line1, size=9.6, fill=INK, anchor="middle"))
        parts.append(text(cx + cw / 2, cy + 92, line2, size=9.2, fill=MUTED, anchor="middle"))
        if i < 2:
            ax1 = cx + cw
            ax2 = ax1 + 33
            ay = cy + ch / 2
            parts.append(f'  <line x1="{ax1}" y1="{ay}" x2="{ax2}" y2="{ay}" stroke="{CORE_STROKE}" stroke-width="1.8" marker-end="url(#intro-arr-accent)"/>')
            parts.append(text((ax1 + ax2) / 2, ay - 7, "add", size=8.6, weight="700", fill=MUTED, anchor="middle"))

    # Bottom panel: Exam-to-License Workflow
    parts.append(panel(20, 206, 720, 86, "From Study to Lifetime License (47 CFR Part 13)", "Official COLEM testing and FCC ULS filing workflow"))

    steps = [
        (38, 250, 118, "1. Study Pools", "E1 / E3 / E8", ACCENT),
        (178, 250, 126, "2. COLEM Exam", "75% to pass", TEAL),
        (326, 250, 126, "3. PPC Issued", "Valid 365 days", AMBER),
        (474, 250, 120, "4. Form 605", "File via ULS", ACCENT),
        (616, 250, 106, "5. Granted", "Lifetime term", TEAL),
    ]
    for i, (sx, sy, sw, title_txt, sub_txt, color) in enumerate(steps):
        parts.append(f'  <rect x="{sx}" y="{sy}" width="{sw}" height="32" rx="6" fill="{SURFACE}" stroke="{color}" stroke-width="1.3"/>')
        parts.append(text(sx + sw / 2, sy + 14, title_txt, size=9.8, weight="800", fill=INK, anchor="middle"))
        parts.append(text(sx + sw / 2, sy + 26, sub_txt, size=8.8, fill=MUTED, anchor="middle"))
        if i < len(steps) - 1:
            nx = steps[i + 1][0]
            parts.append(f'  <line x1="{sx + sw}" y1="{sy + 16}" x2="{nx}" y2="{sy + 16}" stroke="{CORE_STROKE}" stroke-width="1.4" marker-end="url(#intro-arr-accent)"/>')

    return svg_doc(
        w,
        h,
        "FCC Commercial License Pathway for Elements 1, 3, and 8",
        "Diagram showing how Written Element 1 grants the Marine Radio Operator Permit (MP), Elements 1 and 3 grant the General Radiotelephone Operator License (PG), and adding Element 8 adds the Ship Radar Endorsement. Bottom row outlines the five-step COLEM exam and FCC Form 605 ULS workflow leading to a lifetime license.",
        "\n".join(parts),
        marker_prefix="intro",
    )


def main() -> None:
    out = REPO_ROOT / "assets" / "diagrams" / "intro" / "license-pathway.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(), encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
