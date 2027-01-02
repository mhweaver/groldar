"""Generate SVG diagram for Element 3 Key Topic 63: Antenna Theory Fundamentals."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt63" / "antenna-theory-fundamentals.svg"


def build() -> str:
    w, h = 920, 440
    parts = [
        text(24, 34, "Antenna Theory Essentials: Matching, Bandwidth, Traps & Isolators", size=17, weight="700"),
        text(24, 54, "Radiation resistance, SWR bandwidth, multiband trap dipoles, and one-way RF isolators (3-63J1–3-63J6).", size=12, fill=MUTED),

        # Top-Left: Radiation Resistance
        panel(24, 72, 428, 170, "1. Radiation Resistance (3-63J2, J5)", "Virtual resistance representing radiated RF power"),
        # Dipole symbol
        f'  <line x1="66" y1="146" x2="112" y2="146" stroke="{ACCENT}" stroke-width="3" stroke-linecap="round"/>',
        f'  <line x1="126" y1="146" x2="172" y2="146" stroke="{ACCENT}" stroke-width="3" stroke-linecap="round"/>',
        f'  <circle cx="119" cy="146" r="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <line x1="115" y1="149" x2="115" y2="174" stroke="{INK}" stroke-width="1.6"/>',
        f'  <line x1="123" y1="149" x2="123" y2="174" stroke="{INK}" stroke-width="1.6"/>',
        text(119, 190, "λ/2 Dipole", size=10.5, fill=MUTED, anchor="middle"),
        # Equals sign
        text(196, 152, "≈", size=20, weight="700", fill=INK, anchor="middle"),
        # Resistor equivalent
        f'  <polyline points="222,146 244,146 250,136 262,156 274,136 286,156 298,136 304,146 326,146" fill="none" stroke="{TEAL}" stroke-width="2.4" stroke-linejoin="round"/>',
        text(274, 172, "R_rad", size=12, weight="700", fill=TEAL, anchor="middle", mono=True),
        # RF wave arrows
        f'  <path d="M 336 138 Q 348 128 360 138 T 384 138" fill="none" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e3k63-arr-amber)"/>',
        f'  <path d="M 336 154 Q 348 144 360 154 T 384 154" fill="none" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e3k63-arr-amber)"/>',
        text(404, 150, "RF", size=11, weight="700", fill=AMBER),
        f'  <rect x="44" y="200" width="388" height="30" rx="5" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
        text(238, 219, "Match feedline Z to R_rad for maximum power transfer", size=10.5, weight="600", fill=INK, anchor="middle"),

        # Top-Right: Antenna Bandwidth & SWR
        panel(468, 72, 428, 170, "2. Bandwidth & SWR Curve (3-63J1, J6)", "Frequency range of acceptable performance (low SWR)"),
        # Axes
        f'  <line x1="506" y1="200" x2="868" y2="200" stroke="{MUTED}" stroke-width="1.2"/>',
        f'  <line x1="506" y1="124" x2="506" y2="200" stroke="{MUTED}" stroke-width="1.2"/>',
        text(499, 134, "Hi", size=9.5, fill=MUTED, anchor="end"),
        text(499, 198, "1:1", size=9.5, fill=MUTED, anchor="end", mono=True),
        # 2:1 dashed line
        f'  <line x1="506" y1="160" x2="868" y2="160" stroke="{AMBER}" stroke-width="1.3" stroke-dasharray="5,4"/>',
        text(864, 154, "SWR 2:1", size=9.5, weight="600", fill=AMBER, anchor="end"),
        # U curve
        f'  <path d="M 538 126 Q 686 254 834 126" fill="none" stroke="{ACCENT}" stroke-width="2.5"/>',
        # f_r marker
        f'  <circle cx="686" cy="190" r="3.5" fill="{TEAL}"/>',
        text(686, 215, "f_r (Resonant)", size=10, weight="600", fill=TEAL, anchor="middle"),
        # BW arrow
        f'  <line x1="598" y1="170" x2="774" y2="170" stroke="{TEAL}" stroke-width="1.6" marker-start="url(#e3k63-arr-teal)" marker-end="url(#e3k63-arr-teal)"/>',
        text(686, 165, "Bandwidth", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        text(686, 231, "Detuned antenna coupler → High SWR (3-63J1)", size=10.5, weight="600", fill=RED, anchor="middle"),

        # Bottom-Left: Trap Multiband Antenna
        panel(24, 258, 428, 160, "3. Trap Antenna (3-63J4)", "Parallel LC traps enable multiband operation"),
        # Center feed
        f'  <line x1="238" y1="322" x2="238" y2="352" stroke="{INK}" stroke-width="1.8"/>',
        f'  <circle cx="238" cy="322" r="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        # Inner legs
        f'  <line x1="158" y1="322" x2="234" y2="322" stroke="{ACCENT}" stroke-width="3"/>',
        f'  <line x1="242" y1="322" x2="318" y2="322" stroke="{ACCENT}" stroke-width="3"/>',
        # Traps
        f'  <rect x="122" y="308" width="36" height="28" rx="4" fill="{BG}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(140, 326, "LC", size=10.5, weight="700", fill=AMBER, anchor="middle", mono=True),
        f'  <rect x="318" y="308" width="36" height="28" rx="4" fill="{BG}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(336, 326, "LC", size=10.5, weight="700", fill=AMBER, anchor="middle", mono=True),
        # Outer legs
        f'  <line x1="56" y1="322" x2="122" y2="322" stroke="{TEAL}" stroke-width="3"/>',
        f'  <line x1="354" y1="322" x2="420" y2="322" stroke="{TEAL}" stroke-width="3"/>',
        # Brackets & labels
        text(238, 304, "High Band (Trap = High Z, isolates outer ends)", size=9.8, weight="600", fill=ACCENT, anchor="middle"),
        f'  <line x1="56" y1="366" x2="420" y2="366" stroke="{TEAL}" stroke-width="1.5" marker-start="url(#e3k63-arr-teal)" marker-end="url(#e3k63-arr-teal)"/>',
        text(238, 384, "Low Band (Trap passes RF → full span radiates)", size=10, weight="600", fill=TEAL, anchor="middle"),
        text(238, 404, "Single feedline, multiple resonant bands", size=10.2, fill=MUTED, anchor="middle"),

        # Bottom-Right: RF Isolator
        panel(468, 258, 428, 160, "4. One-Way RF Isolator (3-63J3)", "Passes forward energy; absorbs reflected energy"),
        # TX & Antenna boxes
        f'  <rect x="490" y="320" width="76" height="38" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(528, 343, "TX", size=11.5, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="798" y="320" width="76" height="38" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(836, 343, "Antenna", size=11, weight="700", fill=TEAL, anchor="middle"),
        # Circulator ring
        f'  <circle cx="682" cy="336" r="30" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <path d="M 669 326 A 16 16 0 0 1 695 326" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e3k63-arr-teal)"/>',
        text(682, 341, "1→2", size=9.8, weight="700", fill=INK, anchor="middle", mono=True),
        # Forward arrows
        f'  <line x1="566" y1="336" x2="648" y2="336" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k63-arr-teal)"/>',
        f'  <line x1="712" y1="336" x2="794" y2="336" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k63-arr-teal)"/>',
        text(607, 326, "Forward", size=9.8, weight="700", fill=TEAL, anchor="middle"),
        text(753, 326, "Pass", size=9.8, weight="700", fill=TEAL, anchor="middle"),
        # Reflected arrow down to dummy load
        f'  <line x1="682" y1="366" x2="682" y2="386" stroke="{RED}" stroke-width="2" marker-end="url(#e3k63-arr-red)"/>',
        f'  <rect x="614" y="388" width="136" height="22" rx="4" fill="{BG}" stroke="{RED}" stroke-width="1.4"/>',
        text(682, 403, "50 Ω Absorbing Load", size=9.8, weight="700", fill=RED, anchor="middle"),
        text(792, 384, "Reverse reflected", size=9.4, fill=RED, anchor="middle"),
        text(792, 396, "RF absorbed as heat", size=9.4, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Antenna Theory Essentials: Matching, Bandwidth, Traps and Isolators",
        "2x2 diagram showing radiation resistance matching, SWR bandwidth curve, multiband trap dipole, and one-way RF isolator.",
        "\n".join(parts),
        marker_prefix="e3k63",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
