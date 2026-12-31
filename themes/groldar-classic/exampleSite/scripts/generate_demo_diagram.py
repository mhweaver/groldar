#!/usr/bin/env python3
"""Generate a standalone demo SVG diagram using groldar-classic --svg-* tokens.

This script uses only the Python standard library and has no imports from the
parent repository so themes/groldar-classic stays fully self-contained.
"""

from __future__ import annotations

import math
from pathlib import Path

# CSS custom properties matching the theme contract, paired with light-mode fallbacks
BG = "var(--svg-bg, #f8fafd)"
SURFACE = "var(--svg-surface, #ffffff)"
INK = "var(--svg-ink, #1b2430)"
MUTED = "var(--svg-muted, #526277)"
ACCENT = "var(--svg-accent, #0f4c81)"
TEAL = "var(--svg-teal, #0d7a6f)"
AMBER = "var(--svg-amber, #b45309)"
RED = "var(--svg-red, #b91c1c)"
GRID = "var(--svg-grid, #dce4ef)"
CORE = "var(--svg-core, #cbd5e1)"
CORE_STROKE = "var(--svg-core-stroke, #475569)"

FONT_SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def build_svg() -> str:
    w, h = 720, 300
    plot_x, plot_y, plot_w, plot_h = 72, 58, 608, 176
    mid_y = plot_y + plot_h / 2
    amp = 62

    # Grid lines
    grid_lines = []
    for i in range(9):
        x = plot_x + (plot_w * i / 8)
        grid_lines.append(
            f'<line x1="{x:.1f}" y1="{plot_y}" x2="{x:.1f}" y2="{plot_y + plot_h}" '
            f'stroke="{GRID}" stroke-width="1"/>'
        )
    for j in (-1, -0.5, 0, 0.5, 1):
        y = mid_y - j * amp
        sw = "1.5" if j == 0 else "1"
        col = CORE_STROKE if j == 0 else GRID
        grid_lines.append(
            f'<line x1="{plot_x}" y1="{y:.1f}" x2="{plot_x + plot_w}" y2="{y:.1f}" '
            f'stroke="{col}" stroke-width="{sw}"/>'
        )

    # Sine (accent) and cosine (teal) paths
    def wave_path(fn, cycles: float = 2.0, steps: int = 160) -> str:
        pts = []
        for s in range(steps + 1):
            t = s / steps
            x = plot_x + t * plot_w
            y = mid_y - amp * fn(2 * math.pi * cycles * t)
            cmd = "M" if s == 0 else "L"
            pts.append(f"{cmd} {x:.1f} {y:.1f}")
        return " ".join(pts)

    sine_d = wave_path(math.sin)
    cos_d = wave_path(math.cos)

    # Peak markers to showcase amber/red/core tokens
    peak_x = plot_x + plot_w * 0.125
    peak_y = mid_y - amp
    trough_x = plot_x + plot_w * 0.375
    trough_y = mid_y + amp

    swatches = [
        ("bg", BG),
        ("surface", SURFACE),
        ("ink", INK),
        ("accent", ACCENT),
        ("teal", TEAL),
        ("amber", AMBER),
        ("red", RED),
        ("core", CORE),
    ]
    swatch_svg = []
    sx0 = 72
    for idx, (label, color) in enumerate(swatches):
        sx = sx0 + idx * 78
        swatch_svg.append(
            f'<rect x="{sx}" y="256" width="14" height="14" rx="3" fill="{color}" stroke="{CORE_STROKE}" stroke-width="0.8"/>'
            f'<text x="{sx + 20}" y="267" font-size="11" font-family="{FONT_MONO}" fill="{MUTED}">{label}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Sample dual-trace waveform demonstrating theme CSS color tokens" font-family="{FONT_SANS}">
  <title>Sample Waveform &amp; Theme Token Palette</title>
  <desc>Two phase-shifted sinusoids drawn with --svg-* CSS custom properties so the diagram adapts cleanly between light and dark color schemes.</desc>
  <rect x="0" y="0" width="{w}" height="{h}" rx="12" fill="{BG}"/>
  <text x="72" y="34" font-size="16" font-weight="700" fill="{INK}">Dual-Trace Waveform (Light &amp; Dark Theme Tokens)</text>
  <text x="680" y="34" text-anchor="end" font-size="12" font-family="{FONT_MONO}" fill="{MUTED}">Δφ = 90°</text>

  <rect x="{plot_x}" y="{plot_y}" width="{plot_w}" height="{plot_h}" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>
  {"".join(grid_lines)}

  <path d="{cos_d}" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="6 4"/>
  <path d="{sine_d}" fill="none" stroke="{ACCENT}" stroke-width="3"/>

  <circle cx="{peak_x:.1f}" cy="{peak_y:.1f}" r="5" fill="{AMBER}" stroke="{SURFACE}" stroke-width="1.5"/>
  <text x="{peak_x:.1f}" y="{peak_y - 10:.1f}" text-anchor="middle" font-size="11" font-weight="600" fill="{AMBER}">+Peak</text>

  <circle cx="{trough_x:.1f}" cy="{trough_y:.1f}" r="5" fill="{RED}" stroke="{SURFACE}" stroke-width="1.5"/>
  <text x="{trough_x:.1f}" y="{trough_y + 18:.1f}" text-anchor="middle" font-size="11" font-weight="600" fill="{RED}">−Peak</text>

  <text x="58" y="{mid_y - amp + 4:.1f}" text-anchor="end" font-size="11" font-family="{FONT_MONO}" fill="{MUTED}">+1</text>
  <text x="58" y="{mid_y + 4:.1f}" text-anchor="end" font-size="11" font-family="{FONT_MONO}" fill="{MUTED}">0</text>
  <text x="58" y="{mid_y + amp + 4:.1f}" text-anchor="end" font-size="11" font-family="{FONT_MONO}" fill="{MUTED}">−1</text>

  <line x1="72" y1="244" x2="680" y2="244" stroke="{GRID}" stroke-width="1"/>
  {"".join(swatch_svg)}
  <text x="360" y="288" text-anchor="middle" font-size="10.5" fill="{MUTED}">Generated by exampleSite/scripts/generate_demo_diagram.py — solid: sin(θ) · dashed: cos(θ)</text>
</svg>
"""


def main() -> None:
    out_path = Path(__file__).resolve().parent.parent / "assets" / "diagrams" / "demo" / "sample-waveform.svg"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(build_svg(), encoding="utf-8")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
