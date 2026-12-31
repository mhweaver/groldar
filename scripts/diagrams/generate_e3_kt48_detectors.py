"""Generate SVG diagram for Element 3 Key Topic 48: AM, SSB/CW, and FM Detectors."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt48" / "am-ssb-fm-detectors.svg"


def build() -> str:
    w, h = 920, 410
    parts = [
        text(24, 34, "Demodulators (Detectors): Recovering Intelligence From RF (3-48F6)", size=17, weight="700"),
        text(24, 54, "Each modulation type requires a matching detector circuit to extract clean audio without distortion or sub-audible tones.", size=12, fill=MUTED),

        # Row 1: AM Envelope Detector
        panel(24, 72, 872, 92, "1. AM — Diode Envelope Detector (3-48F3)", "Simple rectification + RC low-pass filtering extracts the AM modulation envelope"),
        f'<rect x="52" y="122" width="150" height="32" rx="5" fill="{BG}" stroke="{GRID}" stroke-width="1.3"/>',
        text(127, 142, "AM IF Signal", size=11.5, weight="600", anchor="middle"),
        f'<line x1="202" y1="138" x2="256" y2="138" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k48-arr-accent)"/>',
        f'<rect x="260" y="118" width="320" height="38" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.9"/>',
        text(420, 141, "Diode + RC Low-Pass Filter", size=12, weight="700", fill=ACCENT, anchor="middle"),
        f'<line x1="580" y1="138" x2="634" y2="138" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k48-arr-accent)"/>',
        f'<rect x="638" y="122" width="220" height="32" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(748, 142, "Recovered AM Audio", size=11.5, weight="700", fill=ACCENT, anchor="middle"),

        # Row 2: SSB / CW Product Detector
        panel(24, 178, 872, 112, "2. SSB / CW — Product Detector (3-48F1)", "Re-inserts the suppressed carrier locally using a Beat Frequency Oscillator (BFO)"),
        f'<rect x="52" y="218" width="150" height="32" rx="5" fill="{BG}" stroke="{GRID}" stroke-width="1.3"/>',
        text(127, 238, "SSB / CW IF", size=11.5, weight="600", anchor="middle"),
        f'<line x1="202" y1="234" x2="314" y2="234" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k48-arr-teal)"/>',
        f'<circle cx="338" cy="234" r="20" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2.2"/>',
        text(338, 239, "⊗", size=18, weight="700", fill=TEAL, anchor="middle"),
        f'<rect x="268" y="260" width="140" height="22" rx="4" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(338, 275, "BFO / Local Carrier", size=10, weight="700", fill=TEAL, anchor="middle"),
        f'<line x1="358" y1="234" x2="634" y2="234" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k48-arr-teal)"/>',
        text(496, 226, "Product Detector (Mixer)", size=11, weight="700", fill=TEAL, anchor="middle"),
        f'<rect x="638" y="218" width="220" height="32" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.3"/>',
        text(748, 238, "Intelligible SSB / CW Audio", size=11.5, weight="700", fill=TEAL, anchor="middle"),

        # Row 3: FM Discriminator + CTCSS High-Pass Filter
        panel(24, 304, 872, 92, "3. FM — Limiter + Frequency Discriminator + CTCSS HPF (3-48F2, 3-48F4, 3-48F5)", "Converts frequency deviation to voltage; high-pass filter blocks sub-audible CTCSS tones from speaker"),
        f'<rect x="52" y="352" width="110" height="32" rx="5" fill="{BG}" stroke="{GRID}" stroke-width="1.3"/>',
        text(107, 372, "FM IF", size=11.5, weight="600", anchor="middle"),
        f'<line x1="162" y1="368" x2="194" y2="368" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k48-arr-amber)"/>',
        f'<rect x="198" y="350" width="96" height="36" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.7"/>',
        text(246, 372, "Limiter", size=11.5, weight="700", fill=AMBER, anchor="middle"),
        f'<line x1="294" y1="368" x2="326" y2="368" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k48-arr-amber)"/>',
        f'<rect x="330" y="350" width="150" height="36" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="2"/>',
        text(405, 372, "Discriminator", size=11.5, weight="700", fill=AMBER, anchor="middle"),
        f'<line x1="480" y1="368" x2="512" y2="368" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k48-arr-amber)"/>',
        f'<rect x="516" y="350" width="136" height="36" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.7"/>',
        text(584, 366, "High-Pass Filter", size=10.5, weight="700", fill=AMBER, anchor="middle"),
        text(584, 380, "(Removes CTCSS)", size=9.5, fill=MUTED, anchor="middle"),
        f'<line x1="652" y1="368" x2="684" y2="368" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k48-arr-amber)"/>',
        f'<rect x="688" y="352" width="170" height="32" rx="5" fill="{BG}" stroke="{AMBER}" stroke-width="1.3"/>',
        text(773, 372, "Clean FM Voice Audio", size=11.5, weight="700", fill=AMBER, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "AM, SSB/CW, and FM Detectors",
        "Three stacked demodulator block diagrams: AM diode envelope detector, SSB/CW product detector with BFO, and FM limiter plus discriminator and CTCSS high-pass filter.",
        "\n".join(parts),
        marker_prefix="e3k48",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
