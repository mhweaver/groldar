"""Generate SVG diagram for Element 8 Key Topic 35: Digital Radar Memory Systems."""

import math
from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt35/digital-radar-dual-memory-correlation.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def mini_grid(x0, y0, cell, cells_mark):
    out = []
    for r in range(3):
        for c in range(4):
            x, y = x0 + c * cell, y0 + r * cell
            fill = SURFACE
            stroke = GRID
            if (r, c) in cells_mark:
                fill, stroke = cells_mark[(r, c)]
            out.append(f'  <rect x="{x}" y="{y}" width="{cell - 3}" height="{cell - 3}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>')
    return "\n".join(out)


def build() -> str:
    w, h = 900, 410
    cx, cy, r = 134, 212, 68
    spokes = []
    for deg in range(0, 360, 15):
        rad = math.radians(deg)
        spokes.append(f'  <line x1="{cx}" y1="{cy}" x2="{cx + r * math.cos(rad):.1f}" y2="{cy + r * math.sin(rad):.1f}" stroke="{GRID}" stroke-width="1"/>')

    parts = [
        text(28, 34, "Digitized RADAR Memory & Dual-Sweep Sea-Clutter Correlation", size=17, weight="700"),
        text(28, 54, "4,096 azimuth segments (2¹²), DRAM periodic refresh, and 2-sweep AND correlation rejecting random waves (8-35D1–D6)", size=10.3, fill=MUTED),

        # Left panel: 360° Sweep & DRAM
        panel(24, 72, 340, 314, "1. Digitized Sweep & DRAM", "4,096 azimuth segments & refresh (8-35D1–D3)"),
        f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        "\n".join(spokes),
        f'  <circle cx="{cx}" cy="{cy}" r="14" fill="{ACCENT}" fill-opacity="0.16" stroke="{ACCENT}" stroke-width="1.2"/>',
        text(cx, cy + 4, "360°", size=9.2, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(282, 198, "4,096", size=17, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(282, 216, "Azimuth", size=10.2, weight="700", fill=INK, anchor="middle"),
        text(282, 230, "Segments", size=10.2, weight="700", fill=INK, anchor="middle"),
        text(282, 246, "(2¹² · 8-35D1)", size=8.8, fill=MUTED, anchor="middle", mono=True),
        f'  <line x1="{cx + r}" y1="{cy}" x2="232" y2="{cy}" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8d35-arr-accent)"/>',

        # DRAM chip block
        f'  <rect x="44" y="298" width="300" height="70" rx="7" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.6"/>',
        text(194, 321, "DRAM (Dynamic Random Access Memory)", size=10.5, weight="700", fill=AMBER, anchor="middle"),
        text(194, 339, "Stores data as tiny capacitor charges", size=9.2, fill=INK, anchor="middle"),
        text(194, 355, "Requires periodic REFRESH cycle (8-35D2, D3)", size=9.0, weight="700", fill=INK, anchor="middle"),

        # Right panel: Dual-memory sea-clutter rejection
        panel(380, 72, 496, 314, "2. Dual-Memory Sea-Clutter Rejection (8-35D4–D6)", "Compares 2 sequential memory cells to eliminate fluctuating sea return"),

        # Sweep 1 grid
        text(472, 134, "Sweep 1 Memory Cell", size=10.0, weight="700", fill=INK, anchor="middle"),
        mini_grid(408, 144, 32, {
            (0, 2): (f"{TEAL}", TEAL),       # Real ship Pos A
            (2, 0): (f"{RED}", RED),         # Random wave Pos B
        }),
        text(472, 254, "Ship (A) + Wave (B)", size=8.8, fill=MUTED, anchor="middle"),

        # Sweep 2 grid
        text(472, 280, "Sweep 2 Memory Cell", size=10.0, weight="700", fill=INK, anchor="middle"),
        mini_grid(408, 290, 32, {
            (0, 2): (f"{TEAL}", TEAL),       # Real ship Pos A
            (1, 3): (f"{AMBER}", AMBER),     # Different wave Pos C
        }),
        text(472, 376, "Ship (A) + Wave (C)", size=8.8, fill=MUTED, anchor="middle"),

        # Arrows to AND compare gate
        f'  <path d="M 540 190 L 580 190 L 580 232 L 604 232" fill="none" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8d35-arr-accent)"/>',
        f'  <path d="M 540 326 L 580 326 L 580 256 L 604 256" fill="none" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8d35-arr-accent)"/>',

        # COMPARE (AND) gate
        f'  <rect x="608" y="210" width="96" height="68" rx="8" fill="{ACCENT}" fill-opacity="0.12" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(656, 238, "COMPARE", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(656, 256, "(AND Gate)", size=9.2, fill=INK, anchor="middle"),

        f'  <line x1="704" y1="244" x2="728" y2="244" stroke="{TEAL}" stroke-width="2" marker-end="url(#e8d35-arr-teal)"/>',

        # Output grid
        text(794, 184, "Display Output", size=10.2, weight="700", fill=TEAL, anchor="middle"),
        mini_grid(730, 196, 32, {
            (0, 2): (f"{TEAL}", TEAL),       # ONLY real ship Pos A
        }),
        text(794, 308, "ONLY Real Ship (A)", size=9.5, weight="700", fill=TEAL, anchor="middle"),
        text(794, 324, "Fluctuating sea return", size=8.6, fill=MUTED, anchor="middle"),
        text(794, 337, "eliminated! (8-35D4, D5)", size=8.6, fill=MUTED, anchor="middle"),
        text(794, 358, "2 cells required (8-35D6)", size=8.5, weight="700", fill=ACCENT, anchor="middle", mono=True),
    ]
    return svg_doc(
        w, h,
        "Digitized RADAR Display Memory and Dual-Memory Sea-Clutter Correlation",
        "Diagram showing 360° digitized into 4,096 azimuth segments stored in DRAM requiring refresh, plus a 2-sweep dual-memory AND gate that keeps real ships and rejects random wave clutter.",
        "\n".join(parts),
        marker_prefix="e8d35",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
