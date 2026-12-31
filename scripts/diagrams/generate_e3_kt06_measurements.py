#!/usr/bin/env python3
"""Generate original technical SVG diagram for Element 3, Key Topic 6: Electrical Measurements.

Outputs:
  - assets/diagrams/e3-kt06/sine-amplitude-conversions.svg
"""

from __future__ import annotations

import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import style as s  # noqa: E402


def build_sine_amplitude_svg() -> str:
    w, h = 760, 380
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "Sine Wave Amplitude Relationships (117 V RMS Example)",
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
            "Peak, RMS, Average, and Peak-to-Peak conversions across one 360° cycle (3-6A1 through 3-6A6)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    parts.append(s.panel(20, 62, 720, 298, "Oscilloscope View of One Full Cycle", "117 V RMS household sine wave · Peak = +165.5 V · P–P = 331 V"))

    # Coordinate frame
    x0, x1 = 96, 560
    yc = 232
    amp = 98  # pixels representing +165.5 V Peak
    span = x1 - x0

    # Graticule horizontal lines
    for frac in (-1.0, -0.5, 0.0, 0.5, 1.0):
        gy = yc - frac * amp
        stroke_w = "1.6" if frac == 0.0 else "1"
        stroke_c = s.INK if frac == 0.0 else s.GRID
        parts.append(f'  <line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="{stroke_c}" stroke-width="{stroke_w}"/>')

    # Graticule vertical lines (0°, 90°, 180°, 270°, 360°)
    for deg in (0, 90, 180, 270, 360):
        gx = x0 + (deg / 360.0) * span
        parts.append(f'  <line x1="{gx:.1f}" y1="{yc - amp - 12}" x2="{gx:.1f}" y2="{yc + amp + 12}" stroke="{s.GRID}" stroke-width="1"/>')
        parts.append(s.text(gx, yc + amp + 26, f"{deg}°", size=11, weight="600", fill=s.MUTED, anchor="middle", mono=True))

    # Y-axis zero label
    parts.append(s.text(x0 - 10, yc + 4, "0 V", size=11, weight="700", fill=s.INK, anchor="end", mono=True))
    parts.append(s.text(x0 - 10, yc - amp + 4, "+165.5 V", size=10.5, weight="700", fill=s.ACCENT, anchor="end", mono=True))
    parts.append(s.text(x0 - 10, yc + amp + 4, "−165.5 V", size=10.5, weight="700", fill=s.ACCENT, anchor="end", mono=True))

    # Reference level horizontal dashed lines on positive half-cycle
    y_peak = yc - amp
    y_rms = yc - 0.7071 * amp
    y_avg = yc - 0.6366 * amp

    # Peak line
    parts.append(f'  <line x1="{x0}" y1="{y_peak:.1f}" x2="{x1}" y2="{y_peak:.1f}" stroke="{s.ACCENT}" stroke-width="1.4" stroke-dasharray="6 4"/>')
    # RMS line
    parts.append(f'  <line x1="{x0}" y1="{y_rms:.1f}" x2="{x1}" y2="{y_rms:.1f}" stroke="{s.TEAL}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    # Average line
    parts.append(f'  <line x1="{x0}" y1="{y_avg:.1f}" x2="{x1}" y2="{y_avg:.1f}" stroke="{s.AMBER}" stroke-width="1.8" stroke-dasharray="4 3"/>')

    # Sine wave polyline (0° to 360°)
    pts = []
    for i in range(0, 181):
        deg = i * 2.0
        px = x0 + (deg / 360.0) * span
        py = yc - amp * math.sin(math.radians(deg))
        pts.append(f"{px:.1f},{py:.1f}")
    parts.append(f'  <polyline points="{" ".join(pts)}" fill="none" stroke="{s.ACCENT}" stroke-width="3.2" stroke-linejoin="round"/>')

    # Reference dots at 90° / intersections
    x_90 = x0 + 0.25 * span
    parts.append(f'  <circle cx="{x_90:.1f}" cy="{y_peak:.1f}" r="4" fill="{s.ACCENT}"/>')
    parts.append(f'  <circle cx="{x0 + (270/360)*span:.1f}" cy="{yc + amp:.1f}" r="4" fill="{s.ACCENT}"/>')

    # Clean level callout labels on the right half (above negative half-cycle)
    parts.append(f'  <line x1="340" y1="{y_peak:.1f}" x2="365" y2="{y_peak:.1f}" stroke="{s.ACCENT}" stroke-width="1.5"/>')
    parts.append(s.text(369, y_peak - 3, "Peak = +165.5 V (1.414 × RMS)", size=10.8, weight="700", fill=s.ACCENT))

    parts.append(f'  <line x1="340" y1="{y_rms:.1f}" x2="365" y2="{y_rms:.1f}" stroke="{s.TEAL}" stroke-width="1.5"/>')
    parts.append(s.text(369, y_rms + 2, "RMS = 117 V (0.707 × Peak)", size=10.8, weight="700", fill=s.TEAL))

    parts.append(f'  <line x1="340" y1="{y_avg:.1f}" x2="365" y2="{y_avg + 14:.1f}" stroke="{s.AMBER}" stroke-width="1.4"/>')
    parts.append(s.text(369, y_avg + 21, "Avg = 105.3 V (0.9 × RMS, 0.637 × Peak)", size=10.8, weight="700", fill=s.AMBER))

    # Peak-to-Peak vertical double-headed bracket on far right
    bx = 582
    parts.append(f'  <line x1="{x1}" y1="{yc - amp:.1f}" x2="{bx + 8}" y2="{yc - amp:.1f}" stroke="{s.RED}" stroke-width="1.3" stroke-dasharray="3 3"/>')
    parts.append(f'  <line x1="{x1}" y1="{yc + amp:.1f}" x2="{bx + 8}" y2="{yc + amp:.1f}" stroke="{s.RED}" stroke-width="1.3" stroke-dasharray="3 3"/>')
    parts.append(
        f'  <line x1="{bx}" y1="{yc - amp + 4:.1f}" x2="{bx}" y2="{yc + amp - 4:.1f}" '
        f'stroke="{s.RED}" stroke-width="2.4" marker-start="url(#sa-arr-red)" marker-end="url(#sa-arr-red)"/>'
    )
    parts.append(s.text(bx + 14, yc - 18, "Peak-to-Peak", size=12, weight="700", fill=s.RED))
    parts.append(s.text(bx + 14, yc, "= 331 V", size=13, weight="800", fill=s.RED, mono=True))
    parts.append(s.text(bx + 14, yc + 18, "(2 × Peak)", size=10.8, fill=s.MUTED))
    parts.append(s.text(bx + 14, yc + 34, "Easiest to read", size=10.5, fill=s.MUTED))
    parts.append(s.text(bx + 14, yc + 48, "on oscilloscope", size=10.5, fill=s.MUTED))

    return s.svg_doc(
        w,
        h,
        "Sine wave amplitude relationships for 117 V RMS household AC",
        "Oscilloscope graticule showing one 360 degree sine wave cycle with Peak at plus 165.5 V, RMS at 117 V, Average at 105.3 V, and a vertical Peak-to-Peak bracket spanning 331 V from plus 165.5 V to minus 165.5 V.",
        "\n".join(parts),
        marker_prefix="sa",
    )


def main() -> int:
    out_dir = ROOT / "assets" / "diagrams" / "e3-kt06"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "sine-amplitude-conversions.svg"
    content = build_sine_amplitude_svg()
    out.write_text(content, encoding="utf-8")
    print(f"[OK] Wrote {out.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
