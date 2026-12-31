#!/usr/bin/env python3
"""Generate RF Prescaler, BCD Weights & ADC/DAC Signal Chain SVG for E3 KT 40."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import (
    ACCENT,
    AMBER,
    BG,
    GRID,
    INK,
    MUTED,
    SURFACE,
    TEAL,
    panel,
    svg_doc,
    text,
)

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt40/prescaler-bcd-adc-dac.svg"


def box(x: float, y: float, w: float, h: float, l1: str, l2: str, col: str) -> str:
    return "\n".join([
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{BG}" stroke="{col}" stroke-width="1.8"/>',
        text(x + w / 2, y + h / 2 - 4, l1, size=11.5, weight="700", fill=INK, anchor="middle"),
        text(x + w / 2, y + h / 2 + 12, l2, size=9.8, fill=col, anchor="middle"),
    ])


def build() -> str:
    W, H = 960, 440
    parts = [
        text(480, 30, "Prescalers, Decade Counters, Binary/BCD & ADC/DAC", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "Frequency-counter divider chain, 4-bit binary place values (0010 = 2), and analog/digital conversion", size=12, fill=MUTED, anchor="middle"),
        panel(24, 66, 912, 146, "Frequency Counter Divider Chain", "Prescaler lowers microwave/VHF RF into a range that standard counters can handle"),
        panel(24, 228, 444, 186, "4-Bit Binary / BCD Weights", "Only digits 0 and 1 — example shows 0010 = TWO"),
        panel(492, 228, 444, 186, "ADC vs. DAC Signal Chain", "Bridging continuous analog audio/RF and digital logic"),
    ]

    # Top chain
    parts.append(box(52, 128, 166, 56, "High-Freq RF Input", "e.g., VHF / UHF / GHz", ACCENT))
    parts.append(f'  <line x1="218" y1="156" x2="256" y2="156" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k40-arr-accent)"/>')
    parts.append(box(260, 128, 186, 56, "Prescaler", "Divides high freq down", AMBER))
    parts.append(f'  <line x1="446" y1="156" x2="484" y2="156" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k40-arr-amber)"/>')
    parts.append(box(488, 128, 196, 56, "Decade Counter", "10 In → 1 Out (÷10)", TEAL))
    parts.append(f'  <line x1="684" y1="156" x2="722" y2="156" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k40-arr-teal)"/>')
    parts.append(box(726, 128, 182, 56, "BCD Display", "Binary Coded Decimal", ACCENT))

    # Bottom-left: 4-bit binary weights
    weights = [("8", "0", False), ("4", "0", False), ("2", "1", True), ("1", "0", False)]
    bx0 = 78
    for i, (wlbl, bit, hi) in enumerate(weights):
        bx = bx0 + i * 86
        col = TEAL if hi else GRID
        parts.append(text(bx + 34, 294, f"Weight {wlbl}", size=10.5, weight="700", fill=TEAL if hi else MUTED, anchor="middle"))
        parts.append(f'  <rect x="{bx}" y="302" width="68" height="58" rx="6" fill="{BG}" stroke="{col}" stroke-width="{"2.4" if hi else "1.4"}"/>')
        parts.append(text(bx + 34, 341, bit, size=28, weight="700", fill=TEAL if hi else INK, anchor="middle", mono=True))
    parts.append(text(246, 390, "0010₂  =  0×8 + 0×4 + 1×2 + 0×1  =  2₁₀", size=12, weight="700", fill=TEAL, anchor="middle", mono=True))

    # Bottom-right: ADC & DAC
    parts.append(box(518, 286, 114, 46, "Analog In", "Sine / Voice", AMBER))
    parts.append(f'  <line x1="632" y1="309" x2="660" y2="309" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k40-arr-accent)"/>')
    parts.append(box(664, 286, 108, 46, "ADC", "Analog → Dig", ACCENT))
    parts.append(f'  <line x1="772" y1="309" x2="800" y2="309" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k40-arr-accent)"/>')
    parts.append(box(804, 286, 108, 46, "Digital", "010110...", TEAL))

    parts.append(box(518, 350, 114, 46, "Digital In", "010110...", TEAL))
    parts.append(f'  <line x1="632" y1="373" x2="660" y2="373" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k40-arr-teal)"/>')
    parts.append(box(664, 350, 108, 46, "DAC", "Dig → Analog", TEAL))
    parts.append(f'  <line x1="772" y1="373" x2="800" y2="373" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k40-arr-teal)"/>')
    parts.append(box(804, 350, 108, 46, "Analog Out", "Audio / RF", AMBER))

    return svg_doc(
        W, H,
        "Prescalers, Decade Counters, Binary/BCD Weights, and ADC/DAC",
        "Frequency counter chain with prescaler and divide-by-10 decade counter, 4-bit binary place values showing 0010=2, and ADC vs DAC flow.",
        "\n".join(parts),
        marker_prefix="e3k40",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
