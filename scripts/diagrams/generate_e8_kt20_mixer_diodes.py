"""Generate SVG diagram for Element 8 Key Topic 20: RADAR Mixer Diodes & Fig. 8A1 Block 49."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt20/radar-mixer-diodes-and-8a1.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 390
    parts = [
        text(28, 34, "RADAR First-Detector Mixer & Semiconductor Diodes", size=17, weight="700"),
        text(28, 54, "Low-level frequency conversion (8-20C3), silicon crystal & PIN diodes (8-20C2, C4, C6), and Fig. 8A1 Block 49 (8-20C5)", size=10.8, fill=MUTED),

        # Left Panel: Mixer Block
        panel(24, 72, 430, 294, "RADAR Mixer — Fig. 8A1 Block 49", "Converts low-level microwave echo to intermediate frequency (8-20C3, C5)"),

        # RF Echo input
        f'  <rect x="44" y="148" width="128" height="50" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(108, 170, "Weak RF Echo", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(108, 186, "e.g., 9.41 GHz", size=9.4, fill=MUTED, anchor="middle"),
        f'  <line x1="172" y1="173" x2="210" y2="173" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8k20-arr-teal)"/>',

        # Mixer symbol circle (⊗)
        f'  <circle cx="242" cy="173" r="30" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2.4"/>',
        f'  <line x1="221" y1="152" x2="263" y2="194" stroke="{ACCENT}" stroke-width="2.0"/>',
        f'  <line x1="263" y1="152" x2="221" y2="194" stroke="{ACCENT}" stroke-width="2.0"/>',
        text(242, 134, "BLOCK 49", size=9.8, weight="700", fill=ACCENT, anchor="middle"),
        text(242, 220, "Crystal Detector", size=9.4, weight="600", fill=INK, anchor="middle"),
        text(242, 234, "(Mixer / 1st Det.)", size=8.8, fill=MUTED, anchor="middle"),

        # IF output
        f'  <line x1="272" y1="173" x2="310" y2="173" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e8k20-arr-amber)"/>',
        f'  <rect x="314" y="148" width="122" height="50" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.6"/>',
        text(375, 170, "30 / 60 MHz IF", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(375, 186, "|f_LO − f_RF|", size=9.4, fill=MUTED, anchor="middle", mono=True),

        # LO input from bottom
        f'  <rect x="172" y="264" width="140" height="46" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(242, 284, "Local Oscillator (CW)", size=10.4, weight="700", fill=ACCENT, anchor="middle"),
        text(242, 300, "Klystron / Gunn Diode", size=9.0, fill=MUTED, anchor="middle"),
        f'  <line x1="242" y1="264" x2="242" y2="239" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#e8k20-arr-accent)"/>',

        # Bottom summary strip inside left panel
        f'  <rect x="44" y="324" width="390" height="28" rx="5" fill="{ACCENT}" fill-opacity="0.08" stroke="{ACCENT}" stroke-width="1"/>',
        text(239, 342, "Job: Converts a low-level signal to a different frequency (8-20C3)", size=9.6, weight="600", fill=ACCENT, anchor="middle"),

        # Right Panel: Semiconductor Devices
        panel(472, 72, 384, 294, "Mixer Semiconductor Devices", "Frequency conversion diodes used in microwave radar (8-20C2, C4, C6)"),

        # Card 1: Silicon Crystal Diode
        f'  <rect x="492" y="132" width="344" height="92" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.7"/>',
        # Cartridge diode graphic
        f'  <line x1="510" y1="178" x2="546" y2="178" stroke="{INK}" stroke-width="2.2"/>',
        f'  <rect x="546" y="164" width="60" height="28" rx="4" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="1.6"/>',
        f'  <polygon points="566,169 566,187 584,178" fill="{TEAL}"/>',
        f'  <line x1="585" y1="168" x2="585" y2="188" stroke="{TEAL}" stroke-width="2.2"/>',
        f'  <line x1="606" y1="178" x2="640" y2="178" stroke="{INK}" stroke-width="2.2"/>',
        text(656, 160, "Silicon Crystal Diode", size=12, weight="700", fill=INK),
        text(656, 178, "Low capacitance • SHF capable", size=9.6, fill=MUTED),
        text(656, 195, "8-20C2, 8-20C4, 8-20C6", size=9.2, weight="600", fill=TEAL),

        # Card 2: PIN Diode
        f'  <rect x="492" y="242" width="344" height="92" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.7"/>',
        # Cartridge diode graphic
        f'  <line x1="510" y1="288" x2="546" y2="288" stroke="{INK}" stroke-width="2.2"/>',
        f'  <rect x="546" y="274" width="60" height="28" rx="4" fill="{AMBER}" fill-opacity="0.14" stroke="{AMBER}" stroke-width="1.6"/>',
        text(576, 292, "P-I-N", size=9.8, weight="700", fill=AMBER, anchor="middle", mono=True),
        f'  <line x1="606" y1="288" x2="640" y2="288" stroke="{INK}" stroke-width="2.2"/>',
        text(656, 270, "PIN Diode", size=12, weight="700", fill=INK),
        text(656, 288, "Fast microwave switching / protection", size=9.6, fill=MUTED),
        text(656, 305, "Paired with silicon crystals (8-20C6)", size=9.2, weight="600", fill=AMBER),

        text(664, 353, "Note: No echo input → NO IF beat output (see Fig. 8C9)", size=9.4, weight="600", fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "RADAR First-Detector Mixer and Semiconductor Diodes",
        "Block diagram of radar mixer frequency conversion (Fig. 8A1 Block 49) alongside silicon crystal and PIN diode semiconductor devices.",
        "\n".join(parts),
        marker_prefix="e8k20",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
