"""Generate SVG diagram for Element 8 Key Topic 8: Gunn vs. Reflex Klystron, ADC Methods & CMOS Power."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt08/gunn-vs-klystron-and-cmos-power.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 420
    parts = [
        text(28, 34, "RADAR Local Oscillators, ADC Methods & CMOS Power", size=17, weight="700"),
        text(28, 54, "Gunn diode vs. reflex klystron tuning, real ADC topologies, and CMOS high-frequency power (8-8A1–8-8A6)", size=11.5, fill=MUTED),

        # Top-Left: Gunn diode
        panel(24, 72, 404, 152, "Gunn Diode Oscillator (8-8A1, 8-8A5)", "Solid-state microwave LO — no filament or high voltage"),
        f'  <rect x="52" y="130" width="136" height="64" rx="6" fill="{GRID}" fill-opacity="0.45" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <rect x="92" y="148" width="56" height="28" rx="4" fill="{ACCENT}" fill-opacity="0.28" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(120, 166, "GaAs", size=10.5, weight="700", fill=INK, anchor="middle"),
        text(120, 208, "Resonant Cavity", size=9.8, weight="700", fill=ACCENT, anchor="middle"),
        text(210, 146, "• Basic freq-determining element:", size=10.5, fill=INK),
        text(220, 162, "Resonant Cavity (8-8A1)", size=10.8, weight="700", fill=ACCENT),
        text(210, 182, "• Operates via Negative Resistance", size=10.5, fill=INK),
        text(220, 198, "& Bulk-Effect (8-8A5)", size=10.8, weight="700", fill=TEAL),

        # Top-Right: Reflex klystron
        panel(452, 72, 404, 152, "Reflex Klystron (8-8A4, 8-8A6)", "Legacy vacuum-tube microwave LO with cavity + repeller"),
        f'  <rect x="480" y="146" width="38" height="32" rx="3" fill="{INK}" fill-opacity="0.75"/>',
        text(499, 166, "K", size=11, weight="700", fill=SURFACE, anchor="middle"),
        text(499, 194, "Cathode", size=9.2, fill=MUTED, anchor="middle"),
        f'  <rect x="546" y="132" width="54" height="60" rx="4" fill="{TEAL}" fill-opacity="0.16" stroke="{TEAL}" stroke-width="1.8"/>',
        text(573, 166, "Cavity", size=9.8, weight="700", fill=TEAL, anchor="middle"),
        f'  <line x1="628" y1="136" x2="628" y2="188" stroke="{RED}" stroke-width="4"/>',
        text(628, 202, "− Repeller", size=9.5, weight="700", fill=RED, anchor="middle"),
        f'  <line x1="518" y1="158" x2="622" y2="158" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e8k08-arr-amber)"/>',
        f'  <line x1="622" y1="168" x2="573" y2="168" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="3,2" marker-end="url(#e8k08-arr-amber)"/>',
        text(660, 146, "Primary / Coarse Freq:", size=10.3, fill=MUTED),
        text(660, 162, "Cavity Dimensions (8-8A4)", size=10.6, weight="700", fill=TEAL),
        text(660, 182, "Fine Adj / AFC:", size=10.3, fill=MUTED),
        text(660, 198, "Repeller Voltage (8-8A6)", size=10.6, weight="700", fill=RED),

        # Bottom-Left: CMOS vs TTL power vs frequency
        panel(24, 240, 404, 158, "CMOS vs. TTL Power vs. Frequency (8-8A3)", "Dynamic charging losses dominate CMOS at high clock rates"),
        f'  <line x1="66" y1="362" x2="394" y2="362" stroke="{INK}" stroke-width="1.5"/>',
        f'  <line x1="66" y1="362" x2="66" y2="294" stroke="{INK}" stroke-width="1.5"/>',
        f'  <line x1="66" y1="312" x2="386" y2="312" stroke="{ACCENT}" stroke-width="2.2" stroke-dasharray="6,3"/>',
        text(384, 305, "TTL (nearly flat)", size=9.8, weight="700", fill=ACCENT, anchor="end"),
        f'  <line x1="66" y1="358" x2="386" y2="316" stroke="{TEAL}" stroke-width="2.4"/>',
        text(226, 354, "CMOS (rises with frequency)", size=9.8, weight="700", fill=TEAL),
        text(230, 382, "At High Frequencies, CMOS Power ≈ TTL Power (8-8A3)", size=10.2, weight="700", fill=AMBER, anchor="middle"),

        # Bottom-Right: ADC methods
        panel(452, 240, 404, 158, "Analog-to-Digital Conversion Methods (8-8A2)", "Valid ADC topologies vs. exam distractor"),
        text(480, 308, "✓  Delta-Sigma Modulation", size=11.5, weight="600", fill=TEAL),
        text(480, 330, "✓  Switched-Capacitor", size=11.5, weight="600", fill=TEAL),
        text(480, 352, "✓  Dual-Slope Integration", size=11.5, weight="600", fill=TEAL),
        f'  <rect x="476" y="362" width="356" height="24" rx="5" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.2"/>',
        text(654, 378, "✗  Dynamic-Range Conversion (NOT an ADC!)", size=10.8, weight="700", fill=RED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "RADAR Local Oscillators, ADC Methods & CMOS Power",
        "Comparison of Gunn diode and reflex klystron microwave oscillators, CMOS vs TTL power vs frequency plot, and valid ADC methods.",
        "\n".join(parts),
        marker_prefix="e8k08",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
