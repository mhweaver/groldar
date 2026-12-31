"""Generate SVG diagram for Element 8 Key Topic 34: EBL, Azimuth & True Bearing."""

import math
from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt34/ebl-gyro-and-north-up-display.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 410
    cx, cy, r = 278, 240, 126

    # Heading flasher at 055°
    ang_hdg = math.radians(55 - 90)
    hx, hy = cx + r * math.cos(ang_hdg), cy + r * math.sin(ang_hdg)

    # EBL to target at 130°
    ang_ebl = math.radians(130 - 90)
    ex, ey = cx + r * math.cos(ang_ebl), cy + r * math.sin(ang_ebl)
    tx, ty = cx + 82 * math.cos(ang_ebl), cy + 82 * math.sin(ang_ebl)

    ticks = []
    for deg in range(0, 360, 15):
        rad = math.radians(deg - 90)
        inner = r - (10 if deg % 30 == 0 else 5)
        x1, y1 = cx + inner * math.cos(rad), cy + inner * math.sin(rad)
        x2, y2 = cx + r * math.cos(rad), cy + r * math.sin(rad)
        sw = "1.6" if deg % 90 == 0 else "1.0"
        col = ACCENT if deg == 0 else GRID
        ticks.append(f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"/>')

    parts = [
        text(28, 34, "Bridge Azimuth: North-Up Display, Heading Flasher & EBL", size=17, weight="700"),
        text(28, 54, "True Bearing puts True North at top (000°), stabilized by ship's gyrocompass heading with Electronic Bearing Line (8-34D1–D6)", size=10.3, fill=MUTED),

        # Left panel: Compass Rose PPI
        panel(24, 72, 514, 314, "North-Up (True Bearing) PPI Compass Rose", "True North locked at top of screen (000°) (8-34D5, D6)"),
        f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <circle cx="{cx}" cy="{cy}" r="{r * 0.66:.1f}" fill="none" stroke="{GRID}" stroke-width="1"/>',
        f'  <circle cx="{cx}" cy="{cy}" r="{r * 0.33:.1f}" fill="none" stroke="{GRID}" stroke-width="1"/>',
        "\n".join(ticks),

        # Cardinal labels
        text(cx, cy - r - 8, "000° (TRUE NORTH)", size=10.0, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(cx + r + 10, cy + 4, "090°", size=9.2, fill=MUTED, mono=True),
        text(cx, cy + r + 16, "180°", size=9.2, fill=MUTED, anchor="middle", mono=True),
        text(cx - r - 10, cy + 4, "270°", size=9.2, fill=MUTED, anchor="end", mono=True),

        # Heading Flasher (solid accent)
        f'  <line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{ACCENT}" stroke-width="2.6"/>',
        text(hx + 8, hy - 4, "055° Heading", size=9.2, weight="700", fill=ACCENT),
        text(hx + 8, hy + 8, "Flasher", size=9.0, fill=INK),

        # EBL (dashed teal)
        f'  <line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{TEAL}" stroke-width="2.4" stroke-dasharray="6,4"/>',
        f'  <circle cx="{tx:.1f}" cy="{ty:.1f}" r="5.5" fill="{TEAL}"/>',
        text(ex + 8, ey + 2, "130° EBL", size=9.2, weight="700", fill=TEAL),
        text(ex + 8, ey + 14, "Target Ship", size=8.8, fill=INK),

        # Own ship center
        f'  <circle cx="{cx}" cy="{cy}" r="5" fill="{AMBER}" stroke="{SURFACE}" stroke-width="1.5"/>',
        text(cx - 8, cy + 16, "Own Ship", size=8.6, weight="700", fill=AMBER, anchor="end"),

        # Right panel: Gyro input & key definitions
        panel(554, 72, 302, 314, "Azimuth Inputs & Exam Rules", "How the bridge unit calculates bearings"),

        f'  <rect x="574" y="132" width="262" height="68" rx="7" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.6"/>',
        text(705, 154, "Ship's Gyrocompass Input", size=11.0, weight="700", fill=AMBER, anchor="middle"),
        text(705, 172, "Supplies vessel's own heading", size=9.4, fill=INK, anchor="middle"),
        text(705, 187, "Required for azimuth & stabilization (8-34D3, D4)", size=8.6, fill=MUTED, anchor="middle"),

        f'  <line x1="574" y1="166" x2="540" y2="166" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e8d34-arr-amber)"/>',

        f'  <rect x="574" y="214" width="262" height="68" rx="7" fill="{ACCENT}" fill-opacity="0.09" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(705, 236, "Heading Flasher (True Bearing)", size=10.6, weight="700", fill=ACCENT, anchor="middle"),
        text(705, 254, "Shows vessel's own course relative to", size=9.2, fill=INK, anchor="middle"),
        text(705, 269, "True North at top of screen (8-34D5, D6)", size=8.8, fill=MUTED, anchor="middle"),

        f'  <rect x="574" y="296" width="262" height="68" rx="7" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.6"/>',
        text(705, 318, "Electronic Bearing Line (EBL)", size=10.6, weight="700", fill=TEAL, anchor="middle"),
        text(705, 336, "Line from own vessel to specific target", size=9.2, fill=INK, anchor="middle"),
        text(705, 351, "Measures target bearing (8-34D1, D2)", size=8.8, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Bridge Azimuth Presentation: North-Up Display, Heading Flasher, and EBL",
        "Compass rose diagram showing True North at 000°, ship's heading flasher at 055° driven by gyrocompass, and dashed EBL intersecting a target at 130°.",
        "\n".join(parts),
        marker_prefix="e8d34",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
