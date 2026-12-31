"""Generate SVG diagram for Element 3 Key Topic 55: SSB Transmitters & PEP Math."""

import math
from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt55" / "ssb-pep-and-scope-measurement.svg"


def build() -> str:
    w, h = 920, 440
    parts = [
        text(24, 34, "SSB Transmitter Architecture, Voice PEP Ratio & 50 Ω Dummy Load Math", size=17, weight="700"),
        text(24, 54, "Cancel the carrier, filter one sideband, and amplify linearly to avoid distortion (3-55G1–3-55G6).", size=12, fill=MUTED),

        # Top-Left: SSB Signal Flow
        panel(24, 72, 430, 212, "1. SSB Signal Flow (3-55G1, G2)", "Carrier suppression + sideband filtering + linear PA"),

        f'  <rect x="46" y="132" width="112" height="62" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(102, 155, "Balanced", size=11.5, weight="700", fill=ACCENT, anchor="middle"),
        text(102, 171, "Modulator", size=11.5, weight="700", fill=ACCENT, anchor="middle"),
        text(102, 187, "CANCEL carrier", size=9.5, fill=MUTED, anchor="middle"),

        f'  <line x1="158" y1="163" x2="179" y2="163" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k55-arr-accent)"/>',

        f'  <rect x="183" y="132" width="112" height="62" rx="7" fill="{BG}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(239, 155, "Sideband", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(239, 171, "Filter", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(239, 187, "FILTER 1 SB", size=9.5, fill=MUTED, anchor="middle"),

        f'  <line x1="295" y1="163" x2="316" y2="163" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k55-arr-teal)"/>',

        f'  <rect x="320" y="132" width="112" height="62" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(376, 155, "Linear PA", size=12, weight="700", fill=AMBER, anchor="middle"),
        text(376, 171, "(Class A/AB)", size=10.5, fill=INK, anchor="middle"),
        text(376, 187, "Low distortion", size=9.5, fill=MUTED, anchor="middle"),

        f'  <rect x="46" y="216" width="386" height="46" rx="6" fill="{BG}" stroke="{RED}" stroke-width="1.3"/>',
        text(239, 236, "WARNING: Non-Linear Amp (Class C) → DISTORTION!", size=11, weight="700", fill=RED, anchor="middle"),
        text(239, 253, "Destroys voice envelope and splatters adjacent channels (3-55G1)", size=10, fill=MUTED, anchor="middle"),

        # Top-Right: Voice PEP vs Average Power
        panel(470, 72, 426, 212, "2. Voice PEP vs. Average Power (3-55G3, G4)", "Speech peaks soar above average power"),
        f'  <rect x="490" y="124" width="386" height="114" rx="6" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
    ]

    # Voice envelope waveform
    base_y = 181
    top_pts = []
    bot_pts = []
    for i in range(120):
        u = i / 119
        px = 500 + 366 * u
        env = 10 + 34 * (math.sin(math.pi * u * 3) ** 2) * (0.4 + 0.6 * abs(math.sin(math.pi * u * 7)))
        top_pts.append(f"{px:.1f},{base_y - env:.1f}")
        bot_pts.append(f"{px:.1f},{base_y + env:.1f}")
    poly = " ".join(top_pts + list(reversed(bot_pts)))
    parts.extend([
        f'  <polygon points="{poly}" fill="{TEAL}" fill-opacity="0.22" stroke="{TEAL}" stroke-width="1.5"/>',
        # Peak line
        f'  <line x1="500" y1="138" x2="866" y2="138" stroke="{RED}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        text(862, 134, "PEP", size=9.5, weight="700", fill=RED, anchor="end"),
        # Average line
        f'  <line x1="500" y1="163" x2="866" y2="163" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="5,3"/>',
        text(504, 159, "Avg Power", size=9.5, weight="700", fill=AMBER),
        text(683, 258, "Normal Voice PEP : Avg ≈ 2.5 : 1", size=12, weight="700", fill=ACCENT, anchor="middle"),
        text(683, 274, "Ratio determined by speech characteristics (3-55G3, G4)", size=10, fill=MUTED, anchor="middle"),

        # Bottom banner: 50 Ohm Dummy Load Bench Math
        panel(24, 300, 872, 122, "3. 50 Ω Dummy Load Bench Power Calculations", "Converting oscilloscope peak-to-peak voltage and RMS voltage to RF power"),

        f'  <rect x="44" y="350" width="406" height="56" rx="7" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(247, 371, "Scope-to-PEP (3-55G5):  200 V_pp across 50 Ω", size=11.5, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(247, 394, "PEP = V_pp² / (8·R) = 40,000 / 400 = 100 W", size=12, weight="700", fill=INK, anchor="middle", mono=True),

        f'  <rect x="470" y="350" width="406" height="56" rx="7" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(673, 371, "Power-to-RMS (3-55G6):  1,200 W into 50 Ω", size=11.5, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(673, 394, "E_RMS = √(P × R) = √(60,000) ≈ 245 V", size=12, weight="700", fill=INK, anchor="middle", mono=True),
    ])

    return svg_doc(
        w, h,
        "SSB Transmitter Architecture and PEP Power Calculations",
        "Diagram showing SSB cancel-carrier and filter-sideband signal flow, 2.5:1 voice PEP-to-average ratio, and 50 ohm dummy load math.",
        "\n".join(parts),
        marker_prefix="e3k55",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
