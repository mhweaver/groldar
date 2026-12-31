"""Generate SVG diagram for Element 3 Key Topic 75: Test Equipment."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt75" / "bench-test-equipment-suite.svg"


def build() -> str:
    w, h = 920, 480
    parts = [
        text(24, 34, "Commercial Radio Test Bench Equipment Suite", size=17, weight="700"),
        text(24, 54, "Frequency counter & rubidium standard, analog wattmeter accuracy, SINAD meter, and EMI hunting (3-75L1–3-75L6).", size=12, fill=MUTED),
    ]

    # Top-Left: Frequency Counter & Rubidium Standard (3-75L1, L2, L5)
    parts.append(panel(24, 72, 428, 184, "1. Frequency Counter & Rubidium Ref (3-75L1, L2, L5)", "Measures frequency (f = 1/T) or period (T) with atomic stability"))
    parts.append(f'  <rect x="48" y="138" width="152" height="62" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(124, 162, "Rubidium Standard", size=11.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(124, 179, "Portable atomic", size=10, fill=MUTED, anchor="middle"))
    parts.append(text(124, 193, "time base (3-75L5)", size=10, fill=MUTED, anchor="middle"))
    parts.append(f'  <line x1="200" y1="169" x2="254" y2="169" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k75-arr-accent)"/>')
    parts.append(text(227, 160, "10 MHz", size=9.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(f'  <rect x="260" y="138" width="168" height="62" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(text(344, 162, "Frequency Counter", size=11.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(344, 180, "156.800000 MHz", size=11, weight="700", fill=INK, anchor="middle", mono=True))
    parts.append(text(344, 194, "Measures f or T (3-75L1, L2)", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(text(238, 228, "f = 1 / T   •   More accurate than analog dial calibration", size=11, fill=MUTED, anchor="middle"))

    # Top-Right: Analog Wattmeter Upper-1/3 Scale (3-75L4)
    parts.append(panel(468, 72, 428, 184, "2. Analog Wattmeter Accuracy (3-75L4)", "Use the upper 1/3 of full scale for best accuracy"))
    # Arc from 0 to 100 W
    parts.append(f'  <path d="M 556 218 A 126 126 0 0 1 736 105" fill="none" stroke="{AMBER}" stroke-width="14" stroke-linecap="butt" opacity="0.45"/>')
    parts.append(f'  <path d="M 736 105 A 126 126 0 0 1 808 218" fill="none" stroke="{TEAL}" stroke-width="16" stroke-linecap="butt"/>')
    parts.append(f'  <line x1="682" y1="218" x2="770" y2="146" stroke="{TEAL}" stroke-width="3" marker-end="url(#e3k75-arr-teal)"/>')
    parts.append(f'  <circle cx="682" cy="218" r="6" fill="{INK}"/>')
    parts.append(text(552, 236, "0 W", size=10.5, fill=MUTED, anchor="middle"))
    parts.append(text(628, 154, "Lower 2/3:", size=10.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(628, 169, "larger % error", size=10, fill=AMBER, anchor="middle"))
    parts.append(text(792, 126, "Upper 1/3", size=11.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(792, 141, "(67–100 W)", size=10, fill=TEAL, anchor="middle"))
    parts.append(text(812, 236, "100 W", size=10.5, fill=MUTED, anchor="middle"))

    # Bottom-Left: SINAD Meter Internals (3-75L6)
    parts.append(panel(24, 272, 428, 184, "3. SINAD Meter Block Diagram (3-75L6)", "dB AF voltmeter with sharp 1,000 Hz bandstop notch filter"))
    parts.append(f'  <rect x="44" y="346" width="98" height="58" rx="6" fill="{BG}" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(text(93, 372, "RX Audio", size=11, weight="700", fill=INK, anchor="middle"))
    parts.append(text(93, 388, "1 kHz + Noise", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(f'  <line x1="142" y1="375" x2="170" y2="375" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k75-arr-accent)"/>')
    parts.append(f'  <rect x="174" y="346" width="122" height="58" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.8"/>')
    parts.append(text(235, 370, "1,000 Hz Notch", size=11, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(235, 386, "Rejects tone", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(f'  <line x1="296" y1="375" x2="324" y2="375" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k75-arr-teal)"/>')
    parts.append(f'  <rect x="328" y="346" width="106" height="58" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(text(381, 370, "AF Voltmeter", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(381, 386, "Calibrated in dB", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(text(238, 430, "Compares (S + N + D) with tone notched out (N + D)", size=11, fill=MUTED, anchor="middle"))

    # Bottom-Right: Portable AM Receiver EMI Sniffer (3-75L3)
    parts.append(panel(468, 272, 428, 184, "4. Hunting EMI / Noise Sources (3-75L3)", "Portable AM receiver with directional ferrite loopstick"))
    # Noise source box
    parts.append(f'  <rect x="504" y="338" width="110" height="72" rx="6" fill="{BG}" stroke="{RED}" stroke-width="1.8"/>')
    parts.append(text(559, 368, "Power Panel", size=11, weight="700", fill=RED, anchor="middle"))
    parts.append(text(559, 384, "or Arcing Relay", size=10, fill=MUTED, anchor="middle"))
    parts.append(text(559, 399, "(Broadband EMI)", size=9.5, fill=RED, anchor="middle"))
    # Radiating arcs
    for r in (20, 38, 56):
        parts.append(f'  <path d="M {624 + r * 0.6} {374 - r * 0.65} A {r} {r} 0 0 1 {624 + r * 0.6} {374 + r * 0.65}" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    # Portable AM RX
    parts.append(f'  <rect x="720" y="338" width="144" height="72" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(792, 368, "Portable AM RX", size=11.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(792, 385, "Tuned off-station", size=10, fill=MUTED, anchor="middle"))
    parts.append(text(792, 400, "Directional null/peak", size=9.5, fill=TEAL, anchor="middle"))
    parts.append(text(682, 434, "Best low-cost tool for locating broadband RFI/EMI", size=11, fill=MUTED, anchor="middle"))

    return svg_doc(
        w, h,
        "Commercial Radio Test Bench Equipment Suite",
        "2x2 diagram showing rubidium-referenced frequency counter, analog wattmeter upper one-third accuracy scale, SINAD meter with 1000 Hz notch filter, and portable AM EMI receiver.",
        "\n".join(parts),
        marker_prefix="e3k75",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
