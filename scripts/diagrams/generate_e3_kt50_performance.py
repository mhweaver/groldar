"""Generate SVG diagram for Element 3 Key Topic 50: Receiver Performance Diagnostics."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt50" / "interference-and-avc-monitoring.svg"


def build() -> str:
    w, h = 920, 390
    parts = [
        text(24, 34, "Receiver Performance Diagnostics & Interference Remedies", size=17, weight="700"),
        text(24, 54, "Four key practical diagnostics: low-pass filter placement, AVC monitoring, cross-modulation, and ignition EMI.", size=12, fill=MUTED),

        # Top-Left: Low-Pass Filter Locations (3-50F1)
        panel(24, 72, 426, 148, "1. Where Low-Pass Filters Belong (3-50F1)", "Used to smooth DC or reject high frequencies"),
        text(48, 142, "✓  AVC / AGC Circuit — smooths DC control voltage", size=12, weight="600", fill=TEAL),
        text(48, 168, "✓  Power Supply — removes AC ripple and hum", size=12, weight="600", fill=TEAL),
        text(48, 194, "✗  Oscillator Stage — needs tuned band-pass tank", size=12, weight="600", fill=RED),

        # Top-Right: AVC Signal Strength Monitoring (3-50F5)
        panel(470, 72, 426, 148, "2. Signal Strength at Figure 3F15 Point 4 (3-50F5)", "Measure DC AVC/AGC feedback line with a voltmeter"),
        f'<rect x="498" y="138" width="110" height="44" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.5"/>',
        text(553, 164, "IF / RF Stages", size=11.5, weight="600", anchor="middle"),
        f'<rect x="646" y="138" width="96" height="44" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(694, 164, "Detector", size=11.5, weight="700", fill=ACCENT, anchor="middle"),
        f'<line x1="608" y1="160" x2="646" y2="160" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k50-arr-accent)"/>',
        # AVC feedback line with point 4
        f'<path d="M 694 182 L 694 202 L 553 202 L 553 184" fill="none" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k50-arr-teal)"/>',
        f'<circle cx="624" cy="202" r="9" fill="{TEAL}"/>',
        text(624, 206, "4", size=11, weight="700", fill=SURFACE, anchor="middle"),
        f'<rect x="760" y="134" width="114" height="58" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(817, 155, "DC Voltmeter", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(817, 173, "V_DC ∝ Signal", size=10.5, fill=INK, anchor="middle", mono=True),
        text(817, 186, "Strength", size=10, fill=MUTED, anchor="middle"),
        f'<path d="M 633 202 L 817 202 L 817 192" fill="none" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="4,3"/>',

        # Bottom-Left: Cross-Modulation (3-50F2, 3-50F3)
        panel(24, 236, 426, 134, "3. Cross-Modulation & Overload (3-50F2, 3-50F3)", "Strong unwanted signal transfers its modulation onto desired carrier"),
        f'<rect x="48" y="294" width="114" height="46" rx="6" fill="{BG}" stroke="{RED}" stroke-width="1.6"/>',
        text(105, 314, "Strong Out-of-", size=10.5, weight="700", fill=RED, anchor="middle"),
        text(105, 329, "Band Signal", size=10.5, weight="700", fill=RED, anchor="middle"),
        f'<line x1="162" y1="317" x2="196" y2="317" stroke="{RED}" stroke-width="2" marker-end="url(#e3k50-arr-red)"/>',
        f'<rect x="200" y="294" width="116" height="46" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(258, 314, "Nonlinear", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(258, 329, "RF Front End", size=10.5, fill=INK, anchor="middle"),
        f'<line x1="316" y1="317" x2="346" y2="317" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k50-arr-amber)"/>',
        text(391, 314, "Cross-Mod", size=11, weight="700", fill=RED, anchor="middle"),
        text(391, 329, "Interference", size=10, fill=MUTED, anchor="middle"),

        # Bottom-Right: Ignition EMI & Front-End Noise (3-50F4, 3-50F6)
        panel(470, 236, 426, 134, "4. Ignition Noise & EMI Suppression (3-50F4, 3-50F6)", "Stop broadband vehicle spark noise at the source"),
        text(494, 304, "• Use resistor-type spark plugs & resistive cables", size=11.5, fill=INK),
        text(494, 327, "• Bond hood/chassis straps & bypass generator/alternator", size=11.5, fill=INK),
        text(494, 350, "• Noise blanker clips sharp impulse spikes in IF", size=11.5, fill=TEAL, weight="600"),
    ]
    return svg_doc(
        w, h,
        "Receiver Performance Diagnostics and Interference Remedies",
        "Four-panel diagnostic summary covering low-pass filter placement, AVC Point 4 voltage monitoring, cross-modulation overload, and ignition EMI suppression.",
        "\n".join(parts),
        marker_prefix="e3k50",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
