"""Generate SVG diagram for Element 8 Key Topic 33: Variable Range Markers (VRM)."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt33/variable-range-marker-vrm.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 400
    parts = [
        text(28, 34, "Variable Range Marker (VRM): Display & Hardware Path", size=17, weight="700"),
        text(28, 54, "Single adjustable dashed ring controlled by potentiometer & shift register, calibrated against fixed rings (8-33D1–D6)", size=10.4, fill=MUTED),

        # Left panel: PPI display with VRM
        panel(24, 72, 410, 306, "PPI Display With VRM (8-33D2, D3, D6)", "Solid fixed rings (2, 4, 6 NM) + 1 adjustable dashed VRM ring"),
        f'  <circle cx="204" cy="236" r="108" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        # Fixed rings
        f'  <circle cx="204" cy="236" r="100" fill="none" stroke="{GRID}" stroke-width="1.3"/>',
        f'  <circle cx="204" cy="236" r="67" fill="none" stroke="{GRID}" stroke-width="1.3"/>',
        f'  <circle cx="204" cy="236" r="33" fill="none" stroke="{GRID}" stroke-width="1.3"/>',
        text(204, 200, "2 NM", size=8.0, fill=MUTED, anchor="middle", mono=True),
        text(204, 166, "4 NM", size=8.0, fill=MUTED, anchor="middle", mono=True),
        text(204, 132, "6 NM", size=8.0, fill=MUTED, anchor="middle", mono=True),
        # Bold amber dashed VRM ring
        f'  <circle cx="204" cy="236" r="79" fill="none" stroke="{AMBER}" stroke-width="2.6" stroke-dasharray="7,4"/>',
        # Own ship center
        f'  <circle cx="204" cy="236" r="3.5" fill="{ACCENT}"/>',
        # Moving target ship blip sitting on VRM
        f'  <circle cx="268" cy="190" r="5" fill="{TEAL}"/>',
        f'  <line x1="273" y1="186" x2="322" y2="156" stroke="{TEAL}" stroke-width="1.4" marker-end="url(#e8d33-arr-teal)"/>',
        text(328, 152, "Moving Target", size=9.2, weight="700", fill=TEAL),
        text(328, 165, "4.73 NM (8-33D2)", size=8.8, fill=INK, mono=True),
        # VRM callout
        f'  <line x1="283" y1="236" x2="322" y2="236" stroke="{AMBER}" stroke-width="1.4"/>',
        text(326, 232, "VRM: Single", size=9.2, weight="700", fill=AMBER),
        text(326, 245, "Adjustable Ring", size=8.8, fill=INK),
        text(326, 258, "(8-33D6)", size=8.4, fill=MUTED, mono=True),
        # Calibration note at bottom
        f'  <rect x="44" y="346" width="370" height="24" rx="5" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1"/>',
        text(229, 362, "Calibrate: Align min & max with fixed rings (8-33D3)", size=9.2, weight="700", fill=TEAL, anchor="middle"),

        # Right panel: Hardware & signal path
        panel(450, 72, 406, 306, "VRM Hardware & Signal Path (8-33D1, D4, D5)", "Analog knob sets digital delay feeding the composite video chain"),

        # Block 1: Potentiometer
        f'  <rect x="486" y="132" width="334" height="54" rx="7" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.6"/>',
        text(653, 154, "Panel Control: Variable Resistor / Potentiometer", size=10.8, weight="700", fill=INK, anchor="middle"),
        text(653, 172, "Adjusts VRM ring radius & digital readout (8-33D4)", size=9.2, fill=AMBER, anchor="middle"),

        f'  <line x1="653" y1="186" x2="653" y2="210" stroke="{AMBER}" stroke-width="2" marker-end="url(#e8d33-arr-amber)"/>',

        # Block 2: Shift Register
        f'  <rect x="486" y="214" width="334" height="54" rx="7" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.6"/>',
        text(653, 236, "VRM Digital Circuit: Shift Register", size=10.8, weight="700", fill=INK, anchor="middle"),
        text(653, 254, "Important digital component for delayed ring pulse (8-33D5)", size=9.2, fill=TEAL, anchor="middle"),

        f'  <line x1="653" y1="268" x2="653" y2="292" stroke="{TEAL}" stroke-width="2" marker-end="url(#e8d33-arr-teal)"/>',

        # Block 3: Video Amp -> CRT
        f'  <rect x="486" y="296" width="166" height="54" rx="7" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(569, 319, "Video Amplifier", size=10.8, weight="700", fill=INK, anchor="middle"),
        text(569, 336, "Input (8-33D1)", size=9.2, fill=ACCENT, anchor="middle"),

        f'  <line x1="652" y1="323" x2="684" y2="323" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8d33-arr-accent)"/>',

        f'  <rect x="688" y="296" width="132" height="54" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(754, 319, "CRT / Display", size=10.8, weight="700", fill=INK, anchor="middle"),
        text(754, 336, "Renders ring", size=9.0, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Variable Range Marker (VRM) Display and Hardware Path",
        "Diagram showing a PPI scope with fixed range rings and one dashed adjustable VRM ring touching a moving target, alongside the potentiometer -> shift register -> video amplifier -> display chain.",
        "\n".join(parts),
        marker_prefix="e8d33",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
