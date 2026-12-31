#!/usr/bin/env python3
"""Generate Series vs. Parallel R-L-C Resonance SVG for E3 KT 29."""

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

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt29/series-vs-parallel-resonance.svg"


def build() -> str:
    W, H = 960, 500
    parts = [
        text(480, 30, "Series vs. Parallel R-L-C Resonance", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "Impedance curves, circulating current, voltage rise, and phase alignment at resonant frequency fᵣ", size=12, fill=MUTED, anchor="middle"),
        panel(24, 66, 444, 360, "Series R-L-C at Resonance", "Z_min ≈ R (Minimum)  •  Line Current I = Maximum"),
        panel(492, 66, 444, 360, "Parallel R-L-C Tank at Resonance", "Z_max ≈ R_parallel (Maximum)  •  Line Current = Minimum"),
    ]

    # --- LEFT PANEL: SERIES SCHEMATIC ---
    # Source loop
    sx, sy = 64, 175
    parts.append(f'  <circle cx="{sx}" cy="{sy}" r="18" fill="{BG}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(text(sx, sy + 4, "~", size=18, weight="600", fill=INK, anchor="middle"))
    parts.append(text(sx, sy + 32, "E_applied", size=10.5, weight="600", fill=MUTED, anchor="middle", mono=True))
    # Top rail from source to R, L, C
    parts.append(f'  <path d="M {sx} {sy-18} L {sx} 135 L 122 135" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    # Resistor R
    rx = 122
    parts.append(f'  <path d="M {rx} 135 l 6 -9 l 10 18 l 10 -18 l 10 18 l 10 -18 l 6 9" fill="none" stroke="{ACCENT}" stroke-width="2"/>')
    parts.append(text(rx + 26, 120, "R", size=12, weight="700", fill=ACCENT, anchor="middle"))
    # Wire to Inductor L
    parts.append(f'  <line x1="{rx+52}" y1="135" x2="218" y2="135" stroke="{INK}" stroke-width="1.8"/>')
    lx = 218
    parts.append(f'  <path d="M {lx} 135 a 9 9 0 0 1 18 0 a 9 9 0 0 1 18 0 a 9 9 0 0 1 18 0 a 9 9 0 0 1 18 0" fill="none" stroke="{AMBER}" stroke-width="2"/>')
    parts.append(text(lx + 36, 120, "L (X_L)", size=12, weight="700", fill=AMBER, anchor="middle"))
    # Wire to Capacitor C
    parts.append(f'  <line x1="{lx+72}" y1="135" x2="342" y2="135" stroke="{INK}" stroke-width="1.8"/>')
    cx = 342
    parts.append(f'  <line x1="{cx}" y1="121" x2="{cx}" y2="149" stroke="{TEAL}" stroke-width="2.4"/>')
    parts.append(f'  <line x1="{cx+12}" y1="121" x2="{cx+12}" y2="149" stroke="{TEAL}" stroke-width="2.4"/>')
    parts.append(text(cx + 6, 114, "C (X_C)", size=12, weight="700", fill=TEAL, anchor="middle"))
    # Return path
    parts.append(f'  <path d="M {cx+12} 135 L 424 135 L 424 205 L {sx} 205 L {sx} {sy+18}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    # Current arrow on bottom wire
    parts.append(f'  <line x1="280" y1="205" x2="210" y2="205" stroke="{RED}" stroke-width="2.2" marker-end="url(#e3k29-arr-red)"/>')
    parts.append(text(245, 222, "I_max (Limited only by R)", size=10.5, weight="700", fill=RED, anchor="middle"))
    # Voltage rise badge
    parts.append(f'  <rect x="202" y="156" width="204" height="32" rx="5" fill="{BG}" stroke="{AMBER}" stroke-width="1.2"/>')
    parts.append(text(304, 170, "V_L & V_C can EXCEED E_applied", size=10.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(304, 183, "(Resonance Voltage Rise • X_L = X_C)", size=9.5, fill=MUTED, anchor="middle"))

    # --- LEFT PANEL: SERIES RESPONSE PLOT ---
    px, py, pw, ph = 70, 260, 368, 130
    parts.append(f'  <line x1="{px}" y1="{py+ph}" x2="{px+pw}" y2="{py+ph}" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'  <line x1="{px}" y1="{py}" x2="{px}" y2="{py+ph}" stroke="{INK}" stroke-width="1.4"/>')
    # Dashed f_r line
    frx = px + pw // 2
    parts.append(f'  <line x1="{frx}" y1="{py}" x2="{frx}" y2="{py+ph}" stroke="{GRID}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    parts.append(text(frx, py + ph + 16, "fᵣ = 1 / (2π√LC)", size=11, weight="700", fill=INK, anchor="middle", mono=True))
    parts.append(text(px + pw - 4, py + ph + 16, "Frequency →", size=10, fill=MUTED, anchor="end"))
    # Impedance |Z| valley (accent)
    parts.append(
        f'  <path d="M {px+10} {py+18} C {px+110} {py+26}, {frx-45} {py+108}, {frx} {py+108} '
        f'C {frx+45} {py+108}, {px+pw-110} {py+26}, {px+pw-10} {py+18}" '
        f'fill="none" stroke="{ACCENT}" stroke-width="2.6"/>'
    )
    parts.append(text(px + 28, py + 15, "|Z| (Ohms)", size=10.5, weight="700", fill=ACCENT))
    parts.append(text(frx + 10, py + 116, "Z_min ≈ R", size=10, weight="700", fill=ACCENT))
    # Current I peak (teal)
    parts.append(
        f'  <path d="M {px+10} {py+116} C {px+120} {py+114}, {frx-38} {py+16}, {frx} {py+16} '
        f'C {frx+38} {py+16}, {px+pw-120} {py+114}, {px+pw-10} {py+116}" '
        f'fill="none" stroke="{TEAL}" stroke-width="2.6"/>'
    )
    parts.append(text(frx, py - 6, "I_max", size=11, weight="700", fill=TEAL, anchor="middle"))

    # --- RIGHT PANEL: PARALLEL SCHEMATIC ---
    sx2, sy2 = 540, 170
    parts.append(f'  <circle cx="{sx2}" cy="{sy2}" r="18" fill="{BG}" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(text(sx2, sy2 + 4, "~", size=18, weight="600", fill=INK, anchor="middle"))
    parts.append(text(sx2, sy2 + 32, "Source", size=10.5, weight="600", fill=MUTED, anchor="middle"))
    # Top & bottom rails
    parts.append(f'  <path d="M {sx2} {sy2-18} L {sx2} 126 L 860 126" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    parts.append(f'  <path d="M {sx2} {sy2+18} L {sx2} 214 L 860 214" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    # Source line current arrow (minimum)
    parts.append(f'  <line x1="572" y1="126" x2="626" y2="126" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e3k29-arr-teal)"/>')
    parts.append(text(602, 117, "I_line = MIN", size=10, weight="700", fill=TEAL, anchor="middle"))
    # Branch R
    bx_r = 665
    parts.append(f'  <line x1="{bx_r}" y1="126" x2="{bx_r}" y2="146" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'  <path d="M {bx_r} 146 l -8 6 l 16 8 l -16 8 l 16 8 l -16 8 l 8 6" fill="none" stroke="{ACCENT}" stroke-width="2"/>')
    parts.append(f'  <line x1="{bx_r}" y1="190" x2="{bx_r}" y2="214" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(text(bx_r - 22, 174, "R", size=12, weight="700", fill=ACCENT, anchor="middle"))
    # Branch L
    bx_l = 745
    parts.append(f'  <line x1="{bx_l}" y1="126" x2="{bx_l}" y2="140" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'  <path d="M {bx_l} 140 a 7.5 7.5 0 0 1 0 15 a 7.5 7.5 0 0 1 0 15 a 7.5 7.5 0 0 1 0 15 a 7.5 7.5 0 0 1 0 15" fill="none" stroke="{AMBER}" stroke-width="2"/>')
    parts.append(f'  <line x1="{bx_l}" y1="200" x2="{bx_l}" y2="214" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(text(bx_l - 18, 174, "L", size=12, weight="700", fill=AMBER, anchor="middle"))
    # Branch C
    bx_c = 845
    parts.append(f'  <line x1="{bx_c}" y1="126" x2="{bx_c}" y2="164" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="{bx_c-13}" y1="164" x2="{bx_c+13}" y2="164" stroke="{TEAL}" stroke-width="2.4"/>')
    parts.append(f'  <line x1="{bx_c-13}" y1="176" x2="{bx_c+13}" y2="176" stroke="{TEAL}" stroke-width="2.4"/>')
    parts.append(f'  <line x1="{bx_c}" y1="176" x2="{bx_c}" y2="214" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(text(bx_c + 22, 174, "C", size=12, weight="700", fill=TEAL, anchor="middle"))
    # Circulating current arrows between L and C
    parts.append(f'  <path d="M 768 148 Q 795 133 822 148" fill="none" stroke="{RED}" stroke-width="2.1" marker-end="url(#e3k29-arr-red)"/>')
    parts.append(f'  <path d="M 822 192 Q 795 207 768 192" fill="none" stroke="{RED}" stroke-width="2.1" marker-end="url(#e3k29-arr-red)"/>')
    parts.append(text(795, 168, "I_circ", size=10, weight="700", fill=RED, anchor="middle"))
    parts.append(text(795, 180, "= MAX", size=10, weight="700", fill=RED, anchor="middle"))
    parts.append(text(755, 232, "Internal Circulating Current = MAXIMUM", size=10.5, weight="700", fill=RED, anchor="middle"))

    # --- RIGHT PANEL: PARALLEL RESPONSE PLOT ---
    px2, py2, pw2, ph2 = 538, 260, 368, 130
    parts.append(f'  <line x1="{px2}" y1="{py2+ph2}" x2="{px2+pw2}" y2="{py2+ph2}" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'  <line x1="{px2}" y1="{py2}" x2="{px2}" y2="{py2+ph2}" stroke="{INK}" stroke-width="1.4"/>')
    frx2 = px2 + pw2 // 2
    parts.append(f'  <line x1="{frx2}" y1="{py2}" x2="{frx2}" y2="{py2+ph2}" stroke="{GRID}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    parts.append(text(frx2, py2 + ph2 + 16, "fᵣ = 1 / (2π√LC)", size=11, weight="700", fill=INK, anchor="middle", mono=True))
    parts.append(text(px2 + pw2 - 4, py2 + ph2 + 16, "Frequency →", size=10, fill=MUTED, anchor="end"))
    # Impedance |Z| peak (accent)
    parts.append(
        f'  <path d="M {px2+10} {py2+114} C {px2+120} {py2+112}, {frx2-38} {py2+16}, {frx2} {py2+16} '
        f'C {frx2+38} {py2+16}, {px2+pw2-120} {py2+112}, {px2+pw2-10} {py2+114}" '
        f'fill="none" stroke="{ACCENT}" stroke-width="2.6"/>'
    )
    parts.append(text(frx2, py2 - 6, "Z_max ≈ R_parallel", size=11, weight="700", fill=ACCENT, anchor="middle"))
    # Line current I dip (teal)
    parts.append(
        f'  <path d="M {px2+10} {py2+24} C {px2+110} {py2+30}, {frx2-45} {py2+108}, {frx2} {py2+108} '
        f'C {frx2+45} {py2+108}, {px2+pw2-110} {py2+30}, {px2+pw2-10} {py2+24}" '
        f'fill="none" stroke="{TEAL}" stroke-width="2.6"/>'
    )
    parts.append(text(px2 + 24, py2 + 19, "I_line (source)", size=10.5, weight="700", fill=TEAL))
    parts.append(text(frx2 + 12, py2 + 116, "I_line Min", size=10, weight="700", fill=TEAL))

    # --- SHARED BOTTOM BANNER ---
    parts.append(f'  <rect x="24" y="442" width="912" height="40" rx="8" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>')
    parts.append(text(480, 467, "At Resonance (X_L = X_C): Voltage and Current are IN PHASE  (θ = 0°,  Power Factor = 1.0)", size=13.5, weight="700", fill=TEAL, anchor="middle"))

    return svg_doc(
        W, H,
        "Series vs. Parallel R-L-C Resonance",
        "Comparison of series R-L-C (minimum Z, maximum I, voltage rise) and parallel R-L-C tank (maximum Z, minimum line current, maximum circulating current) at resonance.",
        "\n".join(parts),
        marker_prefix="e3k29",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
