"""Generate SVG diagram for Element 3 Key Topic 82: Types of Transmissions."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt82" / "spread-spectrum-tdma-and-j3e.svg"


def build() -> str:
    w, h = 920, 460
    parts = [
        text(24, 34, "Modern Transmission Methods: Spread Spectrum, TDMA, PCS & J3E", size=17, weight="700"),
        text(24, 54, "FHSS vs. DSSS, sequential TDMA time slots, CDMA/GSM PCS standards, and SSB J3E emission (3-82M1–3-82M6).", size=12, fill=MUTED),
    ]

    # Top-Left: Spread Spectrum Duo (3-82M1, M2, M3)
    parts.append(panel(24, 72, 428, 180, "1. Spread Spectrum Types (3-82M1, M2, M3)", "Two principal spread-spectrum modulation techniques"))
    parts.append(f'  <rect x="44" y="128" width="188" height="104" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>')
    parts.append(text(138, 148, "Frequency Hopping (FHSS)", size=10.5, weight="700", fill=ACCENT, anchor="middle"))
    # Hopping blocks
    for hx, hy in [(62, 198), (94, 174), (126, 204), (158, 166), (190, 190)]:
        parts.append(f'  <rect x="{hx}" y="{hy}" width="18" height="16" rx="3" fill="{ACCENT}"/>')
    parts.append(text(138, 224, "Jumps across channels/sec", size=9.5, fill=MUTED, anchor="middle"))

    parts.append(f'  <rect x="244" y="128" width="188" height="104" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.6"/>')
    parts.append(text(338, 148, "Direct Sequence (DSSS)", size=10.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(f'  <rect x="262" y="182" width="152" height="24" rx="4" fill="{TEAL}" opacity="0.35" stroke="{TEAL}" stroke-width="1.5"/>')
    parts.append(text(338, 198, "PN-Spread Wideband", size=9.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(338, 224, "Low power across full band", size=9.5, fill=MUTED, anchor="middle"))

    # Top-Right: TDMA Time Slots (3-82M4)
    parts.append(panel(468, 72, 428, 180, "2. TDMA Time Division Multiple Access (3-82M4)", "Multiple calls share one RF channel in separate time slots"))
    slots = [("Call 1", ACCENT), ("Call 2", TEAL), ("Call 3", AMBER), ("Call 4", ACCENT)]
    sx = 492
    for lbl, col in slots:
        parts.append(f'  <rect x="{sx}" y="144" width="90" height="52" rx="5" fill="{BG}" stroke="{col}" stroke-width="2"/>')
        parts.append(text(sx + 45, 174, lbl, size=11.5, weight="700", fill=col, anchor="middle"))
        sx += 96
    parts.append(text(682, 222, "Sequential repeating time slots →", size=11, fill=MUTED, anchor="middle"))

    # Bottom-Left: PCS Call Separation (3-82M6)
    parts.append(panel(24, 268, 428, 170, "3. PCS Digital Techniques (3-82M6)", "Two most-used Personal Communications Service methods"))
    parts.append(f'  <rect x="48" y="330" width="180" height="82" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(138, 362, "CDMA", size=16, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(138, 382, "Code Division", size=10.5, fill=INK, anchor="middle"))
    parts.append(text(138, 398, "Unique spreading codes", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(f'  <rect x="248" y="330" width="180" height="82" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(text(338, 362, "GSM", size=16, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(338, 382, "TDMA Time Slots", size=10.5, fill=INK, anchor="middle"))
    parts.append(text(338, 398, "Shared channel slots", size=9.5, fill=MUTED, anchor="middle"))

    # Bottom-Right: ITU Emission J3E (3-82M5)
    parts.append(panel(468, 268, 428, 170, "4. ITU Emission J3E — SSB Voice (3-82M5)", "Suppressed carrier + single analog voice sideband"))
    parts.append(f'  <rect x="492" y="324" width="380" height="62" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.5"/>')
    parts.append(f'  <line x1="650" y1="336" x2="650" y2="378" stroke="{MUTED}" stroke-width="2" stroke-dasharray="4 3"/>')
    parts.append(f'  <polygon points="668,378 684,344 748,344 764,378" fill="{AMBER}" opacity="0.28" stroke="{AMBER}" stroke-width="1.8"/>')
    parts.append(text(612, 353, "Carrier", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(text(612, 366, "(suppressed)", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(text(716, 364, "USB Voice", size=10.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(682, 408, "J = SSB supp. carrier  •  3 = 1 analog ch  •  E = telephony", size=10.5, weight="700", fill=INK, anchor="middle"))

    return svg_doc(
        w, h,
        "Modern Transmission Methods: Spread Spectrum, TDMA, PCS and J3E",
        "2x2 diagram comparing FHSS and DSSS spread spectrum, TDMA sequential time slots, PCS CDMA/GSM standards, and J3E single-sideband voice emission.",
        "\n".join(parts),
        marker_prefix="e3k82",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
