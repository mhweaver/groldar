#!/usr/bin/env python3
"""Generate original SVG diagram for Element 1 Key Topic 3: Watchkeeping.

Outputs:
  assets/diagrams/e1-kt03/silent-periods-watch.svg
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from style import ACCENT, AMBER, BG, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text  # noqa: E402


def arc_sector(cx: float, cy: float, r_outer: float, r_inner: float, deg_start: float, deg_end: float) -> str:
    """Annular sector path using 0 deg = 12 o'clock, clockwise positive."""
    a1 = math.radians(deg_start - 90)
    a2 = math.radians(deg_end - 90)
    x1o, y1o = cx + r_outer * math.cos(a1), cy + r_outer * math.sin(a1)
    x2o, y2o = cx + r_outer * math.cos(a2), cy + r_outer * math.sin(a2)
    x2i, y2i = cx + r_inner * math.cos(a2), cy + r_inner * math.sin(a2)
    x1i, y1i = cx + r_inner * math.cos(a1), cy + r_inner * math.sin(a1)
    large = 1 if (deg_end - deg_start) > 180 else 0
    return (
        f"M {x1o:.2f} {y1o:.2f} "
        f"A {r_outer:.2f} {r_outer:.2f} 0 {large} 1 {x2o:.2f} {y2o:.2f} "
        f"L {x2i:.2f} {y2i:.2f} "
        f"A {r_inner:.2f} {r_inner:.2f} 0 {large} 0 {x1i:.2f} {y1i:.2f} Z"
    )


def build_svg() -> str:
    w, h = 760, 320
    parts: list[str] = []

    # Left panel: 2182 kHz hourly silent period clock
    parts.append(panel(20, 18, 330, 284, "2182 kHz Silent Periods", "Twice each hour: :00–:03 and :30–:33"))
    cx, cy = 185, 168
    r_out, r_in = 84, 52

    # Base dial
    parts.append(f'  <circle cx="{cx}" cy="{cy}" r="{r_out}" fill="{BG}" stroke="{CORE_STROKE}" stroke-width="1.5"/>')
    parts.append(f'  <circle cx="{cx}" cy="{cy}" r="{r_in}" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>')

    # Silent period wedges: 0–3 min (0–18 deg) and 30–33 min (180–198 deg)
    parts.append(f'  <path d="{arc_sector(cx, cy, r_out, r_in, 0, 18)}" fill="{RED}" fill-opacity="0.82"/>')
    parts.append(f'  <path d="{arc_sector(cx, cy, r_out, r_in, 180, 198)}" fill="{RED}" fill-opacity="0.82"/>')

    # Minute tick marks (every 5 minutes)
    for m in range(0, 60, 5):
        ang = math.radians(m * 6 - 90)
        tick_in = r_out - (9 if m % 15 == 0 else 5)
        x1, y1 = cx + tick_in * math.cos(ang), cy + tick_in * math.sin(ang)
        x2, y2 = cx + r_out * math.cos(ang), cy + r_out * math.sin(ang)
        parts.append(
            f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{INK}" stroke-width="{1.6 if m % 15 == 0 else 1.0}"/>'
        )

    # Dial labels
    parts.append(text(cx, cy - r_out - 10, ":00–:03", size=11.5, weight="700", fill=RED, anchor="middle", mono=True))
    parts.append(text(cx, cy + r_out + 18, ":30–:33", size=11.5, weight="700", fill=RED, anchor="middle", mono=True))
    parts.append(text(cx + r_out + 10, cy + 4, ":15", size=11, weight="600", fill=MUTED, anchor="start", mono=True))
    parts.append(text(cx - r_out - 10, cy + 4, ":45", size=11, weight="600", fill=MUTED, anchor="end", mono=True))

    # Center text
    parts.append(text(cx, cy - 5, "LISTEN", size=12, weight="800", fill=INK, anchor="middle"))
    parts.append(text(cx, cy + 12, "3 min × 2/hr", size=10.5, weight="600", fill=MUTED, anchor="middle"))

    # Legend note below clock
    parts.append(f'  <rect x="44" y="275" width="12" height="10" rx="2" fill="{RED}" fill-opacity="0.82"/>')
    parts.append(text(62, 284, "No routine TX on 2182 kHz (Distress/Urgency/Safety only)", size=10.2, fill=MUTED))

    # Right panel: Compulsory Voice vs. DSC Watchkeeping Bands
    parts.append(panel(370, 18, 370, 284, "Compulsory Maritime Watches", "Continuous voice & automated DSC monitoring"))

    # Voice watch sub-card
    parts.append(f'  <rect x="390" y="76" width="330" height="90" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.3"/>')
    parts.append(text(404, 98, "NON-GMDSS VOICE WATCH", size=11, weight="800", fill=ACCENT))
    parts.append(text(404, 119, "VHF Ch 16 (156.8 MHz)  ·  Continuous at sea", size=11.5, weight="600", fill=INK))
    parts.append(text(404, 137, "2182 kHz (MF SSB)       ·  Open-sea watch", size=11.5, weight="600", fill=INK))
    parts.append(text(404, 155, "VTS exception (Area A1): Ch 13 + VTS channel", size=10.5, fill=MUTED))

    # DSC watch sub-card
    parts.append(f'  <rect x="390" y="182" width="330" height="100" rx="7" fill="{BG}" stroke="{TEAL}" stroke-width="1.3"/>')
    parts.append(text(404, 204, "MANDATORY GMDSS DSC WATCH BANDS", size=11, weight="800", fill=TEAL))

    # 4 DSC pill badges in a 2x2 grid
    pills = [
        (404, 218, 148, "VHF Ch 70", "156.525 MHz"),
        (560, 218, 148, "2 MHz MF DSC", "2187.5 kHz"),
        (404, 250, 148, "8 MHz HF DSC", "8414.5 kHz"),
        (560, 250, 148, "+1 Other HF", "4/6/12/16 MHz"),
    ]
    for px, py, pw, title_txt, sub_txt in pills:
        parts.append(f'  <rect x="{px}" y="{py}" width="{pw}" height="24" rx="5" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.0"/>')
        parts.append(text(px + 7, py + 15.5, title_txt, size=9.8, weight="700", fill=INK))
        parts.append(text(px + pw - 6, py + 15.5, sub_txt, size=8.4, fill=MUTED, anchor="end", mono=True))

    return svg_doc(
        w,
        h,
        "2182 kHz Silent Periods and Compulsory Maritime Radio Watches",
        "Clock showing twice-hourly 3-minute silent periods on 2182 kHz from :00 to :03 and :30 to :33 alongside a comparison of non-GMDSS voice watch frequencies and mandatory GMDSS DSC watch bands.",
        "\n".join(parts),
        marker_prefix="e1kt03",
    )


def main() -> None:
    out = REPO_ROOT / "assets" / "diagrams" / "e1-kt03" / "silent-periods-watch.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_svg(), encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
