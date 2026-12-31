"""Generate SVG diagram for Element 3 Key Topic 44: Superheterodyne Mixing & Image Frequency."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt44" / "mixer-and-image-frequency.svg"


def build() -> str:
    w, h = 920, 410
    parts = [
        text(24, 34, "Mixer Frequency Conversion & Image Frequency Rejection", size=17, weight="700"),
        text(24, 54, "The image sits 2 × IF away from the desired signal on the opposite side of the Local Oscillator (LO).", size=12, fill=MUTED),

        # Top panel: Frequency axis showing 129 / 140 / 151 MHz example
        panel(24, 72, 872, 206, "1. Symmetric Image Frequency Around the LO (High- vs Low-Side Injection)", "Example (3-44F1): Desired = 151.000 MHz, IF = 11.000 MHz, LO = 140.000 MHz → Image = 129.000 MHz"),

        # Shaded RF Stage bandpass around desired signal
        f'<path d="M 552 238 Q 620 232 642 152 Q 668 118 694 152 Q 716 232 784 238 Z" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="1.8"/>',
        text(668, 128, "RF Stage Filter", size=11, weight="700", fill=TEAL, anchor="middle"),

        # Frequency axis
        f'<line x1="72" y1="238" x2="848" y2="238" stroke="{INK}" stroke-width="2"/>',

        # Image spike (129 MHz)
        f'<line x1="252" y1="238" x2="252" y2="148" stroke="{RED}" stroke-width="3" stroke-dasharray="6,4"/>',
        text(252, 138, "Image Frequency", size=11.5, weight="700", fill=RED, anchor="middle"),
        text(252, 256, "129.000 MHz", size=11.5, weight="700", fill=RED, anchor="middle", mono=True),
        text(252, 270, "Rejected in RF Stage (3-44F3)", size=10, fill=MUTED, anchor="middle"),

        # LO spike (140 MHz)
        f'<line x1="460" y1="238" x2="460" y2="138" stroke="{AMBER}" stroke-width="3"/>',
        text(460, 128, "Local Oscillator (LO)", size=11.5, weight="700", fill=AMBER, anchor="middle"),
        text(460, 256, "140.000 MHz", size=11.5, weight="700", fill=AMBER, anchor="middle", mono=True),

        # Desired spike (151 MHz)
        f'<line x1="668" y1="238" x2="668" y2="148" stroke="{TEAL}" stroke-width="3"/>',
        text(668, 256, "151.000 MHz (Desired)", size=11.5, weight="700", fill=TEAL, anchor="middle", mono=True),

        # Arrows showing IF spacing
        f'<line x1="258" y1="196" x2="454" y2="196" stroke="{ACCENT}" stroke-width="2" marker-start="url(#e3k44-arr-accent)" marker-end="url(#e3k44-arr-accent)"/>',
        text(356, 189, "IF = 11 MHz", size=11, weight="700", fill=ACCENT, anchor="middle"),

        f'<line x1="466" y1="196" x2="662" y2="196" stroke="{ACCENT}" stroke-width="2" marker-start="url(#e3k44-arr-accent)" marker-end="url(#e3k44-arr-accent)"/>',
        text(564, 189, "IF = 11 MHz", size=11, weight="700", fill=ACCENT, anchor="middle"),

        # 2x IF bracket
        f'<line x1="256" y1="168" x2="664" y2="168" stroke="{RED}" stroke-width="1.6" marker-start="url(#e3k44-arr-red)" marker-end="url(#e3k44-arr-red)"/>',
        f'<rect x="394" y="156" width="132" height="22" rx="4" fill="{SURFACE}"/>',
        text(460, 171, "Separation = 2 × IF", size=11, weight="700", fill=RED, anchor="middle"),

        # Bottom panel: Nonlinear Mixer outputs
        panel(24, 294, 872, 98, "2. Nonlinear Mixer Outputs (3-44F2, 3-44F4, 3-44F6)", "Mixing two frequencies produces originals plus sum and difference; overdrive creates spurious signals"),
        f'<rect x="48" y="340" width="150" height="36" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(123, 362, "f_RF  +  f_LO", size=12, weight="700", fill=TEAL, anchor="middle", mono=True),
        f'<line x1="198" y1="358" x2="246" y2="358" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k44-arr-accent)"/>',

        f'<circle cx="268" cy="358" r="20" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        text(268, 363, "⊗", size=18, weight="700", fill=ACCENT, anchor="middle"),
        f'<line x1="288" y1="358" x2="334" y2="358" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k44-arr-accent)"/>',

        f'<rect x="338" y="340" width="290" height="36" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(483, 362, "f_RF ,  f_LO ,  |f_RF − f_LO| ,  (f_RF + f_LO)", size=11.5, weight="600", fill=INK, anchor="middle", mono=True),

        f'<rect x="646" y="340" width="228" height="36" rx="6" fill="{BG}" stroke="{RED}" stroke-width="1.4"/>',
        text(760, 362, "Overdrive → Spurious Signals", size=11.5, weight="700", fill=RED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Superheterodyne Mixer and Image Frequency Rejection",
        "Frequency axis showing desired signal, LO, image frequency separated by 2x IF, RF stage bandpass filtering, and nonlinear mixer output products.",
        "\n".join(parts),
        marker_prefix="e3k44",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
