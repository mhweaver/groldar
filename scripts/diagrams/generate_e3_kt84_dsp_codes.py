"""Generate SVG diagram for Element 3 Key Topic 84: Signal Processing, Software and Codes."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt84" / "sdr-dsp-dsc-sitor-gsm.svg"


def build() -> str:
    w, h = 920, 480
    parts = [
        text(24, 34, "SDR, DSP Boundaries, GMDSS-DSC, SITOR 7-Bit & GSM TDM", size=17, weight="700"),
        text(24, 54, "Software Defined Radio, maritime error-control coding, and time-division multiplexing (3-84M1–3-84M6).", size=12, fill=MUTED),
    ]

    # Top-Left: SDR & DSP (3-84M1, M2)
    parts.append(panel(24, 72, 428, 184, "1. SDR & DSP Scope (3-84M1, M2)", "SDR = Software Defined Radio"))
    parts.append(f'  <rect x="44" y="132" width="186" height="98" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.6"/>')
    parts.append(text(137, 154, "DSP Controls:", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(58, 176, "✓ Frequency", size=10.5, fill=INK))
    parts.append(text(58, 195, "✓ Modulation", size=10.5, fill=INK))
    parts.append(text(58, 214, "✓ Detection / Filtering", size=10.5, fill=INK))
    parts.append(f'  <rect x="246" y="132" width="186" height="98" rx="6" fill="{BG}" stroke="{RED}" stroke-width="1.6"/>')
    parts.append(text(339, 154, "Outside DSP:", size=11, weight="700", fill=RED, anchor="middle"))
    parts.append(text(339, 182, "✗ Does NOT control SWR", size=10.5, weight="700", fill=RED, anchor="middle"))
    parts.append(text(339, 202, "(Physical antenna/coax", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(text(339, 216, "impedance mismatch)", size=9.5, fill=MUTED, anchor="middle"))

    # Top-Right: GMDSS-DSC 10-Bit Code (3-84M3)
    parts.append(panel(468, 72, 428, 184, "2. GMDSS-DSC 10-Bit Code (3-84M3)", "7 data bits first + 3 error-correcting bits follow"))
    bx = 492
    for i in range(10):
        is_ecc = i >= 7
        col = AMBER if is_ecc else ACCENT
        lbl = f"E{i-6}" if is_ecc else f"D{i}"
        parts.append(f'  <rect x="{bx}" y="142" width="34" height="44" rx="4" fill="{BG}" stroke="{col}" stroke-width="1.8"/>')
        parts.append(text(bx + 17, 169, lbl, size=10.5, weight="700", fill=col, anchor="middle", mono=True))
        bx += 38
    parts.append(text(625, 212, "7 Data Bits (first)", size=10.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(814, 212, "3 ECC Bits", size=10.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(682, 236, "10-bit self-checking error-correcting format", size=10.5, fill=MUTED, anchor="middle"))

    # Bottom-Left: SITOR 7-Bit Constant-Ratio (3-84M4, M5)
    parts.append(panel(24, 272, 428, 184, "3. SITOR-A/B 7-Bit Code (3-84M4, M5)", "Every character has exactly 4 zeros & 3 ones"))
    bits = ["0", "0", "0", "0", "1", "1", "1"]
    bx = 58
    for i, b in enumerate(bits):
        col = ACCENT if b == "0" else TEAL
        parts.append(f'  <rect x="{bx}" y="338" width="46" height="48" rx="4" fill="{BG}" stroke="{col}" stroke-width="1.8"/>')
        parts.append(text(bx + 23, 369, b, size=18, weight="700", fill=col, anchor="middle", mono=True))
        bx += 52
    parts.append(text(162, 412, "4 Zeros (spaces)", size=10.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(344, 412, "3 Ones (marks)", size=10.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(238, 436, "Idle Signal (a) = 0000111 = FEC Phasing Signal 1 (3-84M5)", size=10.5, weight="700", fill=INK, anchor="middle"))

    # Bottom-Right: GSM Time Division Multiplex (3-84M6)
    parts.append(panel(468, 272, 428, 184, "4. GSM Time Division Multiplex (3-84M6)", "Shares 1 RF channel across 8 repeating time slots"))
    sx = 492
    for i in range(1, 9):
        col = TEAL if i % 2 == 0 else ACCENT
        parts.append(f'  <rect x="{sx}" y="346" width="44" height="52" rx="4" fill="{BG}" stroke="{col}" stroke-width="1.6"/>')
        parts.append(text(sx + 22, 376, f"S{i}", size=11, weight="700", fill=col, anchor="middle", mono=True))
        sx += 48
    parts.append(text(682, 426, "Single RF carrier sliced sequentially into 8 time slots", size=11, fill=MUTED, anchor="middle"))

    return svg_doc(
        w, h,
        "SDR, DSP Boundaries, GMDSS-DSC, SITOR 7-Bit and GSM TDM",
        "2x2 diagram showing SDR/DSP scope, 10-bit GMDSS-DSC error-correcting code, 7-bit SITOR constant-ratio code (4 zeros, 3 ones), and GSM 8-slot time division multiplex.",
        "\n".join(parts),
        marker_prefix="e3k84",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
