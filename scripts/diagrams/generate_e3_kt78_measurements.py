"""Generate SVG diagram for Element 3 Key Topic 78: Measurement Procedures."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt78" / "sinad-dev-and-digital-testing.svg"


def build() -> str:
    w, h = 920, 440
    parts = [
        text(24, 34, "Commercial Bench Procedures: SINAD, FM Deviation & Digital Testing", size=17, weight="700"),
        text(24, 54, "Receiver sensitivity, wideband FM deviation limits, and digital/CDMA measurement pitfalls (3-78L1–3-78L6).", size=12, fill=MUTED),
    ]

    # Top-Left: 12 dB SINAD & Mod Acceptance (3-78L4, L5)
    parts.append(panel(24, 72, 428, 198, "12 dB SINAD & Mod-Acceptance BW (3-78L4, L5)", "Standard FM receiver sensitivity & effective bandwidth tests"))
    parts.append(f'  <rect x="44" y="132" width="110" height="54" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>')
    parts.append(text(99, 156, "RF Gen", size=11, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(99, 172, "1 kHz FM tone", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(f'  <line x1="154" y1="159" x2="184" y2="159" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k78-arr-accent)"/>')
    parts.append(f'  <rect x="188" y="132" width="110" height="54" rx="5" fill="{BG}" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(text(243, 156, "Receiver", size=11, weight="700", fill=INK, anchor="middle"))
    parts.append(text(243, 172, "(DUT)", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(f'  <line x1="298" y1="159" x2="328" y2="159" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k78-arr-teal)"/>')
    parts.append(f'  <rect x="332" y="132" width="102" height="54" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(text(383, 156, "12 dB SINAD", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(383, 172, "Sensitivity spec", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(f'  <rect x="44" y="206" width="390" height="44" rx="5" fill="{BG}" stroke="{AMBER}" stroke-width="1.4"/>')
    parts.append(text(239, 224, "Modulation-Acceptance BW Test (3-78L5):", size=10.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(239, 240, "Measures effective receiver bandwidth under live signal", size=10, fill=MUTED, anchor="middle"))

    # Top-Right: Wideband FM Deviation (3-78L6)
    parts.append(panel(468, 72, 428, 198, "Wideband VHF/UHF FM Deviation (3-78L6)", "Normal wideband maximum voice deviation = ±5.0 kHz"))
    parts.append(f'  <rect x="492" y="132" width="380" height="90" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>')
    parts.append(f'  <line x1="682" y1="142" x2="682" y2="214" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="4 3"/>')
    parts.append(f'  <rect x="572" y="156" width="220" height="36" rx="4" fill="{TEAL}" opacity="0.22" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(text(572, 208, "−5.0 kHz", size=10.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(682, 152, "f_c", size=10.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(792, 208, "+5.0 kHz", size=10.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(682, 178, "Voice Swing Envelope", size=10.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(682, 246, "Standard wideband analog FM cap (vs. ±2.5 kHz narrowband)", size=11, fill=MUTED, anchor="middle"))

    # Bottom 3 cards
    cards = [
        (24, "CDMA Power Meter Pitfall (3-78L2)", RED,
         "NOT accurate on analog meter",
         "High crest factor needs true RMS / thermal"),
        (321, "Monitoring P25 Signals (3-78L1)", ACCENT,
         "YES — with P25 decoding scanner",
         "Digital modulation requires P25 decoder"),
        (618, "Wireless Radio Programming (3-78L3)", AMBER,
         "Infra-red (IR) optical link",
         "Non-wired programming interface"),
    ]
    for x, title, color, l1, l2 in cards:
        parts.append(panel(x, 286, 278, 132, title, ""))
        parts.append(f'  <rect x="{x + 16}" y="330" width="246" height="70" rx="6" fill="{BG}" stroke="{color}" stroke-width="1.6"/>')
        parts.append(text(x + 139, 360, l1, size=11, weight="700", fill=color, anchor="middle"))
        parts.append(text(x + 139, 380, l2, size=10, fill=MUTED, anchor="middle"))

    return svg_doc(
        w, h,
        "Commercial Bench Procedures: SINAD, FM Deviation and Digital Testing",
        "Diagram illustrating 12 dB SINAD sensitivity setup, modulation-acceptance bandwidth, ±5.0 kHz wideband FM deviation, and CDMA/P25/IR testing notes.",
        "\n".join(parts),
        marker_prefix="e3k78",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
