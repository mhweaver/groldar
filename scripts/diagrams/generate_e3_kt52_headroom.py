"""Generate SVG diagram for Element 3 Key Topic 52: Class A Headroom & Class AB Efficiency."""

import math
from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt52" / "class-ab-b-c-and-headroom.svg"


def build() -> str:
    w, h = 920, 440
    parts = [
        text(24, 34, "Class A Peak-Voltage Headroom & Class AB 50% Efficiency Power Budget", size=17, weight="700"),
        text(24, 54, "Peak voltage governs Class A clipping limits; Class AB finals convert roughly half of DC input into RF output.", size=12, fill=MUTED),

        # Left panel: Class A headroom
        panel(24, 72, 434, 290, "1. Class A Linear Window (3-52G2)", "Peak voltage (+Vp / −Vp) evaluates signal-handling headroom"),
        f'  <rect x="44" y="128" width="394" height="196" rx="6" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
        # Saturation and cutoff lines
        f'  <line x1="56" y1="154" x2="426" y2="154" stroke="{RED}" stroke-width="2" stroke-dasharray="6,3"/>',
        text(62, 146, "Saturation Limit (+Vp max)", size=10.5, weight="700", fill=RED),
        f'  <line x1="56" y1="296" x2="426" y2="296" stroke="{RED}" stroke-width="2" stroke-dasharray="6,3"/>',
        text(62, 312, "Cutoff Limit (−Vp max)", size=10.5, weight="700", fill=RED),
        # Center Q-point line
        f'  <line x1="56" y1="225" x2="426" y2="225" stroke="{MUTED}" stroke-width="1" stroke-dasharray="3,3"/>',
        text(422, 220, "Q-Point", size=9.5, fill=MUTED, anchor="end"),
    ]

    # Sine wave inside window
    pts = []
    for i in range(100):
        t = 4 * math.pi * i / 99
        px = 70 + 300 * (i / 99)
        py = 225 - 64 * math.sin(t)
        pts.append(f"{px:.1f},{py:.1f}")
    parts.append(f'  <polyline points="{" ".join(pts)}" fill="none" stroke="{TEAL}" stroke-width="2.5"/>')

    # Peak voltage vertical arrow
    parts.extend([
        f'  <line x1="382" y1="161" x2="382" y2="225" stroke="{ACCENT}" stroke-width="2" marker-start="url(#e3k52-arr-accent)" marker-end="url(#e3k52-arr-accent)"/>',
        text(390, 198, "+Vp", size=11, weight="700", fill=ACCENT, mono=True),
        f'  <line x1="382" y1="225" x2="382" y2="289" stroke="{ACCENT}" stroke-width="2" marker-start="url(#e3k52-arr-accent)" marker-end="url(#e3k52-arr-accent)"/>',
        text(390, 260, "−Vp", size=11, weight="700", fill=ACCENT, mono=True),
        text(241, 344, "Peak voltage touching either red rail → clipping distortion", size=11, fill=MUTED, anchor="middle"),

        # Right panel: Class AB 50% efficiency power flow
        panel(474, 72, 422, 290, "2. Class AB 50% Efficiency Power Budget (3-52G4)", "Typical RF power balance for a linear SSB final stage"),

        # DC Input box
        f'  <rect x="498" y="176" width="112" height="72" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(554, 200, "DC Power In", size=11.5, weight="700", fill=ACCENT, anchor="middle"),
        text(554, 222, "1,000 W", size=16, weight="700", fill=INK, anchor="middle", mono=True),
        text(554, 239, "from supply", size=10, fill=MUTED, anchor="middle"),

        # Arrow to PA
        f'  <line x1="610" y1="212" x2="638" y2="212" stroke="{ACCENT}" stroke-width="2.4" marker-end="url(#e3k52-arr-accent)"/>',

        # PA box
        f'  <rect x="642" y="164" width="108" height="96" rx="7" fill="{BG}" stroke="{INK}" stroke-width="1.6"/>',
        text(696, 198, "Class AB", size=13, weight="700", fill=INK, anchor="middle"),
        text(696, 217, "RF PA", size=12, weight="700", fill=INK, anchor="middle"),
        text(696, 238, "η ≈ 50%", size=12, weight="700", fill=TEAL, anchor="middle", mono=True),

        # Split arrows: RF out (top) and Heat (bottom)
        f'  <path d="M 750 192 C 770 192, 770 162, 788 162" fill="none" stroke="{TEAL}" stroke-width="2.4" marker-end="url(#e3k52-arr-teal)"/>',
        f'  <path d="M 750 232 C 770 232, 770 264, 788 264" fill="none" stroke="{RED}" stroke-width="2.4" marker-end="url(#e3k52-arr-red)"/>',

        # RF Out box
        f'  <rect x="792" y="128" width="90" height="68" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(837, 150, "RF Output", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(837, 171, "500 W", size=14.5, weight="700", fill=INK, anchor="middle", mono=True),
        text(837, 187, "to antenna", size=9.5, fill=MUTED, anchor="middle"),

        # Heat box
        f'  <rect x="792" y="230" width="90" height="68" rx="7" fill="{SURFACE}" stroke="{RED}" stroke-width="1.8"/>',
        text(837, 252, "Waste Heat", size=11, weight="700", fill=RED, anchor="middle"),
        text(837, 273, "500 W", size=14.5, weight="700", fill=INK, anchor="middle", mono=True),
        text(837, 289, "to heatsink", size=9.5, fill=MUTED, anchor="middle"),

        text(685, 344, "P_RF = η × P_DC = 0.50 × 1,000 W = 500 W PEP", size=11.5, weight="600", fill=ACCENT, anchor="middle", mono=True),

        # Bottom conduction angle strip
        f'  <rect x="24" y="378" width="872" height="44" rx="7" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        text(175, 405, "Class AB: >180° & <360° (3-52G5)", size=12, weight="700", fill=ACCENT, anchor="middle"),
        f'  <line x1="330" y1="388" x2="330" y2="412" stroke="{GRID}" stroke-width="1.4"/>',
        text(470, 405, "Class B: Exactly 180° (3-52G1, G6)", size=12, weight="700", fill=AMBER, anchor="middle"),
        f'  <line x1="610" y1="388" x2="610" y2="412" stroke="{GRID}" stroke-width="1.4"/>',
        text(750, 405, "Class C: <180° (3-52G3)", size=12, weight="700", fill=RED, anchor="middle"),
    ])

    return svg_doc(
        w, h,
        "Class A Peak-Voltage Headroom and Class AB Efficiency Budget",
        "Class A clipping window governed by peak voltage, Class AB 50% efficiency power budget, and Class AB/B/C conduction angles.",
        "\n".join(parts),
        marker_prefix="e3k52",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
