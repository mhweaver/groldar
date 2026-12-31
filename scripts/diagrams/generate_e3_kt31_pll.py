#!/usr/bin/env python3
"""Generate PLL vs. DDS & Unfiltered Mixer Products SVG for E3 KT 31."""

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
    RED,
    SURFACE,
    TEAL,
    panel,
    svg_doc,
    text,
)

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt31/pll-vs-dds-and-mixer.svg"


def box(x: float, y: float, w: float, h: float, line1: str, line2: str = "", stroke: str = ACCENT) -> str:
    cy = y + h / 2 + (4 if not line2 else -2)
    out = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{BG}" stroke="{stroke}" stroke-width="1.8"/>',
        text(x + w / 2, cy, line1, size=10.5, weight="700", fill=INK, anchor="middle"),
    ]
    if line2:
        out.append(text(x + w / 2, y + h / 2 + 12, line2, size=9.5, fill=MUTED, anchor="middle"))
    return "\n".join(out)


def build() -> str:
    W, H = 960, 480
    parts = [
        text(480, 30, "PLL vs. DDS Synthesizers & Unfiltered Mixer Products", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "Closed-loop varactor PLL servo, digital phase-accumulator DDS, and the four frequencies at an unfiltered mixer output", size=12, fill=MUTED, anchor="middle"),
        panel(24, 66, 444, 212, "Phase-Locked Loop (PLL) Servo", "Varactor-tuned VCO locked to a stable reference"),
        panel(492, 66, 444, 212, "Direct Digital Synthesizer (DDS)", "Digital sine synthesis directly from a clock reference"),
        panel(24, 294, 912, 164, "Unfiltered RF Mixer Output Spectrum", "Two input frequencies (f₁ and f₂) produce four primary outputs simultaneously"),
    ]

    # --- TOP-LEFT: PLL ---
    parts.append(box(42, 134, 78, 44, "Ref Std", "(XTAL)", TEAL))
    parts.append(box(144, 134, 86, 44, "Phase", "Detector", ACCENT))
    parts.append(box(254, 134, 78, 44, "Low-Pass", "Filter", ACCENT))
    parts.append(box(356, 134, 88, 44, "VCO", "(Varactor)", AMBER))
    parts.append(f'  <line x1="120" y1="156" x2="142" y2="156" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e3k31-arr-accent)"/>')
    parts.append(f'  <line x1="230" y1="156" x2="252" y2="156" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e3k31-arr-accent)"/>')
    parts.append(f'  <line x1="332" y1="156" x2="354" y2="156" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e3k31-arr-accent)"/>')
    # Output f_out
    parts.append(f'  <line x1="444" y1="156" x2="462" y2="156" stroke="{TEAL}" stroke-width="2"/>')
    parts.append(text(452, 146, "f_out", size=9.5, weight="700", fill=TEAL, anchor="middle", mono=True))
    # Feedback path
    parts.append(f'  <path d="M 400 178 L 400 212 L 187 212 L 187 180" fill="none" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e3k31-arr-amber)"/>')
    parts.append(text(294, 206, "Feedback (÷N in programmable PLL)", size=9.5, weight="600", fill=AMBER, anchor="middle"))
    # Impurity badge
    parts.append(f'  <rect x="42" y="232" width="402" height="30" rx="5" fill="{BG}" stroke="{AMBER}" stroke-width="1.2"/>')
    parts.append(text(243, 251, "PLL Spectral Impurity = Broadband Phase Noise (around carrier)", size=11, weight="700", fill=AMBER, anchor="middle"))

    # --- TOP-RIGHT: DDS ---
    parts.append(box(510, 134, 96, 44, "Phase", "Accumulator", ACCENT))
    parts.append(box(628, 134, 86, 44, "Sine", "Look-Up", ACCENT))
    parts.append(box(736, 134, 70, 44, "DAC", "Analog", AMBER))
    parts.append(box(828, 134, 86, 44, "Low-Pass", "Filter", TEAL))
    parts.append(f'  <line x1="606" y1="156" x2="626" y2="156" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e3k31-arr-accent)"/>')
    parts.append(f'  <line x1="714" y1="156" x2="734" y2="156" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e3k31-arr-accent)"/>')
    parts.append(f'  <line x1="806" y1="156" x2="826" y2="156" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e3k31-arr-teal)"/>')
    # Clock input
    parts.append(text(558, 196, "↑ Fixed Reference Clock", size=9.5, weight="600", fill=MUTED, anchor="middle"))
    parts.append(text(714, 212, "Key DDS Core Block: Phase Comparator / Accumulator", size=10, weight="600", fill=ACCENT, anchor="middle"))
    # Impurity badge
    parts.append(f'  <rect x="510" y="232" width="404" height="30" rx="5" fill="{BG}" stroke="{RED}" stroke-width="1.2"/>')
    parts.append(text(712, 251, "DDS Spectral Impurity = Spurs at Discrete Frequencies", size=11, weight="700", fill=RED, anchor="middle"))

    # --- BOTTOM: MIXER PRODUCTS ---
    # Mini mixer block on left
    parts.append(f'  <circle cx="136" cy="390" r="28" fill="{BG}" stroke="{ACCENT}" stroke-width="2.2"/>')
    parts.append(f'  <line x1="117" y1="371" x2="155" y2="409" stroke="{ACCENT}" stroke-width="2"/>')
    parts.append(f'  <line x1="155" y1="371" x2="117" y2="409" stroke="{ACCENT}" stroke-width="2"/>')
    parts.append(f'  <line x1="60" y1="376" x2="108" y2="376" stroke="{INK}" stroke-width="1.8" marker-end="url(#e3k31-arr-accent)"/>')
    parts.append(f'  <line x1="60" y1="404" x2="108" y2="404" stroke="{INK}" stroke-width="1.8" marker-end="url(#e3k31-arr-accent)"/>')
    parts.append(text(52, 380, "f₁", size=12, weight="700", fill=INK, anchor="end", mono=True))
    parts.append(text(52, 408, "f₂", size=12, weight="700", fill=INK, anchor="end", mono=True))
    parts.append(f'  <line x1="164" y1="390" x2="218" y2="390" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e3k31-arr-teal)"/>')
    # Spectrum axes
    ax, ay, aw, ah = 240, 344, 668, 86
    parts.append(f'  <line x1="{ax}" y1="{ay+ah}" x2="{ax+aw}" y2="{ay+ah}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="{ax}" y1="{ay}" x2="{ax}" y2="{ay+ah}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(text(ax + aw - 4, ay + ah + 16, "Frequency →", size=10.5, fill=MUTED, anchor="end"))
    # Four spectral spikes
    spikes = [
        (ax + 115, ay + 24, "f₁ − f₂", "Difference", TEAL),
        (ax + 265, ay + 36, "f₂", "Input 2", ACCENT),
        (ax + 405, ay + 36, "f₁", "Input 1", ACCENT),
        (ax + 555, ay + 24, "f₁ + f₂", "Sum", AMBER),
    ]
    for sx, top, lbl, sub, col in spikes:
        parts.append(f'  <line x1="{sx}" y1="{ay+ah}" x2="{sx}" y2="{top}" stroke="{col}" stroke-width="4.5" stroke-linecap="round"/>')
        parts.append(text(sx, top - 8, lbl, size=12, weight="700", fill=col, anchor="middle", mono=True))
        parts.append(text(sx, ay + ah + 16, sub, size=10, fill=MUTED, anchor="middle"))

    return svg_doc(
        W, H,
        "PLL vs. DDS Synthesizers and Unfiltered Mixer Products",
        "Block diagrams comparing a varactor-tuned PLL and a DDS synthesizer alongside the four output products of an unfiltered RF mixer.",
        "\n".join(parts),
        marker_prefix="e3k31",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
