"""Generate SVG diagram for Element 3 Key Topic 59: PWM, PPM, TDM-PCM & Pulse Power."""

import math
from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt59" / "pwm-ppm-pcm-waveforms.svg"


def build() -> str:
    w, h = 920, 440
    parts = [
        text(24, 34, "Pulse Modulation Gallery: PWM, PPM, TDM-PCM Sync & Pulse Power", size=17, weight="700"),
        text(24, 54, "PWM varies pulse width (duration); PPM shifts pulse timing; TDM-PCM requires synchronized TX/RX clocks (3-59H1–3-59H6).", size=12, fill=MUTED),

        # Top tracks panel
        panel(24, 72, 872, 232, "Aligned Multi-Track Waveform Comparison", "Same modulating voice sine wave mapped to PWM and PPM"),
    ]

    x0, gw = 190, 680
    # Regular tick positions
    n_ticks = 8
    tick_xs = [x0 + (i + 0.5) * (gw / n_ticks) for i in range(n_ticks)]
    for tx in tick_xs:
        parts.append(f'  <line x1="{tx:.1f}" y1="118" x2="{tx:.1f}" y2="294" stroke="{GRID}" stroke-width="1" stroke-dasharray="3,3"/>')

    # Track 1: Voice sine wave
    parts.append(text(42, 146, "1. Modulating", size=11.5, weight="700", fill=INK))
    parts.append(text(42, 161, "Voice Wave", size=10.5, fill=MUTED))
    parts.append(f'  <line x1="{x0}" y1="150" x2="{x0 + gw}" y2="150" stroke="{GRID}" stroke-width="1"/>')
    spts = []
    for i in range(140):
        u = i / 139
        px = x0 + gw * u
        py = 150 - 22 * math.sin(2 * math.pi * u)
        spts.append(f"{px:.1f},{py:.1f}")
    parts.append(f'  <polyline points="{" ".join(spts)}" fill="none" stroke="{ACCENT}" stroke-width="2.4"/>')

    # Track 2: PWM (width varies with sine)
    parts.append(text(42, 206, "2. PWM (3-59H2/H3/H6)", size=11.5, weight="700", fill=TEAL))
    parts.append(text(42, 221, "Varies Duration (Width)", size=10, fill=MUTED))
    parts.append(f'  <line x1="{x0}" y1="224" x2="{x0 + gw}" y2="224" stroke="{MUTED}" stroke-width="1.2"/>')
    for tx in tick_xs:
        u = (tx - x0) / gw
        pw = 16 + 44 * (0.5 + 0.5 * math.sin(2 * math.pi * u))
        parts.append(f'  <rect x="{tx - pw/2:.1f}" y="190" width="{pw:.1f}" height="34" rx="2" fill="{TEAL}" fill-opacity="0.28" stroke="{TEAL}" stroke-width="2"/>')

    # Track 3: PPM (narrow pulse shifts left/right)
    parts.append(text(42, 266, "3. PPM (3-59H5)", size=11.5, weight="700", fill=AMBER))
    parts.append(text(42, 281, "Varies Time / Position", size=10, fill=MUTED))
    parts.append(f'  <line x1="{x0}" y1="284" x2="{x0 + gw}" y2="284" stroke="{MUTED}" stroke-width="1.2"/>')
    for tx in tick_xs:
        u = (tx - x0) / gw
        shift = 24 * math.sin(2 * math.pi * u)
        px = tx + shift
        parts.append(f'  <rect x="{px - 6:.1f}" y="250" width="12" height="34" rx="2" fill="{AMBER}" fill-opacity="0.35" stroke="{AMBER}" stroke-width="2"/>')

    # Bottom dual callouts
    parts.extend([
        # Left: Peak vs Average Power
        panel(24, 318, 428, 104, "Peak vs. Average Pulse Power (3-59H4)", "Low duty cycle yields huge peak-to-average ratio"),
        f'  <rect x="44" y="366" width="168" height="44" rx="5" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
        f'  <rect x="64" y="372" width="14" height="34" fill="{RED}" fill-opacity="0.4" stroke="{RED}" stroke-width="1.8"/>',
        f'  <rect x="136" y="372" width="14" height="34" fill="{RED}" fill-opacity="0.4" stroke="{RED}" stroke-width="1.8"/>',
        f'  <line x1="48" y1="398" x2="206" y2="398" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4,3"/>',
        text(226, 384, "Peak Power ≫ Average Power", size=11.5, weight="700", fill=RED),
        text(226, 401, "Avg = Peak × Duty Cycle", size=10.5, fill=MUTED, mono=True),

        # Right: TDM-PCM Sync
        panel(468, 318, 428, 104, "TDM-PCM Time Slots (3-59H1)", "Requires synchronized TX & RX clock rates"),
        f'  <rect x="488" y="366" width="76" height="42" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(526, 391, "Ch 1", size=11.5, weight="700", fill=ACCENT, anchor="middle", mono=True),
        f'  <rect x="572" y="366" width="76" height="42" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(610, 391, "Ch 2", size=11.5, weight="700", fill=TEAL, anchor="middle", mono=True),
        f'  <rect x="656" y="366" width="76" height="42" rx="5" fill="{BG}" stroke="{AMBER}" stroke-width="1.5"/>',
        text(694, 391, "Ch 3", size=11.5, weight="700", fill=AMBER, anchor="middle", mono=True),
        f'  <rect x="744" y="366" width="132" height="42" rx="5" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(810, 384, "Sync TX & RX", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(810, 399, "Clock Rates", size=10.5, fill=INK, anchor="middle"),
    ])

    return svg_doc(
        w, h,
        "Pulse Modulation Gallery: PWM, PPM, TDM-PCM, and Pulse Power",
        "Aligned waveforms showing PWM varying duration, PPM varying position, peak vs average pulse power, and TDM-PCM clock synchronization.",
        "\n".join(parts),
        marker_prefix="e3k59",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
