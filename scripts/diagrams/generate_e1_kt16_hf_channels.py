"""Generate SVG diagram for Element 1 Key Topic 16: ITU HF Channel Decoder & Simplex/Duplex Routing."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e1-kt16" / "itu-hf-channel-decoder.svg"
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 310
    parts = [
        text(28, 34, "ITU HF Channel Decoder & Simplex vs. Paired (Duplex) Routing", size=17, weight="700"),
        text(28, 54, "Reading 3- and 4-digit ITU maritime HF channel numbers and choosing paired vs. single-frequency assignments", size=11, fill=MUTED),

        # Top panel: ITU Channel Decoder
        panel(24, 72, 832, 114, "1. Decoding an ITU HF Channel Number (Example: 1212)", "Leading digit(s) = MHz band  •  Last two digits = channel number inside that band"),

        f'  <rect x="260" y="122" width="136" height="50" rx="8" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-width="2"/>',
        text(328, 155, "12", size=24, weight="700", fill=ACCENT, anchor="middle", mono=True),
        f'  <rect x="406" y="122" width="136" height="50" rx="8" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="2"/>',
        text(474, 155, "12", size=24, weight="700", fill=TEAL, anchor="middle", mono=True),

        f'  <line x1="260" y1="147" x2="218" y2="147" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#e1k16-arr-accent)"/>',
        text(208, 143, "12 MHz band", size=11, weight="700", fill=ACCENT, anchor="end"),
        text(208, 158, "(e.g., 401 = 4 MHz)", size=9.4, fill=MUTED, anchor="end"),

        f'  <line x1="542" y1="147" x2="584" y2="147" stroke="{TEAL}" stroke-width="1.6" marker-end="url(#e1k16-arr-teal)"/>',
        text(594, 143, "Channel 12 in that band", size=11, weight="700", fill=TEAL),
        text(594, 158, "(e.g., 824 = 8 MHz Ch 24)", size=9.4, fill=MUTED),

        # Bottom left: Duplex (Paired)
        panel(24, 200, 408, 92, "2. Paired (Duplex) Frequencies", "Ship TX ≠ Shore TX — public coast stations"),
        f'  <rect x="44" y="250" width="90" height="28" rx="5" fill="{ACCENT}" fill-opacity="0.12" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(89, 268, "Ship", size=10, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="322" y="250" width="90" height="28" rx="5" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.4"/>',
        text(367, 268, "Public Coast", size=9.8, weight="700", fill=AMBER, anchor="middle"),
        f'  <line x1="138" y1="257" x2="318" y2="257" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#e1k16-arr-accent)"/>',
        text(228, 253, "Freq A (Ship TX)", size=9.2, fill=ACCENT, anchor="middle"),
        f'  <line x1="318" y1="272" x2="138" y2="272" stroke="{AMBER}" stroke-width="1.6" marker-end="url(#e1k16-arr-amber)"/>',
        text(228, 285, "Freq B (Shore TX)", size=9.2, fill=AMBER, anchor="middle"),

        # Bottom right: Simplex
        panel(448, 200, 408, 92, "3. Simplex Frequencies", "Ship ↔ Ship, and Ship ↔ private coast stations"),
        f'  <rect x="468" y="250" width="90" height="28" rx="5" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-width="1.4"/>',
        text(513, 268, "Ship A", size=10, weight="700", fill=TEAL, anchor="middle"),
        f'  <rect x="746" y="250" width="90" height="28" rx="5" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-width="1.4"/>',
        text(791, 268, "Ship / Private", size=9.5, weight="700", fill=TEAL, anchor="middle"),
        f'  <line x1="564" y1="264" x2="740" y2="264" stroke="{TEAL}" stroke-width="1.8" marker-start="url(#e1k16-arr-teal)" marker-end="url(#e1k16-arr-teal)"/>',
        text(652, 256, "Same Freq (Both Directions)", size=9.4, weight="600", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "ITU HF Channel Decoder and Simplex vs Duplex Routing",
        "Visual decoder for ITU Channel 1212 (12 MHz band, channel 12) paired with diagrams contrasting duplex public coast-station channels and simplex ship-to-ship or private coast-station channels.",
        "\n".join(parts),
        marker_prefix="e1k16",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
