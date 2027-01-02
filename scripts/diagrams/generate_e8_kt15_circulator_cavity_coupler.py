"""Generate SVG diagram for Element 8 Key Topic 15: Ferrite Circulator, Cavity E/H Fields, & Directional Coupler."""

import math
from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt15/circulator-cavity-and-coupler.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 440
    cx, cy = 230, 248
    parts = [
        text(28, 34, "Ferrite Circulator, Circular Cavity & Directional Coupler", size=17, weight="700"),
        text(28, 54, "Non-reciprocal phase shifter duplexer, cylindrical cavity E/H fields, and −30 dB power sampling (8-15B1–8-15B6)", size=11.1, fill=MUTED),

        # Left Panel: 3-Port Ferrite Circulator
        panel(24, 72, 412, 344, "3-Port Ferrite Circulator Duplexer", "8-15B1, B3, B4, B6 • Replaces TR cell; 1 antenna for TX & RX"),

        # 3 waveguide arms radiating at -90 (top), 30 (bottom-right), 150 (bottom-left)
        f'  <rect x="{cx - 20}" y="{cy - 118}" width="40" height="72" rx="4" fill="{CORE}" fill-opacity="0.35" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
        text(cx, cy - 125, "Port 2: Antenna (TX/RX)", size=10, weight="700", fill=TEAL, anchor="middle"),

        f'  <line x1="{cx - 40}" y1="{cy + 23}" x2="{cx - 102}" y2="{cy + 58}" stroke="{CORE_STROKE}" stroke-width="26" stroke-linecap="butt" opacity="0.28"/>',
        f'  <line x1="{cx + 40}" y1="{cy + 23}" x2="{cx + 102}" y2="{cy + 58}" stroke="{CORE_STROKE}" stroke-width="26" stroke-linecap="butt" opacity="0.28"/>',

        f'  <rect x="44" y="294" width="110" height="44" rx="6" fill="{SURFACE}" stroke="{RED}" stroke-width="1.7"/>',
        text(99, 313, "Port 1: TX", size=10.2, weight="700", fill=RED, anchor="middle"),
        text(99, 327, "Magnetron", size=9.2, fill=MUTED, anchor="middle"),

        f'  <rect x="306" y="294" width="110" height="44" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.7"/>',
        text(361, 313, "Port 3: RX", size=10.2, weight="700", fill=TEAL, anchor="middle"),
        text(361, 327, "Receiver Mixer", size=9.2, fill=MUTED, anchor="middle"),

        # Central ferrite cylinder
        f'  <circle cx="{cx}" cy="{cy}" r="50" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2.2"/>',
        f'  <circle cx="{cx}" cy="{cy}" r="27" fill="{ACCENT}" fill-opacity="0.16" stroke="{ACCENT}" stroke-width="1.7"/>',
        text(cx, cy - 3, "Ferrite", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(cx, cy + 10, "Core", size=9.5, weight="600", fill=ACCENT, anchor="middle"),

        # Clockwise circulation arrows (1->2->3->1 forward; reverse 1->3, 2->1, 3->2 isolated)
        f'  <path d="M {cx - 38} {cy - 8} A 39 39 0 0 1 {cx - 8} {cy - 38}" fill="none" stroke="{RED}" stroke-width="2.2" marker-end="url(#e8k15-arr-red)"/>',
        f'  <path d="M {cx + 8} {cy - 38} A 39 39 0 0 1 {cx + 38} {cy - 8}" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e8k15-arr-teal)"/>',
        f'  <path d="M {cx + 22} {cy + 32} A 39 39 0 0 1 {cx - 22} {cy + 32}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="3,2"/>',
        text(cx, cy + 54, "3→1 (1→3 isolated)", size=8.4, fill=MUTED, anchor="middle"),

        # Summary note inside left panel
        f'  <rect x="44" y="352" width="372" height="50" rx="6" fill="{ACCENT}" fill-opacity="0.07" stroke="{ACCENT}" stroke-width="1.2"/>',
        text(230, 372, "Ferrite material acts as a non-reciprocal PHASE SHIFTER (8-15B1)", size=9.8, weight="700", fill=ACCENT, anchor="middle"),
        text(230, 389, "Used in duplexer (8-15B3)  •  Replaces TR cell (8-15B4)  •  1 antenna TX/RX (8-15B6)", size=9.1, fill=INK, anchor="middle"),

        # Top-Right Panel: Circular Resonant Cavity
        panel(452, 72, 404, 174, "Circular Resonant Cavity — TM010 (8-15B2)", "E-lines are perpendicular to the flat circular end walls"),

        # Cylinder cutaway
        f'  <ellipse cx="566" cy="144" rx="56" ry="14" fill="{CORE}" fill-opacity="0.35" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
        f'  <line x1="510" y1="144" x2="510" y2="210" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
        f'  <line x1="622" y1="144" x2="622" y2="210" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
        f'  <path d="M 510 210 A 56 14 0 0 0 622 210" fill="{CORE}" fill-opacity="0.18" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
        f'  <path d="M 510 210 A 56 14 0 0 1 622 210" fill="none" stroke="{CORE_STROKE}" stroke-width="1.1" stroke-dasharray="3,3"/>',

        # Vertical E-field lines perpendicular to end walls
        f'  <line x1="540" y1="154" x2="540" y2="206" stroke="{RED}" stroke-width="1.9" marker-end="url(#e8k15-arr-red)"/>',
        f'  <line x1="566" y1="156" x2="566" y2="208" stroke="{RED}" stroke-width="1.9" marker-end="url(#e8k15-arr-red)"/>',
        f'  <line x1="592" y1="154" x2="592" y2="206" stroke="{RED}" stroke-width="1.9" marker-end="url(#e8k15-arr-red)"/>',

        # Horizontal concentric H-field loop
        f'  <ellipse cx="566" cy="180" rx="44" ry="9" fill="none" stroke="{TEAL}" stroke-width="1.7" stroke-dasharray="4,2"/>',

        # Right-side legend
        text(648, 158, "E-Lines (solid red)", size=10.2, weight="700", fill=RED),
        text(648, 172, "Perpendicular (90°) to", size=9.4, fill=INK),
        text(648, 185, "flat end walls (8-15B2)", size=9.4, fill=INK),
        text(648, 206, "H-Lines (dashed teal)", size=10.2, weight="700", fill=TEAL),
        text(648, 220, "Concentric circles parallel", size=9.4, fill=MUTED),
        text(648, 233, "to the flat end walls", size=9.4, fill=MUTED),

        # Bottom-Right Panel: -30 dB Directional Coupler
        panel(452, 260, 404, 156, "−30 dB Directional Coupler Math (8-15B5)", "−30 dB attenuation = exact 1,000 : 1 power ratio"),

        # Main waveguide bar
        f'  <rect x="478" y="324" width="228" height="32" rx="4" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-width="1.8"/>',
        f'  <line x1="490" y1="340" x2="692" y2="340" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8k15-arr-accent)"/>',
        text(592, 318, "Main Line Power: 100 W", size=10.8, weight="700", fill=ACCENT, anchor="middle"),

        # Coupled side port dropping down
        f'  <line x1="592" y1="356" x2="592" y2="386" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e8k15-arr-amber)"/>',
        text(602, 375, "−30 dB (÷ 1,000)", size=9.3, weight="700", fill=AMBER),

        f'  <rect x="478" y="388" width="228" height="22" rx="4" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.4"/>',
        text(592, 403, "Test Port Meter: 100 mW (0.1 W)", size=9.8, weight="700", fill=INK, anchor="middle"),

        # Math callout card
        f'  <rect x="720" y="318" width="120" height="86" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(780, 340, "Worked Check", size=9.6, weight="700", fill=TEAL, anchor="middle"),
        text(780, 358, "100 mW = 0.1 W", size=9.3, fill=INK, anchor="middle"),
        text(780, 375, "0.1 × 1,000", size=9.5, weight="600", fill=ACCENT, anchor="middle"),
        text(780, 394, "= 100 Watts", size=11, weight="700", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Ferrite Circulator, Circular Cavity, and Directional Coupler",
        "Three-panel microwave diagram showing a 3-port ferrite circulator duplexer, E and H field geometry inside a cylindrical cavity, and a minus 30 dB directional coupler measuring 100 milliwatts to indicate 100 watts line power.",
        "\n".join(parts),
        marker_prefix="e8k15",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
