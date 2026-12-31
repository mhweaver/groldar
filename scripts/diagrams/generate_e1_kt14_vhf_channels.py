#!/usr/bin/env python3
"""Generate original SVG diagram for Element 1 Key Topic 14: VHF Channel Selection.

Outputs:
  assets/diagrams/e1-kt14/vhf-channel-roles.svg
"""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from style import ACCENT, AMBER, BG, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text  # noqa: E402


def build_svg() -> str:
    w, h = 760, 320
    parts: list[str] = []

    # Top panel: Simplex vs. Duplex diagram
    parts.append(panel(20, 18, 720, 130, "Simplex vs. Duplex Marine VHF Operation", "Why safety/VTS channels use a single shared frequency while shore telephone channels use paired frequencies"))

    # Left half: Simplex
    parts.append(f'  <rect x="40" y="68" width="328" height="66" rx="7" fill="{BG}" stroke="{TEAL}" stroke-width="1.3"/>')
    parts.append(text(204, 86, "SIMPLEX (One Shared Frequency)", size=10.5, weight="800", fill=TEAL, anchor="middle"))
    # Two ships + observer
    parts.append(f'  <rect x="56" y="96" width="66" height="26" rx="5" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1"/>')
    parts.append(text(89, 113, "Ship A", size=10, weight="700", fill=INK, anchor="middle"))
    parts.append(f'  <rect x="286" y="96" width="66" height="26" rx="5" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1"/>')
    parts.append(text(319, 113, "Ship B", size=10, weight="700", fill=INK, anchor="middle"))
    parts.append(f'  <line x1="126" y1="109" x2="282" y2="109" stroke="{TEAL}" stroke-width="1.8" marker-start="url(#e1kt14-arr-teal)" marker-end="url(#e1kt14-arr-teal)"/>')
    parts.append(text(204, 104, "156.8 MHz (Ch 16)", size=9.2, weight="700", fill=TEAL, anchor="middle", mono=True))
    parts.append(text(204, 125, "Nearby vessels hear BOTH sides", size=9.2, fill=MUTED, anchor="middle"))

    # Right half: Duplex
    parts.append(f'  <rect x="392" y="68" width="328" height="66" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.3"/>')
    parts.append(text(556, 86, "DUPLEX (Two Paired Frequencies)", size=10.5, weight="800", fill=ACCENT, anchor="middle"))
    parts.append(f'  <rect x="408" y="96" width="66" height="26" rx="5" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1"/>')
    parts.append(text(441, 113, "Ship", size=10, weight="700", fill=INK, anchor="middle"))
    parts.append(f'  <rect x="638" y="96" width="66" height="26" rx="5" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1"/>')
    parts.append(text(671, 113, "Shore", size=10, weight="700", fill=INK, anchor="middle"))
    parts.append(f'  <line x1="478" y1="103" x2="634" y2="103" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#e1kt14-arr-accent)"/>')
    parts.append(text(556, 99, "TX 157.4 MHz (Ch 28)", size=8.6, weight="700", fill=ACCENT, anchor="middle", mono=True))
    parts.append(f'  <line x1="634" y1="117" x2="478" y2="117" stroke="{AMBER}" stroke-width="1.6" marker-end="url(#e1kt14-arr-amber)"/>')
    parts.append(text(556, 128, "RX 162.0 MHz (Ch 28)", size=8.6, weight="700", fill=AMBER, anchor="middle", mono=True))

    # Bottom panel: Key Marine VHF Channel Roles
    parts.append(panel(20, 162, 720, 140, "Key Marine VHF Channel Assignments", "Commonly tested FCC Element 1 channels (plus 121.5 MHz A3E aircraft distress)"))

    cards = [
        (38, 212, 160, "Ch 16", "156.800 MHz · Simplex", "Distress, Safety & Calling", RED),
        (212, 212, 160, "Ch 70", "156.525 MHz · Simplex", "Digital Selective Calling ONLY", TEAL),
        (386, 212, 160, "Ch 13", "156.650 MHz · Simplex", "Bridge-to-Bridge Nav (1 W)", ACCENT),
        (560, 212, 160, "Ch 08", "156.400 MHz · Simplex", "Routine Commercial Intership", ACCENT),
        (38, 256, 222, "Ch 28", "157.4/162.0 MHz · Duplex", "Public Coast / Shore Telephone", AMBER),
        (274, 256, 222, "Ch 06", "156.300 MHz · Simplex", "Intership Safety & SAR Ops", TEAL),
        (510, 256, 210, "Ch 22A", "157.100 MHz · Simplex", "USCG Liaison (U.S. waters)", ACCENT),
    ]
    for cx, cy, cw, ch_name, freq, role, color in cards:
        parts.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="36" rx="6" fill="{BG}" stroke="{color}" stroke-width="1.2"/>')
        parts.append(text(cx + 9, cy + 15, ch_name, size=11, weight="800", fill=color))
        parts.append(text(cx + cw - 8, cy + 14.5, freq.split(" · ")[0], size=8.6, fill=MUTED, anchor="end", mono=True))
        parts.append(text(cx + 9, cy + 29, role, size=9.4, fill=INK))

    return svg_doc(
        w,
        h,
        "Marine VHF Simplex vs. Duplex Operation and Key Channel Assignments",
        "Comparison showing simplex single-frequency marine VHF operation (Channel 16) versus duplex paired-frequency operation (Channel 28), alongside cards summarizing key channels: Ch 16, Ch 70, Ch 13, Ch 08, Ch 28, Ch 06, and Ch 22A.",
        "\n".join(parts),
        marker_prefix="e1kt14",
    )


def main() -> None:
    out = REPO_ROOT / "assets" / "diagrams" / "e1-kt14" / "vhf-channel-roles.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(), encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
