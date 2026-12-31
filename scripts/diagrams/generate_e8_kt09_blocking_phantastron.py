"""Generate SVG diagram for Element 8 Key Topic 9: Blocking Oscillator, Phantastron & Magnetron Safety."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt09/blocking-phantastron-magnetron.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 340
    parts = [
        text(28, 34, "Blocking Oscillator, Phantastron & Magnetron HV Safety", size=17, weight="700"),
        text(28, 54, "Timing spike generation, linear sweep ramps, and grounded-anode magnetron shock hazard (8-9A1, 8-9A3, 8-9A6)", size=11.5, fill=MUTED),

        # Card 1: Blocking oscillator
        panel(24, 74, 268, 242, "Blocking Oscillator (8-9A1)", "Sharp narrow trigger spikes"),
        f'  <line x1="48" y1="216" x2="268" y2="216" stroke="{INK}" stroke-width="1.5"/>',
        f'  <path d="M 60 216 L 64 140 L 70 216 L 76 238 L 138 216 L 142 140 L 148 216 L 154 238 L 216 216 L 220 140 L 226 216" fill="none" stroke="{ACCENT}" stroke-width="2.2"/>',
        f'  <line x1="66" y1="132" x2="144" y2="132" stroke="{AMBER}" stroke-width="1.5" marker-start="url(#e8k09-arr-amber)" marker-end="url(#e8k09-arr-amber)"/>',
        text(105, 124, "T = R × C", size=11, weight="700", fill=AMBER, anchor="middle", mono=True),
        text(158, 272, "RC recovery time between", size=10.5, fill=MUTED, anchor="middle"),
        text(158, 289, "pulses sets oscillation period", size=10.5, fill=MUTED, anchor="middle"),

        # Card 2: Phantastron
        panel(306, 74, 268, 242, "Phantastron (8-9A3)", "Triggered linear ramp generator"),
        f'  <line x1="330" y1="176" x2="394" y2="176" stroke="{INK}" stroke-width="1.4"/>',
        f'  <path d="M 344 176 L 344 148 L 352 148 L 352 176" fill="none" stroke="{AMBER}" stroke-width="2"/>',
        text(362, 142, "Trigger", size=9.8, weight="700", fill=AMBER, anchor="middle"),
        f'  <line x1="398" y1="162" x2="432" y2="162" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8k09-arr-teal)"/>',
        f'  <line x1="438" y1="226" x2="554" y2="226" stroke="{INK}" stroke-width="1.4"/>',
        f'  <path d="M 444 226 L 444 148 L 534 226 L 550 226" fill="none" stroke="{TEAL}" stroke-width="2.4"/>',
        text(496, 178, "Linear", size=10, weight="700", fill=TEAL),
        text(496, 192, "Ramp", size=10, weight="700", fill=TEAL),
        text(440, 272, "Produces precision linear voltage", size=10.5, fill=MUTED, anchor="middle"),
        text(440, 289, "ramp for radar ranging / sweeps", size=10.5, fill=MUTED, anchor="middle"),

        # Card 3: Magnetron HV safety
        panel(588, 74, 268, 242, "Magnetron Safety (8-9A6)", "Anode grounded; filament at HV!"),
        f'  <circle cx="722" cy="182" r="52" fill="{GRID}" fill-opacity="0.5" stroke="{INK}" stroke-width="2.2"/>',
        f'  <circle cx="722" cy="182" r="20" fill="{RED}" fill-opacity="0.22" stroke="{RED}" stroke-width="2.2"/>',
        text(722, 186, "−HV", size=10.5, weight="700", fill=RED, anchor="middle"),
        text(722, 148, "Anode Block = 0 V", size=9.6, weight="700", fill=INK, anchor="middle"),
        f'  <rect x="608" y="250" width="228" height="48" rx="6" fill="{RED}" fill-opacity="0.11" stroke="{RED}" stroke-width="1.5"/>',
        text(722, 270, "DANGER: Filament Carries", size=10.5, weight="700", fill=RED, anchor="middle"),
        text(722, 287, "Pulsed High Voltage (−10 kV+)", size=10.5, weight="700", fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Blocking Oscillator, Phantastron & Magnetron HV Safety",
        "Three-card reference showing blocking oscillator T = R×C spikes, phantastron triggered linear ramp, and grounded-anode magnetron with high-voltage filament warning.",
        "\n".join(parts),
        marker_prefix="e8k09",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
