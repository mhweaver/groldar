#!/usr/bin/env python3
"""Generate Closed-Loop Op-Amp vs. Open-Loop Comparator SVG for E3 KT 30."""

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

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt30/opamp-feedback-and-comparator.svg"


def build() -> str:
    W, H = 960, 470
    parts = [
        text(480, 30, "Closed-Loop Inverting Op-Amp vs. Open-Loop Comparator", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "How external negative feedback controls linear gain — and what happens when feedback is removed", size=12, fill=MUTED, anchor="middle"),
        panel(24, 66, 444, 330, "Closed-Loop Inverting Op-Amp", "External negative feedback (Output → − Input)"),
        panel(492, 66, 444, 330, "Open-Loop Comparator", "No feedback resistor (Maximum open-loop gain)"),
    ]

    # --- LEFT: INVERTING OP-AMP ---
    # Op-amp triangle
    tx, ty = 225, 225
    parts.append(f'  <polygon points="{tx},{ty-48} {tx},{ty+48} {tx+92},{ty}" fill="{BG}" stroke="{ACCENT}" stroke-width="2.2"/>')
    parts.append(text(tx + 12, ty - 18, "−", size=18, weight="700", fill=INK))
    parts.append(text(tx + 12, ty + 24, "+", size=16, weight="700", fill=INK))
    # Inverting input line + R_in
    parts.append(f'  <line x1="78" y1="{ty-24}" x2="112" y2="{ty-24}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'  <rect x="112" y="{ty-33}" width="52" height="18" rx="2" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(138, ty - 40, "R_in", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True))
    parts.append(f'  <line x1="164" y1="{ty-24}" x2="{tx}" y2="{ty-24}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'  <circle cx="192" cy="{ty-24}" r="3.5" fill="{INK}"/>')
    # Non-inverting input to GND
    parts.append(f'  <path d="M {tx} {ty+24} L 185 {ty+24} L 185 {ty+56}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'  <line x1="173" y1="{ty+56}" x2="197" y2="{ty+56}" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'  <line x1="177" y1="{ty+62}" x2="193" y2="{ty+62}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'  <line x1="181" y1="{ty+68}" x2="189" y2="{ty+68}" stroke="{INK}" stroke-width="1.6"/>')
    # Output line
    parts.append(f'  <line x1="{tx+92}" y1="{ty}" x2="420" y2="{ty}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'  <circle cx="355" cy="{ty}" r="3.5" fill="{INK}"/>')
    # Feedback loop R_f
    parts.append(f'  <path d="M 355 {ty} L 355 138 L 296 138" fill="none" stroke="{TEAL}" stroke-width="2.2"/>')
    parts.append(f'  <rect x="236" y="128" width="60" height="20" rx="2" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2"/>')
    parts.append(text(266, 142, "R_f", size=11, weight="700", fill=TEAL, anchor="middle", mono=True))
    parts.append(f'  <path d="M 236 138 L 192 138 L 192 {ty-24}" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e3k30-arr-teal)"/>')
    parts.append(text(274, 118, "Negative Feedback Network", size=11, weight="700", fill=TEAL, anchor="middle"))
    # Input mini sine (positive-first)
    parts.append(text(62, ty - 20, "V_in", size=11, weight="700", fill=INK, anchor="middle", mono=True))
    parts.append(f'  <path d="M 40 {ty+20} Q 52 {ty+2} 64 {ty+20} T 88 {ty+20}" fill="none" stroke="{ACCENT}" stroke-width="2.2"/>')
    # Output mini sine (amplified, inverted negative-first)
    parts.append(text(412, ty - 12, "V_out", size=11, weight="700", fill=RED, anchor="middle", mono=True))
    parts.append(f'  <path d="M 378 {ty+34} Q 394 {ty+66} 410 {ty+34} T 442 {ty+34}" fill="none" stroke="{RED}" stroke-width="2.4"/>')
    # Caption box inside left panel
    parts.append(f'  <rect x="44" y="328" width="404" height="50" rx="6" fill="{BG}" stroke="{GRID}" stroke-width="1.2"/>')
    parts.append(text(246, 349, "180° Out of Phase  |  Gain = −R_f / R_in", size=12.5, weight="700", fill=ACCENT, anchor="middle", mono=True))
    parts.append(text(246, 367, "Closed-loop gain is set strictly by external feedback components", size=10.5, fill=MUTED, anchor="middle"))

    # --- RIGHT: OPEN-LOOP COMPARATOR ---
    cx, cy = 670, 225
    parts.append(f'  <polygon points="{cx},{cy-48} {cx},{cy+48} {cx+92},{cy}" fill="{BG}" stroke="{AMBER}" stroke-width="2.2"/>')
    parts.append(text(cx + 12, cy - 18, "+", size=16, weight="700", fill=INK))
    parts.append(text(cx + 12, cy + 24, "−", size=18, weight="700", fill=INK))
    # No feedback label
    parts.append(f'  <rect x="650" y="124" width="172" height="24" rx="12" fill="{BG}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    parts.append(text(736, 140, "NO Feedback (Open-Loop)", size=10.5, weight="700", fill=RED, anchor="middle"))
    # Inputs
    parts.append(f'  <line x1="560" y1="{cy-24}" x2="{cx}" y2="{cy-24}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(text(538, cy - 20, "V_in", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True))
    parts.append(f'  <line x1="560" y1="{cy+24}" x2="{cx}" y2="{cy+24}" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(text(536, cy + 28, "V_ref", size=11, weight="700", fill=AMBER, anchor="middle", mono=True))
    # Output line
    parts.append(f'  <line x1="{cx+92}" y1="{cy}" x2="825" y2="{cy}" stroke="{INK}" stroke-width="1.8"/>')
    # Binary rail-to-rail waveform
    wx, wy = 828, cy
    parts.append(
        f'  <path d="M {wx} {wy+22} L {wx+22} {wy+22} L {wx+22} {wy-26} L {wx+54} {wy-26} '
        f'L {wx+54} {wy+22} L {wx+82} {wy+22}" fill="none" stroke="{TEAL}" stroke-width="2.6"/>'
    )
    parts.append(text(wx + 38, wy - 33, "HIGH", size=9.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(wx + 68, wy + 36, "LOW", size=9.5, weight="700", fill=MUTED, anchor="middle"))
    # Caption box inside right panel
    parts.append(f'  <rect x="512" y="328" width="404" height="50" rx="6" fill="{BG}" stroke="{GRID}" stroke-width="1.2"/>')
    parts.append(text(714, 349, "V_in > V_ref → HIGH   |   V_in < V_ref → LOW", size=12, weight="700", fill=AMBER, anchor="middle", mono=True))
    parts.append(text(714, 367, "Saturates between supply rails for crisp binary comparison", size=10.5, fill=MUTED, anchor="middle"))

    # --- BOTTOM BADGE ---
    parts.append(f'  <rect x="24" y="412" width="912" height="40" rx="8" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>')
    parts.append(text(480, 437, "Active Op-Amp Audio Filter Advantage: Provides Voltage Gain (Eliminates Passive L-C Insertion Loss)", size=13, weight="700", fill=TEAL, anchor="middle"))

    return svg_doc(
        W, H,
        "Closed-Loop Inverting Op-Amp vs. Open-Loop Comparator",
        "Side-by-side comparison of an inverting op-amp with external negative feedback and an open-loop comparator without feedback.",
        "\n".join(parts),
        marker_prefix="e3k30",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
