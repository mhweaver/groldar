"""Generate SVG diagram for Element 8 Key Topic 37: Display System Power Supplies."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt37/display-psu-chopper-inverter-tripler.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 390
    parts = [
        text(28, 34, "RADAR Display Switching Power Supply Chain", size=17, weight="700"),
        text(28, 54, "Raw DC → Chopper → 18 kHz Inverter → Ferrite Transformer → +5 V Logic, ±12 V Analog, and 17 kV Tripler CRT Anode (8-37D1–D6)", size=10.1, fill=MUTED),

        panel(24, 72, 852, 294, "High-Frequency Switching & Multi-Rail Output Architecture", "Lightweight ferrite transformer replaces bulky 60 Hz iron; tripler multiplies HV winding by ×3"),

        # Raw DC Bus
        f'  <rect x="42" y="182" width="96" height="66" rx="7" fill="{SURFACE}" stroke="{INK}" stroke-width="1.6"/>',
        text(90, 210, "Raw DC", size=11.0, weight="700", fill=INK, anchor="middle"),
        text(90, 227, "Bus", size=10.0, fill=MUTED, anchor="middle"),

        f'  <line x1="138" y1="215" x2="164" y2="215" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8d37-arr-accent)"/>',

        # Chopper
        f'  <rect x="168" y="172" width="128" height="86" rx="7" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.7"/>',
        text(232, 198, "Chopper", size=11.5, weight="700", fill=AMBER, anchor="middle"),
        text(232, 216, "Electronic switch", size=9.0, fill=INK, anchor="middle"),
        text(232, 230, "between raw DC", size=9.0, fill=INK, anchor="middle"),
        text(232, 245, "& inverter (8-37D3)", size=8.6, fill=MUTED, anchor="middle", mono=True),

        f'  <line x1="296" y1="215" x2="322" y2="215" stroke="{AMBER}" stroke-width="2" marker-end="url(#e8d37-arr-amber)"/>',

        # Inverter @ 18 kHz
        f'  <rect x="326" y="172" width="136" height="86" rx="7" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(394, 198, "Inverter @ 18 kHz", size=11.0, weight="700", fill=ACCENT, anchor="middle"),
        text(394, 216, "Pulsed DC input", size=9.0, fill=INK, anchor="middle"),
        text(394, 230, "to transformer", size=9.0, fill=INK, anchor="middle"),
        text(394, 245, "(8-37D4, D5)", size=8.6, fill=MUTED, anchor="middle", mono=True),

        f'  <line x1="462" y1="215" x2="488" y2="215" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8d37-arr-accent)"/>',

        # Ferrite Power Transformer
        f'  <rect x="492" y="142" width="90" height="146" rx="7" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="1.8"/>',
        # Dual coil lines
        f'  <line x1="530" y1="164" x2="530" y2="266" stroke="{TEAL}" stroke-width="2.2"/>',
        f'  <line x1="542" y1="164" x2="542" y2="266" stroke="{TEAL}" stroke-width="2.2"/>',
        text(537, 134, "Ferrite Xfmr", size=9.6, weight="700", fill=TEAL, anchor="middle"),

        # Top rail: +5 V DC
        f'  <line x1="582" y1="160" x2="626" y2="160" stroke="{TEAL}" stroke-width="2" marker-end="url(#e8d37-arr-teal)"/>',
        f'  <rect x="630" y="132" width="228" height="54" rx="7" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.6"/>',
        text(744, 155, "+5 V DC", size=12.5, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(744, 173, "Digital Logic Circuits (8-37D1, D2)", size=9.0, fill=INK, anchor="middle"),

        # Middle rail: ±12 V DC
        f'  <line x1="582" y1="215" x2="626" y2="215" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8d37-arr-accent)"/>',
        f'  <rect x="630" y="192" width="228" height="54" rx="7" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(744, 215, "±12 V DC", size=12.5, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(744, 233, "Analog & Sweep Circuits (8-37D1, D2)", size=9.0, fill=INK, anchor="middle"),

        # Bottom rail: Voltage Tripler -> 17 kV DC
        f'  <line x1="582" y1="274" x2="606" y2="274" stroke="{RED}" stroke-width="2" marker-end="url(#e8d37-arr-red)"/>',
        f'  <rect x="610" y="254" width="118" height="56" rx="7" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.6"/>',
        text(669, 278, "Voltage Tripler", size=10.2, weight="700", fill=AMBER, anchor="middle"),
        text(669, 294, "×3 (8-37D6)", size=8.8, weight="700", fill=INK, anchor="middle", mono=True),

        f'  <line x1="728" y1="282" x2="746" y2="282" stroke="{RED}" stroke-width="2" marker-end="url(#e8d37-arr-red)"/>',
        f'  <rect x="750" y="254" width="108" height="56" rx="7" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.7"/>',
        text(804, 278, "17 kV DC", size=12.0, weight="700", fill=RED, anchor="middle", mono=True),
        text(804, 295, "CRT HV Anode", size=8.6, fill=INK, anchor="middle"),

        # Bottom takeaway bar
        text(450, 344, "Common switching frequency: 18 kHz (8-37D5)  ·  3 standard rails: +5 V logic, ±12 V analog/sweep, 17 kV CRT anode", size=9.5, weight="600", fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "RADAR Display Switching Power Supply Chain",
        "Block diagram showing Raw DC -> Chopper -> 18 kHz Inverter -> Ferrite Transformer branching into +5 V logic, ±12 V analog/sweep, and voltage tripler -> 17 kV CRT high-voltage anode.",
        "\n".join(parts),
        marker_prefix="e8d37",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
