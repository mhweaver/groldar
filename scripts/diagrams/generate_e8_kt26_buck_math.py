"""Generate SVG diagram for Element 8 Key Topic 26: Buck Converter Math, Isolation & MOSFET Gate."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt26/buck-math-and-isolation.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 390
    parts = [
        text(28, 34, "Buck Switching Supply Math, Isolation Safety & MOSFET Gate", size=17, weight="700"),
        text(28, 54, "Duty-cycle output voltage math (8-26C2), line isolation transformer safety (8-26C1), and MOSFET gate swing (8-26C5)", size=10.8, fill=MUTED),

        # Left Panel: Buck Converter Math
        panel(24, 72, 434, 294, "Buck Converter Math (8-26C2)", "f_s = 20 kHz  →  T = 1 / 20 kHz = 50 µs"),

        # Pulse train
        f'  <line x1="48" y1="216" x2="434" y2="216" stroke="{GRID}" stroke-width="1.3"/>',
        f'  <path d="M 52 216 L 52 152 L 154 152 L 154 216 L 240 216 L 240 152 L 342 152 L 342 216 L 428 216" fill="none" stroke="{TEAL}" stroke-width="2.6"/>',
        # Brackets / Labels
        text(103, 144, "t_ON = 27 µs", size=9.8, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(197, 206, "t_OFF = 23 µs", size=9.0, fill=MUTED, anchor="middle", mono=True),
        f'  <line x1="52" y1="232" x2="240" y2="232" stroke="{ACCENT}" stroke-width="1.5" marker-start="url(#e8k26-arr-accent)" marker-end="url(#e8k26-arr-accent)"/>',
        text(146, 248, "Period T = 50 µs  (Duty Cycle = 27/50 = 0.54)", size=9.6, weight="600", fill=ACCENT, anchor="middle", mono=True),

        # Formula box
        f'  <rect x="44" y="268" width="394" height="80" rx="7" fill="{ACCENT}" fill-opacity="0.08" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(241, 293, "V_out = V_in × (t_ON / T)", size=12, weight="700", fill=INK, anchor="middle", mono=True),
        text(241, 314, "V_out = 165 V × (27 µs / 50 µs) = 165 V × 0.54", size=10.2, fill=MUTED, anchor="middle", mono=True),
        text(241, 336, "= 89.1 V DC Output", size=13.5, weight="700", fill=TEAL, anchor="middle", mono=True),

        # Right Panel: Safety & MOSFET Gate
        panel(476, 72, 380, 294, "Bench Safety & MOSFET Gate Drive", "Critical SMPS troubleshooting checks (8-26C1, C5)"),

        # Top warning card
        f'  <rect x="496" y="132" width="340" height="104" rx="7" fill="{RED}" fill-opacity="0.09" stroke="{RED}" stroke-width="1.8"/>',
        text(666, 158, "⚠  NO Line Isolation Transformer?", size=12, weight="700", fill=RED, anchor="middle"),
        text(666, 180, "A grounded oscilloscope probe clip", size=10.2, fill=INK, anchor="middle"),
        text(666, 198, "WILL short & destroy the SMPS!", size=10.2, weight="700", fill=RED, anchor="middle"),
        text(666, 220, "Always check for line isolation first (8-26C1)", size=9.2, fill=MUTED, anchor="middle"),

        # Bottom MOSFET card
        f'  <rect x="496" y="252" width="340" height="96" rx="7" fill="{AMBER}" fill-opacity="0.09" stroke="{AMBER}" stroke-width="1.7"/>',
        text(666, 274, "Power MOSFET Gate Drive (8-26C5)", size=11.4, weight="700", fill=AMBER, anchor="middle"),
        f'  <path d="M 526 322 L 580 322 L 580 290 L 650 290 L 650 322 L 716 322 L 716 290 L 786 290 L 786 322" fill="none" stroke="{AMBER}" stroke-width="2.3"/>',
        text(615, 285, "High (>2 V)", size=8.6, weight="700", fill=AMBER, anchor="middle"),
        text(683, 336, "Low → High Swing: > 2 Volts", size=9.6, weight="700", fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Buck Switching Supply Math, Isolation Safety and MOSFET Gate",
        "Buck converter duty-cycle pulse train calculating 89.1 V DC output, line isolation transformer safety warning for grounded scope probes, and MOSFET gate drive > 2 V swing.",
        "\n".join(parts),
        marker_prefix="e8k26",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
