"""Generate SVG diagram for Element 8 Key Topic 7: Sample-and-Hold, Silicon Crystals & Active Pull-Up."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt07/sample-hold-and-crystals.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 420
    parts = [
        text(28, 34, "Sample-and-Hold, Crystal Diodes & Active Pull-Up", size=17, weight="700"),
        text(28, 54, "ADC front-end architecture, microwave silicon crystal precautions, and TTL/CMOS output stages (8-7A2–8-7A5)", size=11.5, fill=MUTED),

        # Top panel: Sample-and-hold
        panel(24, 72, 832, 148, "Sample-and-Hold Circuit Architecture (8-7A2)", "Freezes a changing analog video voltage steady while the ADC converts it"),
        # Input Buffer
        f'  <polygon points="74,132 74,182 134,157" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        text(96, 161, "Buf", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(104, 200, "Input Buffer", size=10, fill=MUTED, anchor="middle"),
        f'  <line x1="48" y1="157" x2="74" y2="157" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="134" y1="157" x2="220" y2="157" stroke="{INK}" stroke-width="1.8"/>',
        # Switch
        f'  <circle cx="220" cy="157" r="4" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2"/>',
        f'  <circle cx="290" cy="157" r="4" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2"/>',
        f'  <line x1="224" y1="155" x2="282" y2="136" stroke="{TEAL}" stroke-width="2.4"/>',
        text(255, 126, "Analog Switch", size=10, weight="700", fill=TEAL, anchor="middle"),
        text(255, 200, "Sample / Hold Control", size=9.8, fill=MUTED, anchor="middle"),
        # Line to node and holding cap
        f'  <line x1="294" y1="157" x2="430" y2="157" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="365" y1="157" x2="365" y2="176" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="347" y1="176" x2="383" y2="176" stroke="{AMBER}" stroke-width="2.6"/>',
        f'  <line x1="347" y1="184" x2="383" y2="184" stroke="{AMBER}" stroke-width="2.6"/>',
        f'  <line x1="365" y1="184" x2="365" y2="198" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="353" y1="198" x2="377" y2="198" stroke="{INK}" stroke-width="1.6"/>',
        text(416, 186, "C_H (Hold Cap)", size=10, weight="700", fill=AMBER),
        # Output Buffer
        f'  <polygon points="430,132 430,182 490,157" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        text(452, 161, "Buf", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(460, 200, "Output Buffer / Amp", size=10, fill=MUTED, anchor="middle"),
        f'  <line x1="490" y1="157" x2="556" y2="157" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8k07-arr-accent)"/>',
        f'  <rect x="560" y="135" width="268" height="44" rx="6" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(694, 154, "To Analog-to-Digital Converter (ADC)", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(694, 170, "Buffers + Switch + Holding Cap + Amps", size=9.8, fill=MUTED, anchor="middle"),

        # Bottom-Left: Silicon crystal diode
        panel(24, 236, 404, 162, "Microwave Silicon Crystal Diode (8-7A4, 8-7A5)", "Point-contact mixer/detector diode in waveguide mount"),
        f'  <rect x="66" y="294" width="134" height="40" rx="8" fill="{GRID}" stroke="{INK}" stroke-width="1.6"/>',
        f'  <rect x="86" y="294" width="94" height="40" fill="{AMBER}" fill-opacity="0.22" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="4,2"/>',
        text(133, 318, "Lead Foil Wrap", size=10.5, weight="700", fill=AMBER, anchor="middle"),
        text(222, 298, "• Static sensitive → wrap in lead foil", size=10.8, fill=INK),
        text(222, 318, "• Very low current rating (8-7A4)", size=10.8, fill=INK),
        text(222, 338, "• Typical mixer current: 3 mA (8-7A5)", size=11, weight="700", fill=TEAL),
        text(226, 376, "Never test a microwave crystal with a standard ohmmeter!", size=10, weight="600", fill=AMBER, anchor="middle"),

        # Bottom-Right: TTL vs CMOS active pull-up
        panel(452, 236, 404, 162, "TTL vs. CMOS NAND Output (8-7A3)", "Both drive outputs HIGH and LOW actively (no pull-up resistor needed)"),
        f'  <rect x="476" y="290" width="166" height="62" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(559, 312, "TTL Totem-Pole", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(559, 329, "Upper NPN pulls HIGH", size=9.8, fill=MUTED, anchor="middle"),
        text(559, 343, "Lower NPN pulls LOW", size=9.8, fill=MUTED, anchor="middle"),

        f'  <rect x="664" y="290" width="166" height="62" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(747, 312, "CMOS Complementary", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(747, 329, "Upper PMOS pulls HIGH", size=9.8, fill=MUTED, anchor="middle"),
        text(747, 343, "Lower NMOS pulls LOW", size=9.8, fill=MUTED, anchor="middle"),
        text(654, 376, "Both Have Active Pull-Up Characteristics (8-7A3)", size=11, weight="700", fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Sample-and-Hold, Crystal Diodes & Active Pull-Up",
        "Sample-and-hold block chain (buffers, switch, holding capacitor), silicon crystal diode lead-foil handling and 3 mA current, and TTL/CMOS active pull-up outputs.",
        "\n".join(parts),
        marker_prefix="e8k07",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
