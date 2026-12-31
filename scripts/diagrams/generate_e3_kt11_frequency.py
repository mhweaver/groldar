#!/usr/bin/env python3
"""Generate SVG diagram for Element 3, Key Topic 11 (Frequency)."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import style as s  # noqa: E402

OUT_DIR = ROOT / "assets" / "diagrams" / "e3-kt11"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def ppm_and_harmonics() -> str:
    body = []
    body.append(s.text(440, 32, "Frequency Counter PPM Tolerance & Harmonic Multiplication", size=17, weight="700", anchor="middle"))
    body.append(s.text(440, 52, "1 ppm equals 1 Hz per MHz — harmonics occur at exact integer multiples of the fundamental", size=12, fill=s.MUTED, anchor="middle"))

    # Top panel: PPM error window
    body.append(s.panel(24, 70, 832, 182, "Frequency Counter PPM Uncertainty Window (156.520 MHz)", "Error (Hz) = Frequency (MHz) × Accuracy (ppm)"))
    cx = 440
    ay = 186
    # Axis
    body.append(f'  <line x1="72" y1="{ay}" x2="808" y2="{ay}" stroke="{s.INK}" stroke-width="1.8" marker-end="url(#e3kt11-arr-accent)"/>')
    # Outer ±10 ppm band
    body.append(f'  <rect x="170" y="136" width="540" height="50" rx="4" fill="{s.AMBER}" fill-opacity="0.12" stroke="{s.AMBER}" stroke-width="1.5" stroke-dasharray="5,3"/>')
    # Inner ±1 ppm band
    body.append(f'  <rect x="372" y="148" width="136" height="38" rx="4" fill="{s.TEAL}" fill-opacity="0.18" stroke="{s.TEAL}" stroke-width="1.8"/>')
    # Center spike
    body.append(f'  <line x1="{cx}" y1="126" x2="{cx}" y2="{ay}" stroke="{s.ACCENT}" stroke-width="3.2"/>')
    body.append(f'  <circle cx="{cx}" cy="126" r="4.5" fill="{s.ACCENT}"/>')
    body.append(s.text(cx, 118, "156.520000 MHz (Measured)", size=12, weight="700", fill=s.ACCENT, anchor="middle", mono=True))

    # Labels for bands
    body.append(s.text(cx, 171, "±1.0 ppm = ±156.52 Hz", size=11.5, weight="700", fill=s.TEAL, anchor="middle", mono=True))
    body.append(s.text(266, 157, "−10 ppm", size=11, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(s.text(266, 172, "−1,565.20 Hz", size=10.5, fill=s.AMBER, anchor="middle", mono=True))
    body.append(s.text(614, 157, "+10 ppm", size=11, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(s.text(614, 172, "+1,565.20 Hz", size=10.5, fill=s.AMBER, anchor="middle", mono=True))

    # Bottom axis ticks
    body.append(s.text(170, 204, "156.518435 MHz", size=10.5, fill=s.MUTED, anchor="middle", mono=True))
    body.append(s.text(cx, 204, "f₀", size=11, weight="700", fill=s.ACCENT, anchor="middle"))
    body.append(s.text(710, 204, "156.521565 MHz", size=10.5, fill=s.MUTED, anchor="middle", mono=True))

    # Formula pill
    body.append(f'  <rect x="250" y="216" width="380" height="24" rx="12" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="1.3"/>')
    body.append(s.text(440, 232, "Shortcut:  1 ppm = 1 Hz / MHz   →   156.52 × 10 = 1,565.2 Hz", size=11, weight="700", fill=s.ACCENT, anchor="middle", mono=True))

    # Bottom panel: Harmonic spectrum
    body.append(s.panel(24, 268, 832, 180, "Harmonic Spectrum (Marine HF Example: f = 4,146 kHz)", "Integer multiples 1f, 2f, 3f — not octaves of the previous harmonic"))
    hy = 408
    body.append(f'  <line x1="72" y1="{hy}" x2="808" y2="{hy}" stroke="{s.INK}" stroke-width="1.8" marker-end="url(#e3kt11-arr-accent)"/>')
    spikes = [
        (210, 82, s.ACCENT, "1f = 4,146 kHz", "Fundamental (f)"),
        (440, 62, s.AMBER, "2f = 8,292 kHz", "2nd Harmonic (2f)"),
        (670, 44, s.TEAL, "3f = 12,438 kHz", "3rd Harmonic (3f)"),
    ]
    for x, h, color, freq_lbl, role_lbl in spikes:
        body.append(f'  <line x1="{x}" y1="{hy}" x2="{x}" y2="{hy - h}" stroke="{color}" stroke-width="5" stroke-linecap="round"/>')
        body.append(s.text(x, hy + 18, freq_lbl, size=11.5, weight="700", fill=color, anchor="middle", mono=True))
        body.append(s.text(x, hy + 33, role_lbl, size=10.5, fill=s.MUTED, anchor="middle"))

    # ×2 and ×3 arcs
    body.append(f'  <path d="M 210 318 Q 325 278 440 338" fill="none" stroke="{s.AMBER}" stroke-width="1.8" stroke-dasharray="4,3" marker-end="url(#e3kt11-arr-amber)"/>')
    body.append(s.text(325, 294, "× 2", size=12, weight="700", fill=s.AMBER, anchor="middle"))
    body.append(f'  <path d="M 210 314 Q 440 250 670 356" fill="none" stroke="{s.TEAL}" stroke-width="1.8" stroke-dasharray="4,3" marker-end="url(#e3kt11-arr-teal)"/>')
    body.append(s.text(520, 292, "× 3", size=12, weight="700", fill=s.TEAL, anchor="middle"))

    return s.svg_doc(
        880,
        468,
        "Frequency Counter PPM Tolerance and Harmonic Multiplication",
        "Top panel shows ±1 ppm and ±10 ppm uncertainty windows around 156.520 MHz. Bottom panel shows fundamental 4,146 kHz, 2nd harmonic 8,292 kHz, and 3rd harmonic 12,438 kHz.",
        "\n".join(body),
        marker_prefix="e3kt11",
    )


if __name__ == "__main__":
    out = OUT_DIR / "ppm-and-harmonics.svg"
    out.write_text(ppm_and_harmonics(), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}")
