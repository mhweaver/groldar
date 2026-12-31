"""Generate SVG diagram for Element 3 Key Topic 76: Oscilloscopes."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt76" / "oscilloscope-vs-spectrum-analyzer.svg"


def build() -> str:
    w, h = 920, 460
    parts = [
        text(24, 34, "Oscilloscope (Time Domain) vs. Spectrum Analyzer (Frequency Domain)", size=17, weight="700"),
        text(24, 54, "Two-tone SSB envelope inspection, bandwidth limits, and 10:1 low-loading divider probe (3-76L1–3-76L6).", size=12, fill=MUTED),
    ]

    # Left: Oscilloscope screen
    parts.append(panel(24, 72, 428, 250, "Oscilloscope — TIME DOMAIN (3-76L2, L6)", "Checks SSB signal quality & envelope linearity"))
    parts.append(f'  <rect x="48" y="128" width="380" height="128" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>')
    for gx in range(124, 428, 76):
        parts.append(f'  <line x1="{gx}" y1="128" x2="{gx}" y2="256" stroke="{GRID}" stroke-width="1"/>')
    for gy in (160, 192, 224):
        parts.append(f'  <line x1="48" y1="{gy}" x2="428" y2="{gy}" stroke="{GRID}" stroke-width="1"/>')
    # Two-tone SSB envelope (top & bottom curves)
    parts.append(f'  <path d="M 60 192 Q 105 140 150 192 Q 195 140 240 192 Q 285 140 330 192 Q 375 140 416 192" fill="none" stroke="{ACCENT}" stroke-width="2.4"/>')
    parts.append(f'  <path d="M 60 192 Q 105 244 150 192 Q 195 244 240 192 Q 285 244 330 192 Q 375 244 416 192" fill="none" stroke="{ACCENT}" stroke-width="2.4"/>')
    parts.append(text(56, 144, "Voltage (Y)", size=10, fill=MUTED))
    parts.append(text(418, 249, "Time (X)", size=10, fill=MUTED, anchor="end"))
    parts.append(text(238, 280, "Vertical amp sets max freq response (3-76L3)", size=11, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(238, 298, "Limited by sweep osc. & deflection amp BW (3-76L4)", size=10.5, fill=MUTED, anchor="middle"))

    # Right: Spectrum Analyzer screen
    parts.append(panel(468, 72, 428, 250, "Spectrum Analyzer — FREQUENCY DOMAIN (3-76L2)", "Displays power/amplitude across frequency"))
    parts.append(f'  <rect x="492" y="128" width="380" height="128" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.6"/>')
    for gx in range(568, 872, 76):
        parts.append(f'  <line x1="{gx}" y1="128" x2="{gx}" y2="256" stroke="{GRID}" stroke-width="1"/>')
    for gy in (160, 192, 224):
        parts.append(f'  <line x1="492" y1="{gy}" x2="872" y2="{gy}" stroke="{GRID}" stroke-width="1"/>')
    # Noise floor + two main spikes + small IMD spikes
    parts.append(f'  <path d="M 504 238 L 570 238 L 574 218 L 578 238 L 626 238 L 630 144 L 634 238 L 680 238 L 684 144 L 688 238 L 736 238 L 740 218 L 744 238 L 860 238" fill="none" stroke="{TEAL}" stroke-width="2.4"/>')
    parts.append(text(500, 144, "Amplitude (dBm)", size=10, fill=MUTED))
    parts.append(text(862, 249, "Frequency (X)", size=10, fill=MUTED, anchor="end"))
    parts.append(text(657, 138, "f₁   f₂", size=10.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(682, 280, "Spots harmonics, spurs & IMD products", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(682, 298, "Same signal viewed in frequency domain", size=10.5, fill=MUTED, anchor="middle"))

    # Bottom: 10:1 Divider Probe inset (3-76L1)
    parts.append(panel(24, 338, 872, 102, "10:1 High-Impedance Divider Probe (3-76L1)", "Decreases circuit loading on sensitive high-Z stages by 10×"))
    parts.append(f'  <rect x="64" y="388" width="118" height="34" rx="5" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(text(123, 409, "Device Under Test", size=11, weight="700", fill=INK, anchor="middle"))
    parts.append(f'  <line x1="182" y1="405" x2="256" y2="405" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e3k76-arr-amber)"/>')
    parts.append(f'  <rect x="262" y="388" width="166" height="34" rx="5" fill="{BG}" stroke="{AMBER}" stroke-width="1.8"/>')
    parts.append(text(345, 409, "Probe Tip: 9 MΩ || C_comp", size=11, weight="700", fill=AMBER, anchor="middle", mono=True))
    parts.append(f'  <line x1="428" y1="405" x2="500" y2="405" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k76-arr-accent)"/>')
    parts.append(f'  <rect x="506" y="388" width="150" height="34" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(581, 409, "Scope In: 1 MΩ", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True))
    parts.append(text(772, 402, "Total = 10 MΩ", size=13, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(772, 418, "Minimal loading (3-76L1)", size=10.5, fill=MUTED, anchor="middle"))

    return svg_doc(
        w, h,
        "Oscilloscope Time Domain vs Spectrum Analyzer Frequency Domain",
        "Side-by-side comparison of an oscilloscope viewing an SSB two-tone envelope and a spectrum analyzer displaying discrete frequency spikes, with a 10:1 divider probe diagram.",
        "\n".join(parts),
        marker_prefix="e3k76",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
