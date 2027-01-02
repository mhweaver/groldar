"""Generate SVG diagram for Element 1 Key Topic 15: MF/HF Emission Modes & RIT/Clarifier."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e1-kt15" / "mf-hf-modes-and-rit.svg"
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 320
    parts = [
        text(28, 34, "MF/HF Marine Controls: Modes, RIT/Clarifier & Distress Bands", size=17, weight="700"),
        text(28, 54, "Voice (J3E) vs. NBDP telex (F1B/J2B), receive-only fine tuning, and lowest-necessary transmit power", size=11, fill=MUTED),

        # Left panel: Emission Mode Cards
        panel(24, 72, 408, 224, "1. Selecting the Right Emission Mode", "Matching modulation to voice, telex, or broadcasts"),

        f'  <rect x="42" y="128" width="372" height="44" rx="6" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(58, 148, "J3E (USB)", size=11, weight="700", fill=ACCENT, mono=True),
        text(162, 148, "Radiotelephony voice (ships & coast)", size=10, fill=INK),
        text(162, 162, "Suppressed-carrier upper sideband", size=9.2, fill=MUTED),

        f'  <rect x="42" y="182" width="372" height="44" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.4"/>',
        text(58, 202, "F1B / J2B", size=11, weight="700", fill=TEAL, mono=True),
        text(162, 202, "NBDP / SITOR telex calls (two-way ARQ)", size=10, fill=INK),
        text(162, 216, "Direct FSK (F1B) or audio FSK in SSB (J2B)", size=9.2, fill=MUTED),

        f'  <rect x="42" y="236" width="372" height="44" rx="6" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.4"/>',
        text(58, 256, "SSB + FEC", size=11, weight="700", fill=AMBER, mono=True),
        text(162, 256, "High-seas traffic lists from shore", size=10, fill=INK),
        text(162, 270, "Spoken SSB voice or one-way FEC broadcast", size=9.2, fill=MUTED),

        # Right top panel: RIT / Clarifier
        panel(448, 72, 408, 118, "2. RIT / Clarifier Control", "Fine-tunes receive frequency only — TX stays on channel"),
        f'  <line x1="480" y1="150" x2="824" y2="150" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="4,3"/>',
        # TX fixed marker
        f'  <rect x="614" y="128" width="76" height="22" rx="4" fill="{TEAL}" fill-opacity="0.18" stroke="{TEAL}" stroke-width="1.5"/>',
        text(652, 143, "TX Fixed", size=9.6, weight="700", fill=TEAL, anchor="middle"),
        # RX shifted arrow
        f'  <line x1="580" y1="168" x2="724" y2="168" stroke="{ACCENT}" stroke-width="2" marker-start="url(#e1k15-arr-accent)" marker-end="url(#e1k15-arr-accent)"/>',
        text(652, 181, "RX frequency tunes ± (clears J3E pitch offset)", size=9.4, weight="600", fill=ACCENT, anchor="middle"),

        # Right bottom panel: 6 Simplex Distress Bands
        panel(448, 204, 408, 92, "3. Six Simplex Distress Bands (2–16 MHz)", "All MF/HF distress, urgency, and safety traffic uses simplex"),
    ]
    bands = ["2 MHz", "4 MHz", "6 MHz", "8 MHz", "12 MHz", "16 MHz"]
    for i, b in enumerate(bands):
        bx = 466 + i * 62
        parts.append(f'  <rect x="{bx}" y="256" width="56" height="26" rx="5" fill="{ACCENT}" fill-opacity="0.12" stroke="{ACCENT}" stroke-width="1.3"/>')
        parts.append(text(bx + 28, 273, b, size=9.8, weight="700", fill=ACCENT, anchor="middle", mono=True))

    return svg_doc(
        w, h,
        "MF/HF Marine Controls: Modes, RIT/Clarifier, and Six Distress Bands",
        "Diagram summarizing MF/HF emission selection (J3E voice, F1B/J2B telex, SSB+FEC traffic lists), receive-only RIT/Clarifier tuning, and the six simplex distress bands (2, 4, 6, 8, 12, and 16 MHz).",
        "\n".join(parts),
        marker_prefix="e1k15",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
