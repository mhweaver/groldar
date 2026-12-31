"""Generate SVG diagram for Element 3 Key Topic 97: INMARSAT Terminal Family."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt97/inmarsat-terminal-comparison.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 390
    parts = [
        text(28, 34, "INMARSAT Maritime Terminal Family Compared", size=17, weight="700"),
        text(28, 54, "Smallest omnidirectional dome (left) to largest high-speed stabilized dish (right) (3-97P1–3-97P6)", size=11.5, fill=MUTED),
    ]
    cols = [
        ("INMARSAT-C", "3-97P1, P5", TEAL, "Small Omni Dome", "NO stabilization needed", "Store-and-Forward", "Routine & Distress", "NO Voice", "Low-rate text/MSI"),
        ("Mini-M", "3-97P2", ACCENT, "Compact Dish", "Uses Spot Beams", "Small Craft Comms", "Voice / Fax / Data", "Portable/Yacht", "Lower power draw"),
        ("INMARSAT-M", "3-97P6", AMBER, "Mid-Size Dish", "Stabilized gimbal", "Voice: 6.2 kbps", "Data: 2.4 kbps", "Fax: 2.4 kbps", "Supports E-mail"),
        ("B / M4 / Fleet", "3-97P3, P4, P5", RED, "Large Stabilized Dish", "High-gain directional", "B Voice: 16 kbps", "B Fax: 14.4 kbps", "HSD: 64 / 54 kbps", "Trio: B, M4, Fleet"),
    ]
    cx = 24
    cw = 192
    for title, qid, col, ant, ant2, l1, l2, l3, l4 in cols:
        parts.append(f'  <rect x="{cx}" y="78" width="{cw}" height="284" rx="8" fill="{SURFACE}" stroke="{col}" stroke-width="1.8"/>')
        parts.append(f'  <rect x="{cx}" y="78" width="{cw}" height="46" rx="8" fill="{col}" fill-opacity="0.12"/>')
        parts.append(text(cx + cw / 2, 100, title, size=13, weight="700", fill=col, anchor="middle"))
        parts.append(text(cx + cw / 2, 116, qid, size=9.8, weight="600", fill=MUTED, anchor="middle", mono=True))
        parts.append(text(cx + cw / 2, 152, ant, size=11, weight="700", fill=INK, anchor="middle"))
        parts.append(text(cx + cw / 2, 170, ant2, size=10, fill=MUTED, anchor="middle"))
        parts.append(f'  <line x1="{cx + 16}" y1="188" x2="{cx + cw - 16}" y2="188" stroke="{GRID}" stroke-width="1.2"/>')
        parts.append(text(cx + cw / 2, 218, l1, size=11, weight="600", fill=INK, anchor="middle"))
        parts.append(text(cx + cw / 2, 246, l2, size=10.8, fill=INK, anchor="middle"))
        parts.append(text(cx + cw / 2, 274, l3, size=10.8, fill=col if "HSD" in l3 or "NO" in l3 else INK, weight="700" if "HSD" in l3 or "NO" in l3 else "400", anchor="middle"))
        parts.append(text(cx + cw / 2, 306, l4, size=10.2, fill=MUTED, anchor="middle"))
        cx += cw + 14.6

    parts.append(text(430, 380, "Antenna size & data speed increase from left (INMARSAT-C) to right (INMARSAT-B / M4 / Fleet) →", size=10.5, weight="600", fill=MUTED, anchor="middle"))
    return svg_doc(
        w, h,
        "INMARSAT Maritime Terminal Family Compared",
        "Four-column comparison of INMARSAT-C, Mini-M, INMARSAT-M, and high-speed INMARSAT-B / M4 / Fleet terminals.",
        "\n".join(parts),
        marker_prefix="e3k97",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
