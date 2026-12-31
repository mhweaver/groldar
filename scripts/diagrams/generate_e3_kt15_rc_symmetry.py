#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 15 (RC Time Constants-2)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt15"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def rc_series_parallel_symmetry() -> str:
    body = []
    body.append(s.text(440, 32, "RC Time Constant Symmetry: Single, Series, & Parallel", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "Identical factor changes in R_T and C_T cancel out — all three topologies yield the exact same τ", size=12, fill=s.MUTED, anchor="middle"))

    cols = [
        (24, "1. Single R & C", "Baseline topology", "R_T = 1 MΩ", "C_T = 220 µF", "τ = 1 × 220 = 220 s", s.ACCENT),
        (308, "2. Two in Series", "R doubles, C halves", "R_T = 2 MΩ  (×2)", "C_T = 110 µF  (÷2)", "τ = 2 × 110 = 220 s", s.TEAL),
        (592, "3. Two in Parallel", "R halves, C doubles", "R_T = 0.5 MΩ  (÷2)", "C_T = 440 µF  (×2)", "τ = 0.5 × 440 = 220 s", s.AMBER),
    ]

    for x, title, sub, rt, ct, tau, color in cols:
        body.append(s.panel(x, 72, 264, 340, title, sub))
        cx = x + 132

        # Mini schematic area y=126..266
        if title.startswith("1."):
            # Single loop: R on top, C on right
            body.append(f'  <rect x="{x+56}" y="150" width="152" height="100" fill="none" stroke="{s.INK}" stroke-width="2"/>')
            body.append(f'  <rect x="{cx-32}" y="140" width="64" height="20" fill="{s.SURFACE}"/>')
            body.append(f'  <polyline points="{cx-30},150 {cx-24},141 {cx-14},159 {cx-4},141 {cx+6},159 {cx+16},141 {cx+24},159 {cx+30},150" fill="none" stroke="{color}" stroke-width="2.3"/>')
            body.append(s.text(cx, 134, "1 MΩ", size=11, weight="700", fill=color, anchor="middle", mono=True))
            # Cap on right
            body.append(f'  <rect x="{x+196}" y="191" width="24" height="18" fill="{s.SURFACE}"/>')
            body.append(f'  <line x1="{x+196}" y1="194" x2="{x+220}" y2="194" stroke="{color}" stroke-width="2.6"/>')
            body.append(f'  <line x1="{x+196}" y1="206" x2="{x+220}" y2="206" stroke="{color}" stroke-width="2.6"/>')
            body.append(s.text(x+188, 204, "220 µF", size=10.5, weight="700", fill=color, anchor="end", mono=True))
            # Terminals
            body.append(f'  <circle cx="{x+56}" cy="184" r="4" fill="{s.SURFACE}" stroke="{s.INK}" stroke-width="2"/>')
            body.append(f'  <circle cx="{x+56}" cy="216" r="4" fill="{s.SURFACE}" stroke="{s.INK}" stroke-width="2"/>')
            body.append(f'  <rect x="{x+52}" y="188" width="8" height="24" fill="{s.SURFACE}"/>')

        elif title.startswith("2."):
            # Two R in series on top, two C in series on right
            body.append(f'  <rect x="{x+40}" y="150" width="184" height="100" fill="none" stroke="{s.INK}" stroke-width="2"/>')
            # R1 and R2
            for rx in (x + 86, x + 162):
                body.append(f'  <rect x="{rx-24}" y="140" width="48" height="20" fill="{s.SURFACE}"/>')
                body.append(f'  <polyline points="{rx-22},150 {rx-16},142 {rx-8},158 {rx},142 {rx+8},158 {rx+16},142 {rx+22},150" fill="none" stroke="{color}" stroke-width="2.2"/>')
                body.append(s.text(rx, 134, "1 MΩ", size=10, weight="700", fill=color, anchor="middle", mono=True))
            # C1 and C2
            for cy in (180, 222):
                body.append(f'  <rect x="{x+212}" y="{cy-6}" width="24" height="12" fill="{s.SURFACE}"/>')
                body.append(f'  <line x1="{x+212}" y1="{cy-4}" x2="{x+236}" y2="{cy-4}" stroke="{color}" stroke-width="2.4"/>')
                body.append(f'  <line x1="{x+212}" y1="{cy+4}" x2="{x+236}" y2="{cy+4}" stroke="{color}" stroke-width="2.4"/>')
                body.append(s.text(x+204, cy+4, "220 µF", size=9.5, weight="700", fill=color, anchor="end", mono=True))
            body.append(f'  <circle cx="{x+40}" cy="184" r="4" fill="{s.SURFACE}" stroke="{s.INK}" stroke-width="2"/>')
            body.append(f'  <circle cx="{x+40}" cy="216" r="4" fill="{s.SURFACE}" stroke="{s.INK}" stroke-width="2"/>')
            body.append(f'  <rect x="{x+36}" y="188" width="8" height="24" fill="{s.SURFACE}"/>')

        else:
            # All 4 branches in parallel across shared rails
            body.append(f'  <line x1="{x+32}" y1="150" x2="{x+232}" y2="150" stroke="{s.INK}" stroke-width="2"/>')
            body.append(f'  <line x1="{x+32}" y1="250" x2="{x+232}" y2="250" stroke="{s.INK}" stroke-width="2"/>')
            for bx in (x + 62, x + 114):
                body.append(f'  <line x1="{bx}" y1="150" x2="{bx}" y2="250" stroke="{s.INK}" stroke-width="1.8"/>')
                body.append(f'  <rect x="{bx-10}" y="176" width="20" height="48" fill="{s.SURFACE}"/>')
                body.append(f'  <polyline points="{bx},176 {bx-8},183 {bx+8},192 {bx-8},201 {bx+8},210 {bx-8},218 {bx},224" fill="none" stroke="{color}" stroke-width="2"/>')
                body.append(s.text(bx, 141, "1 MΩ", size=9.5, weight="700", fill=color, anchor="middle", mono=True))
            for bx in (x + 168, x + 216):
                body.append(f'  <line x1="{bx}" y1="150" x2="{bx}" y2="250" stroke="{s.INK}" stroke-width="1.8"/>')
                body.append(f'  <rect x="{bx-12}" y="192" width="24" height="16" fill="{s.SURFACE}"/>')
                body.append(f'  <line x1="{bx-11}" y1="195" x2="{bx+11}" y2="195" stroke="{color}" stroke-width="2.4"/>')
                body.append(f'  <line x1="{bx-11}" y1="205" x2="{bx+11}" y2="205" stroke="{color}" stroke-width="2.4"/>')
                body.append(s.text(bx, 141, "220µ", size=9.5, weight="700", fill=color, anchor="middle", mono=True))

        # Math box inside column
        body.append(f'  <rect x="{x+20}" y="278" width="224" height="114" rx="7" fill="{s.BG}" stroke="{color}" stroke-width="1.6"/>')
        body.append(s.text(cx, 304, rt, size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
        body.append(s.text(cx, 328, ct, size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
        body.append(f'  <line x1="{x+38}" y1="344" x2="{x+226}" y2="344" stroke="{s.GRID}" stroke-width="1.2"/>')
        body.append(s.text(cx, 369, tau, size=13, weight="700", fill=color, anchor="middle", mono=True))

    # Footer bar
    body.append(f'  <rect x="24" y="424" width="832" height="28" rx="6" fill="{s.SURFACE}" stroke="{s.GRID}" stroke-width="1.2"/>')
    body.append(s.text(440, 442, "Rule: MΩ × µF = seconds   •   ×2 and ÷2 cancel out!   •   Same symmetry applies to 470 kΩ & 100 µF → 47 s (3-15B1–B6)", size=11.2, weight="600", fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        880,
        466,
        "RC Time Constant Symmetry Across Single, Series, and Parallel Topologies",
        "Three-column comparison showing why a single R and C, two in series, and two in parallel all yield the exact same 220 second time constant.",
        "\n".join(body),
        marker_prefix="e3kt15",
    )


if __name__ == "__main__":
    out = OUT_DIR / "rc-series-parallel-symmetry.svg"
    out.write_text(rc_series_parallel_symmetry(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
