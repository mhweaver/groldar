"""Generate SVG diagram for Element 8 Key Topic 29: Displays (CRT, Raster-Scan, LCD)."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt29/crt-aquadag-raster-and-lcd.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 410
    parts = [
        text(28, 34, "Marine RADAR Displays: Classic CRT, Raster Scan & Modern LCD", size=17, weight="700"),
        text(28, 54, "Anode voltage & aquadag coating (8-29D2, D3), clocked raster scan (8-29D5, D6), and >200 PPI LCD alignment (8-29D1, D4)", size=10.5, fill=MUTED),

        # Panel 1: Classic CRT
        panel(24, 72, 274, 314, "1. Classic CRT (8-29D2, D3)", "High-voltage glass funnel & aquadag"),
        # CRT outline
        f'  <path d="M 62 214 L 116 214 L 194 162 L 222 162 L 222 266 L 194 266 L 116 232 L 62 232 Z" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="2"/>',
        # Electron gun
        f'  <rect x="66" y="217" width="38" height="12" rx="2" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="1"/>',
        # Beam
        f'  <line x1="104" y1="223" x2="218" y2="196" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="4,2"/>',
        # Aquadag inner coating
        f'  <path d="M 122 212 L 192 167 L 210 167" fill="none" stroke="{AMBER}" stroke-width="4.5" stroke-linecap="round"/>',
        f'  <path d="M 122 234 L 192 261 L 210 261" fill="none" stroke="{AMBER}" stroke-width="4.5" stroke-linecap="round"/>',
        # Anode badge
        f'  <rect x="44" y="130" width="234" height="24" rx="5" fill="{AMBER}" fill-opacity="0.14" stroke="{AMBER}" stroke-width="1.2"/>',
        text(161, 146, "Anode Voltage: 10–50 kV (8-29D2)", size=10.2, weight="700", fill=AMBER, anchor="middle", mono=True),
        # Phosphor screen
        f'  <line x1="222" y1="164" x2="222" y2="264" stroke="{TEAL}" stroke-width="4"/>',
        text(230, 214, "Phosphor", size=8.5, fill=TEAL, weight="600"),
        text(230, 226, "Screen", size=8.5, fill=TEAL, weight="600"),
        # Aquadag label & checkmarks
        text(161, 288, "Aquadag Inner Coating (8-29D3)", size=10.2, weight="700", fill=INK, anchor="middle"),
        f'  <rect x="40" y="298" width="242" height="72" rx="6" fill="{ACCENT}" fill-opacity="0.06" stroke="{GRID}" stroke-width="1"/>',
        text(54, 317, "✓ Electrostatic shield", size=9.6, fill=TEAL, weight="600"),
        text(54, 336, "✓ 2nd anode (accelerating)", size=9.6, fill=TEAL, weight="600"),
        text(54, 355, "✓ Collects secondary emissions", size=9.6, fill=TEAL, weight="600"),

        # Panel 2: Raster-Scan Display
        panel(313, 72, 274, 314, "2. Raster-Scan (8-29D5, D6)", "Orthogonal horizontal & vertical sweep"),
        # Screen box
        f'  <rect x="348" y="138" width="204" height="132" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        # Zigzag scan lines
        f'  <polyline points="360,154 540,154 360,174 540,174 360,194 540,194 360,214 540,214 360,234 540,234 360,254 540,254" fill="none" stroke="{ACCENT}" stroke-width="1.8" stroke-linecap="round"/>',
        # Arrow showing right
        f'  <line x1="364" y1="148" x2="536" y2="148" stroke="{TEAL}" stroke-width="1.5" marker-end="url(#e8d29-arr-teal)"/>',
        # Arrow showing down
        f'  <line x1="336" y1="150" x2="336" y2="258" stroke="{AMBER}" stroke-width="1.5" marker-end="url(#e8d29-arr-amber)"/>',
        text(330, 206, "V", size=9.5, weight="700", fill=AMBER, anchor="end"),
        text(450, 286, "Scanned Horizontally & Vertically (8-29D5)", size=9.2, weight="700", fill=INK, anchor="middle"),
        # Bottom badges
        f'  <rect x="331" y="298" width="238" height="32" rx="6" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.2"/>',
        text(450, 318, "Controlled by Clock Pulses (8-29D6)", size=9.8, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="331" y="338" width="238" height="32" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.2"/>',
        text(450, 358, "Requires Digital Address Bus (8-29D6)", size=9.8, weight="700", fill=TEAL, anchor="middle"),

        # Panel 3: Modern LCD
        panel(602, 72, 274, 314, "3. Modern LCD (8-29D1, D4)", "Liquid-crystal pixel cell & resolution"),
        # LCD stack cross-section
        f'  <rect x="636" y="138" width="16" height="122" rx="2" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="1.2"/>',
        f'  <rect x="656" y="138" width="166" height="122" rx="2" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="1.5"/>',
        f'  <rect x="826" y="138" width="16" height="122" rx="2" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="1.2"/>',
        text(644, 130, "Pol.", size=8.5, fill=MUTED, anchor="middle"),
        text(834, 130, "Pol.", size=8.5, fill=MUTED, anchor="middle"),
        text(739, 130, "Liquid Crystal Layer", size=9.2, weight="700", fill=TEAL, anchor="middle"),
        # Top half: unaligned (twisted)
        f'  <line x1="674" y1="166" x2="690" y2="156" stroke="{MUTED}" stroke-width="2.5" stroke-linecap="round"/>',
        f'  <line x1="712" y1="168" x2="722" y2="152" stroke="{MUTED}" stroke-width="2.5" stroke-linecap="round"/>',
        f'  <line x1="750" y1="164" x2="768" y2="160" stroke="{MUTED}" stroke-width="2.5" stroke-linecap="round"/>',
        f'  <line x1="790" y1="168" x2="804" y2="154" stroke="{MUTED}" stroke-width="2.5" stroke-linecap="round"/>',
        text(739, 184, "No current: unaligned", size=8.6, fill=MUTED, anchor="middle"),
        # Divider
        f'  <line x1="664" y1="196" x2="814" y2="196" stroke="{GRID}" stroke-width="1.2" stroke-dasharray="4,3"/>',
        # Bottom half: aligned with current
        f'  <line x1="674" y1="224" x2="696" y2="224" stroke="{ACCENT}" stroke-width="3" stroke-linecap="round"/>',
        f'  <line x1="710" y1="224" x2="732" y2="224" stroke="{ACCENT}" stroke-width="3" stroke-linecap="round"/>',
        f'  <line x1="746" y1="224" x2="768" y2="224" stroke="{ACCENT}" stroke-width="3" stroke-linecap="round"/>',
        f'  <line x1="782" y1="224" x2="804" y2="224" stroke="{ACCENT}" stroke-width="3" stroke-linecap="round"/>',
        text(739, 246, "Current applied: molecules align", size=8.8, weight="700", fill=ACCENT, anchor="middle"),
        text(739, 286, "Alignment Forms Display Pattern (8-29D4)", size=9.2, weight="700", fill=INK, anchor="middle"),
        # PPI badge
        f'  <rect x="624" y="302" width="230" height="64" rx="6" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.5"/>',
        text(739, 328, "> 200 Pixels Per Inch", size=14.5, weight="700", fill=AMBER, anchor="middle", mono=True),
        text(739, 350, "LCD Resolution Density (8-29D1)", size=9.5, fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Marine RADAR Displays: Classic CRT, Raster Scan, and Modern LCD",
        "Three-column technical diagram comparing classic 10-50 kV CRT with aquadag coating, clocked raster-scan display with address bus, and >200 PPI LCD molecular alignment.",
        "\n".join(parts),
        marker_prefix="e8d29",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
