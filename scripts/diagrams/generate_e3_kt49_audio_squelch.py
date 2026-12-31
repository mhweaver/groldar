"""Generate SVG diagram for Element 3 Key Topic 49: FM Pre/De-Emphasis, Squelch & DSP."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt49" / "pre-deemphasis-squelch-dsp.svg"


def build() -> str:
    w, h = 920, 390
    parts = [
        text(24, 34, "FM Pre-Emphasis / De-Emphasis, Squelch Mechanisms & DSP", size=17, weight="700"),
        text(24, 54, "Complementary treble tilt improves FM SNR; squelch mutes idle audio; DSP suppresses noise digitally.", size=12, fill=MUTED),

        # Top-Left: Pre-Emphasis / De-Emphasis
        panel(24, 72, 426, 152, "1. FM Pre-Emphasis + De-Emphasis (3-49F2)", "Boost highs at TX, cut highs + hiss at RX = flat audio"),
        # TX box
        f'<rect x="44" y="128" width="106" height="72" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(97, 144, "TX Pre-Emph", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        f'<path d="M 56 186 L 86 186 L 138 154" fill="none" stroke="{ACCENT}" stroke-width="2.4"/>',
        text(162, 168, "+", size=18, weight="700", fill=MUTED, anchor="middle"),
        # RX box
        f'<rect x="176" y="128" width="106" height="72" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(229, 144, "RX De-Emph", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        f'<path d="M 188 154 L 218 154 L 270 186" fill="none" stroke="{TEAL}" stroke-width="2.4"/>',
        text(294, 168, "=", size=18, weight="700", fill=MUTED, anchor="middle"),
        # Net result box
        f'<rect x="308" y="128" width="122" height="72" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2"/>',
        text(369, 144, "Flat Audio", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        f'<path d="M 322 170 L 416 170" fill="none" stroke="{TEAL}" stroke-width="2.4"/>',
        text(369, 189, "Lower Hiss / Noise", size=9.5, fill=MUTED, anchor="middle"),

        # Top-Right: Three Squelch Types
        panel(470, 72, 426, 152, "2. Three Squelch Mechanisms (3-49F3–F5)", "Audio gate remains muted until the required condition is met"),
        f'<rect x="488" y="124" width="122" height="82" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(549, 144, "Noise Squelch", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(549, 164, "Triggered by:", size=9.5, fill=MUTED, anchor="middle"),
        text(549, 180, "High-Freq Noise", size=10, weight="600", fill=INK, anchor="middle"),
        text(549, 195, "(3-49F4)", size=9.5, fill=MUTED, anchor="middle"),

        f'<rect x="622" y="124" width="122" height="82" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(683, 144, "CTCSS", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(683, 164, "Sub-audible:", size=9.5, fill=MUTED, anchor="middle"),
        text(683, 180, "Continuous Tone", size=10, weight="600", fill=INK, anchor="middle"),
        text(683, 195, "(3-49F3)", size=9.5, fill=MUTED, anchor="middle"),

        f'<rect x="756" y="124" width="122" height="82" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.5"/>',
        text(817, 144, "DCS", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(817, 164, "Sub-audible:", size=9.5, fill=MUTED, anchor="middle"),
        text(817, 180, "Digital Code", size=10, weight="600", fill=INK, anchor="middle"),
        text(817, 195, "(3-49F5)", size=9.5, fill=MUTED, anchor="middle"),

        # Bottom panel: DSP Audio Pipeline
        panel(24, 240, 872, 132, "3. Digital Signal Processing (DSP) Audio Pipeline (3-49F1, 3-49F6)", "Adaptive filtering & autocorrelation separate periodic voice/CW signals from random noise"),
        f'<rect x="48" y="302" width="142" height="46" rx="6" fill="{BG}" stroke="{GRID}" stroke-width="1.5"/>',
        text(119, 329, "Analog Audio", size=12, weight="600", anchor="middle"),
        f'<line x1="190" y1="325" x2="232" y2="325" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k49-arr-accent)"/>',
        f'<rect x="236" y="302" width="108" height="46" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(290, 329, "ADC", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        f'<line x1="344" y1="325" x2="386" y2="325" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k49-arr-accent)"/>',
        f'<rect x="390" y="294" width="212" height="62" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2.2"/>',
        text(496, 318, "DSP Processor", size=12.5, weight="700", fill=TEAL, anchor="middle"),
        text(496, 336, "Adaptive Filter • Autocorrelation", size=10, fill=INK, anchor="middle"),
        text(496, 349, "Reduces Random Noise", size=9.5, fill=MUTED, anchor="middle"),
        f'<line x1="602" y1="325" x2="644" y2="325" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k49-arr-accent)"/>',
        f'<rect x="648" y="302" width="108" height="46" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(702, 329, "DAC", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        f'<line x1="756" y1="325" x2="788" y2="325" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k49-arr-accent)"/>',
        f'<rect x="792" y="302" width="84" height="46" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(834, 329, "Speaker", size=11.5, weight="700", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "FM Pre-Emphasis, De-Emphasis, Squelch Types, and DSP",
        "Diagram showing TX pre-emphasis plus RX de-emphasis yielding flat audio with reduced hiss, three squelch types, and the ADC-DSP-DAC audio pipeline.",
        "\n".join(parts),
        marker_prefix="e3k49",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
