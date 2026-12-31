#!/usr/bin/env python3
"""Generate original technical SVG diagrams for Element 3, Key Topic 7: Waveforms.

Outputs:
  - assets/diagrams/e3-kt07/rotating-vector-sine.svg
  - assets/diagrams/e3-kt07/waveform-harmonic-gallery.svg
"""

from __future__ import annotations

import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import style as s  # noqa: E402


def build_rotating_vector_svg() -> str:
    w, h = 760, 350
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "Generation of a 360° Sine Wave From a Rotating Wheel / Phasor",
            size=15,
            weight="700",
            fill=s.INK,
            anchor="middle",
        )
    )
    parts.append(
        s.text(
            w / 2,
            46,
            "Uniform circular rotation maps directly onto sinusoidal instantaneous amplitude (3-7A1, 3-7A2)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    parts.append(s.panel(20, 62, 720, 268, "Circular Motion to Sinusoidal Waveform", "One complete revolution = 360° (2π radians)"))

    # Left: Unit Circle
    cx, cy, r = 160, 206, 76
    parts.append(f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{s.BG}" stroke="{s.INK}" stroke-width="2"/>')
    parts.append(f'  <line x1="{cx - r - 12}" y1="{cy}" x2="{cx + r + 14}" y2="{cy}" stroke="{s.GRID}" stroke-width="1.3"/>')
    parts.append(f'  <line x1="{cx}" y1="{cy - r - 12}" x2="{cx}" y2="{cy + r + 12}" stroke="{s.GRID}" stroke-width="1.3"/>')

    # CCW rotation arrow arc near top-left quadrant
    parts.append(f'  <path d="M {cx + 22} {cy - r - 10} A {r + 10} {r + 10} 0 0 0 {cx - 26} {cy - r - 6}" fill="none" stroke="{s.TEAL}" stroke-width="1.8" marker-end="url(#rv-arr-teal)"/>')
    parts.append(s.text(cx, cy - r - 19, "CCW rotation", size=10.3, weight="700", fill=s.TEAL, anchor="middle"))

    # Rim ticks & degree labels
    for deg, dx, dy, anc in ((0, r + 8, 4, "start"), (90, 0, -r - 2, "middle"), (180, -r - 8, 4, "end"), (270, 0, r + 14, "middle")):
        rad = math.radians(deg)
        tx = cx + r * math.cos(rad)
        ty = cy - r * math.sin(rad)
        parts.append(f'  <circle cx="{tx:.1f}" cy="{ty:.1f}" r="3.2" fill="{s.MUTED}"/>')
        if deg != 90:
            parts.append(s.text(cx + dx, cy + dy, f"{deg}°", size=10.5, weight="700", fill=s.MUTED, anchor=anc, mono=True))
    parts.append(s.text(cx + 42, cy - r + 12, "90°", size=10.5, weight="700", fill=s.MUTED, mono=True))

    # Radius vector at 60°
    ang_deg = 60.0
    vx = cx + r * math.cos(math.radians(ang_deg))
    vy = cy - r * math.sin(math.radians(ang_deg))
    parts.append(f'  <circle cx="{cx}" cy="{cy}" r="3.5" fill="{s.INK}"/>')
    parts.append(s.text(cx - 8, cy + 14, "O", size=11, weight="700", fill=s.INK, anchor="end"))
    parts.append(f'  <line x1="{cx}" y1="{cy}" x2="{vx:.1f}" y2="{vy:.1f}" stroke="{s.ACCENT}" stroke-width="3" marker-end="url(#rv-arr-accent)"/>')
    parts.append(f'  <circle cx="{vx:.1f}" cy="{vy:.1f}" r="4.5" fill="{s.ACCENT}"/>')
    parts.append(s.text(cx + 22, cy - 12, "60°", size=10.8, weight="700", fill=s.ACCENT, mono=True))

    # Right: Sine Wave aligned vertically with circle center/top/bottom
    x0, x1 = 304, 684
    span = x1 - x0
    parts.append(f'  <line x1="{x0}" y1="{cy}" x2="{x1 + 14}" y2="{cy}" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="{x0}" y1="{cy - r - 12}" x2="{x0}" y2="{cy + r + 12}" stroke="{s.INK}" stroke-width="1.6"/>')

    # Reference dotted lines for +Peak and -Peak
    parts.append(f'  <line x1="{cx}" y1="{cy - r}" x2="{x1}" y2="{cy - r}" stroke="{s.GRID}" stroke-width="1.2" stroke-dasharray="4 3"/>')
    parts.append(f'  <line x1="{cx}" y1="{cy + r}" x2="{x1}" y2="{cy + r}" stroke="{s.GRID}" stroke-width="1.2" stroke-dasharray="4 3"/>')

    # Degree grid marks
    for deg in (0, 90, 180, 270, 360):
        gx = x0 + (deg / 360.0) * span
        parts.append(f'  <line x1="{gx:.1f}" y1="{cy - 4}" x2="{gx:.1f}" y2="{cy + 4}" stroke="{s.INK}" stroke-width="1.4"/>')
        parts.append(s.text(gx, cy + r + 16, f"{deg}°", size=10.8, weight="700", fill=s.MUTED, anchor="middle", mono=True))

    # Sine wave curve
    pts = []
    for i in range(181):
        d = i * 2.0
        px = x0 + (d / 360.0) * span
        py = cy - r * math.sin(math.radians(d))
        pts.append(f"{px:.1f},{py:.1f}")
    parts.append(f'  <polyline points="{" ".join(pts)}" fill="none" stroke="{s.ACCENT}" stroke-width="3"/>')

    # Horizontal projection line from 60° rim point to 60° on sine wave
    px60 = x0 + (ang_deg / 360.0) * span
    parts.append(f'  <line x1="{vx:.1f}" y1="{vy:.1f}" x2="{px60:.1f}" y2="{vy:.1f}" stroke="{s.TEAL}" stroke-width="2" stroke-dasharray="6 4"/>')
    parts.append(f'  <circle cx="{px60:.1f}" cy="{vy:.1f}" r="4.5" fill="{s.TEAL}"/>')
    parts.append(f'  <line x1="{px60:.1f}" y1="{cy}" x2="{px60:.1f}" y2="{vy:.1f}" stroke="{s.TEAL}" stroke-width="1.5"/>')

    # Labels
    parts.append(s.text(x0 + 0.25 * span, cy - r - 8, "90° (+Peak)", size=11, weight="700", fill=s.ACCENT, anchor="middle"))
    parts.append(s.text(x0 + 0.75 * span, cy + r + 29, "270° (−Peak)", size=11, weight="700", fill=s.ACCENT, anchor="middle"))
    parts.append(s.text(x0 + span / 2, 316, "Horizontal Projection = Instantaneous Amplitude · One Cycle = 360° (2π rad)", size=11, weight="600", fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx, 316, "Uniform Rotating Point", size=11, weight="600", fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Generation of a 360-degree sine wave from a rotating vector",
        "Unit circle on the left rotates counterclockwise with a radius vector at 60 degrees projecting horizontally onto the matching point of a 0 to 360 degree sine wave on the right, showing plus Peak at 90 degrees and minus Peak at 270 degrees.",
        "\n".join(parts),
        marker_prefix="rv",
    )


def build_harmonic_gallery_svg() -> str:
    w, h = 760, 420
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "Sine, Square, and Sawtooth Waveforms & Their Harmonic Content",
            size=15,
            weight="700",
            fill=s.INK,
            anchor="middle",
        )
    )
    parts.append(
        s.text(
            w / 2,
            46,
            "Time-domain shape dictates which integer multiples of fundamental (f) appear (3-7A3 through 3-7A6)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Column headers
    parts.append(s.text(210, 72, "Time Domain", size=12.5, weight="700", fill=s.INK, anchor="middle"))
    parts.append(s.text(552, 72, "Frequency Spectrum (Harmonics 1f–7f)", size=12.5, weight="700", fill=s.INK, anchor="middle"))

    rows = [
        (82, "Sine Wave", "Pure single frequency", "sine", s.ACCENT, {1: 1.0}, "Fundamental (1f) only"),
        (194, "Square Wave", "50% duty · T/2 high, T/2 low", "square", s.TEAL, {1: 1.0, 3: 1/3, 5: 1/5, 7: 1/7}, "Odd Harmonics Only (1f, 3f, 5f, 7f)"),
        (306, "Sawtooth Wave", "Slow Rise · Fast Fall", "saw", s.AMBER, {1: 1.0, 2: 0.5, 3: 1/3, 4: 0.25, 5: 0.2, 6: 1/6, 7: 1/7}, "All Harmonics: Even + Odd (1f–7f)"),
    ]

    for ry, title, sub, kind, color, bars, spec_note in rows:
        parts.append(f'  <rect x="20" y="{ry}" width="720" height="98" rx="8" fill="{s.SURFACE}" stroke="{s.GRID}" stroke-width="1.2"/>')
        parts.append(s.text(36, ry + 26, title, size=13, weight="700", fill=color))
        parts.append(s.text(36, ry + 43, sub, size=10.5, fill=s.MUTED))

        # Left waveform box (x: 196..374, cy = ry+49)
        wx0, wx1, wyc, wa = 198, 372, ry + 50, 28
        parts.append(f'  <line x1="{wx0}" y1="{wyc}" x2="{wx1}" y2="{wyc}" stroke="{s.GRID}" stroke-width="1.2"/>')
        span = wx1 - wx0
        if kind == "sine":
            pts = [f"{wx0 + (i / 80) * span:.1f},{wyc - wa * math.sin(i / 80 * 4 * math.pi):.1f}" for i in range(81)]
            parts.append(f'  <polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="2.6"/>')
        elif kind == "square":
            q = span / 4
            d = (
                f"M {wx0} {wyc} L {wx0} {wyc - wa} L {wx0 + q:.1f} {wyc - wa} "
                f"L {wx0 + q:.1f} {wyc + wa} L {wx0 + 2*q:.1f} {wyc + wa} "
                f"L {wx0 + 2*q:.1f} {wyc - wa} L {wx0 + 3*q:.1f} {wyc - wa} "
                f"L {wx0 + 3*q:.1f} {wyc + wa} L {wx1} {wyc + wa} L {wx1} {wyc}"
            )
            parts.append(f'  <path d="{d}" fill="none" stroke="{color}" stroke-width="2.6" stroke-linejoin="miter"/>')
            parts.append(s.text(wx0 + q * 0.5, wyc - wa - 5, "T/2", size=9.5, weight="700", fill=s.MUTED, anchor="middle", mono=True))
            parts.append(s.text(wx0 + q * 1.5, wyc + wa + 12, "T/2", size=9.5, weight="700", fill=s.MUTED, anchor="middle", mono=True))
        else:
            half = span / 2
            d = (
                f"M {wx0} {wyc + wa} L {wx0 + half:.1f} {wyc - wa} "
                f"L {wx0 + half:.1f} {wyc + wa} L {wx1} {wyc - wa} L {wx1} {wyc + wa}"
            )
            parts.append(f'  <path d="{d}" fill="none" stroke="{color}" stroke-width="2.6" stroke-linejoin="round"/>')
            parts.append(s.text(wx0 + half * 0.42, wyc - 10, "Slow Rise", size=9.2, weight="600", fill=s.MUTED, anchor="middle"))
            parts.append(s.text(wx0 + half + 26, wyc + 2, "Fast Fall", size=9.2, weight="600", fill=s.RED))

        # Divider
        parts.append(f'  <line x1="396" y1="{ry + 12}" x2="396" y2="{ry + 86}" stroke="{s.GRID}" stroke-width="1"/>')

        # Right spectrum bar chart (1f..7f)
        bx0 = 422
        base_y = ry + 70
        max_h = 46
        parts.append(f'  <line x1="{bx0 - 8}" y1="{base_y}" x2="716" y2="{base_y}" stroke="{s.INK}" stroke-width="1.3"/>')
        for n in range(1, 8):
            cx = bx0 + (n - 1) * 44 + 12
            if n in bars:
                bh = max(4.0, bars[n] * max_h)
                parts.append(f'  <rect x="{cx - 9}" y="{base_y - bh:.1f}" width="18" height="{bh:.1f}" rx="2" fill="{color}"/>')
            else:
                parts.append(f'  <line x1="{cx - 6}" y1="{base_y}" x2="{cx + 6}" y2="{base_y}" stroke="{s.GRID}" stroke-width="2"/>')
            parts.append(s.text(cx, base_y + 13, f"{n}f", size=10, weight="700", fill=s.INK if n in bars else s.MUTED, anchor="middle", mono=True))

        parts.append(s.text(566, ry + 18, spec_note, size=10.5, weight="700", fill=color, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Sine, square, and sawtooth waveforms and their harmonic frequency spectra",
        "Three rows pair time-domain waveforms with frequency-domain bar charts from 1f to 7f: sine wave shows only 1f, square wave shows odd harmonics 1f 3f 5f 7f, and sawtooth wave shows all even and odd harmonics 1f through 7f.",
        "\n".join(parts),
        marker_prefix="wh",
    )


def main() -> int:
    out_dir = ROOT / "assets" / "diagrams" / "e3-kt07"
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        out_dir / "rotating-vector-sine.svg": build_rotating_vector_svg(),
        out_dir / "waveform-harmonic-gallery.svg": build_harmonic_gallery_svg(),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"[OK] Wrote {path.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
