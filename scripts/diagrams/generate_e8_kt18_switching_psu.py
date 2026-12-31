"""Generate SVG diagram for Element 8 Key Topic 18: Switching Power Supply, PWM, MOSFET, & Resonant Charging."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt18/radar-switching-psu-and-mosfet.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 456
    parts = [
        text(28, 34, "RADAR Switching Power Supply, Power MOSFET & Resonant HV", size=17, weight="700"),
        text(28, 54, "PWM duty-cycle load response, switching vs. linear efficiency, MOSFET model, and gate punch-through (8-18B1–8-18B6)", size=11.0, fill=MUTED),

        # Top panel: Fixed-Frequency PWM Switching Regulator
        panel(24, 72, 832, 206, "Fixed-Frequency PWM Switching Regulator (8-18B3, 8-18B4, 8-18B5)", "Efficiency is MUCH higher than linear supplies because the switch runs fully ON or fully OFF"),

        # Main path blocks
        f'  <rect x="44" y="138" width="90" height="48" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.7"/>',
        text(89, 160, "DC Input", size=10.5, weight="700", fill=INK, anchor="middle"),
        text(89, 174, "Unregulated", size=8.8, fill=MUTED, anchor="middle"),

        f'  <line x1="134" y1="162" x2="162" y2="162" stroke="{INK}" stroke-width="1.8" marker-end="url(#e8k18-arr-accent)"/>',

        f'  <rect x="164" y="134" width="136" height="56" rx="7" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.9"/>',
        text(232, 156, "Power MOSFET", size=10.8, weight="700", fill=ACCENT, anchor="middle"),
        text(232, 171, "High-speed switch", size=9.1, fill=INK, anchor="middle"),
        text(232, 183, "(ON/OFF only)", size=8.5, fill=MUTED, anchor="middle"),

        f'  <line x1="300" y1="162" x2="328" y2="162" stroke="{INK}" stroke-width="1.8" marker-end="url(#e8k18-arr-accent)"/>',

        f'  <rect x="330" y="138" width="108" height="48" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.7"/>',
        text(384, 159, "LC Output Filter", size=10.0, weight="700", fill=TEAL, anchor="middle"),
        text(384, 174, "Averages pulses", size=8.8, fill=MUTED, anchor="middle"),

        f'  <line x1="438" y1="162" x2="466" y2="162" stroke="{INK}" stroke-width="1.8" marker-end="url(#e8k18-arr-teal)"/>',

        f'  <rect x="468" y="138" width="90" height="48" rx="6" fill="{SURFACE}" stroke="{INK}" stroke-width="1.7"/>',
        text(513, 159, "Load (Z)", size=10.5, weight="700", fill=INK, anchor="middle"),
        text(513, 174, "Regulated V_out", size=8.7, fill=TEAL, anchor="middle"),

        # Feedback loop to PWM controller
        f'  <rect x="164" y="210" width="274" height="50" rx="6" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.6"/>',
        text(301, 231, "PWM Controller (8-18B3)", size=10.5, weight="700", fill=AMBER, anchor="middle"),
        text(301, 247, "Varies DUTY CYCLE to control V_out", size=9.4, fill=INK, anchor="middle"),
        f'  <path d="M 513 186 L 513 235 L 440 235" fill="none" stroke="{AMBER}" stroke-width="1.7" stroke-dasharray="4,3" marker-end="url(#e8k18-arr-amber)"/>',
        text(476, 229, "V_out feedback", size=8.6, fill=AMBER, anchor="middle"),
        f'  <line x1="232" y1="210" x2="232" y2="192" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e8k18-arr-amber)"/>',

        # Right side mini PWM waveforms inside top panel
        f'  <rect x="578" y="128" width="258" height="132" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(707, 146, "PWM Duty-Cycle Response (8-18B4)", size=10.2, weight="700", fill=ACCENT, anchor="middle"),

        text(592, 168, "Light load (High Z):", size=9.1, fill=MUTED),
        f'  <path d="M 592 194 L 610 194 L 610 176 L 634 176 L 634 194 L 690 194 L 690 176 L 714 176 L 714 194 L 770 194 L 770 176 L 794 176 L 794 194 L 820 194" fill="none" stroke="{TEAL}" stroke-width="2"/>',

        text(592, 216, "Heavy load (Z DECREASES → Wider ON):", size=9.1, weight="700", fill=AMBER),
        f'  <path d="M 592 244 L 610 244 L 610 226 L 668 226 L 668 244 L 690 244 L 690 226 L 748 226 L 748 244 L 770 244 L 770 226 L 820 226" fill="none" stroke="{AMBER}" stroke-width="2.3"/>',

        # Bottom-Left: Power MOSFET Model & Failure Mode
        panel(24, 294, 514, 138, "Power MOSFET Characteristics (8-18B2, 8-18B6)", "Zero junction offset when ON; thin SiO₂ gate oxide insulation"),
        f'  <rect x="44" y="348" width="146" height="66" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.5"/>',
        text(117, 371, "ON State (8-18B2)", size=10.2, weight="700", fill=TEAL, anchor="middle"),
        text(117, 389, "Pure Resistor", size=10.4, weight="700", fill=INK, anchor="middle"),
        text(117, 404, "R_DS(on) ≈ mΩ", size=8.9, fill=MUTED, anchor="middle"),

        f'  <rect x="206" y="348" width="146" height="66" rx="6" fill="{ACCENT}" fill-opacity="0.08" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(279, 371, "OFF State (8-18B2)", size=10.2, weight="700", fill=ACCENT, anchor="middle"),
        text(279, 389, "Mechanical Relay", size=10.4, weight="700", fill=INK, anchor="middle"),
        text(279, 404, "Open circuit", size=8.9, fill=MUTED, anchor="middle"),

        f'  <rect x="368" y="348" width="152" height="66" rx="6" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.5"/>',
        text(444, 371, "Input & Failure (B6)", size=10.0, weight="700", fill=RED, anchor="middle"),
        text(444, 388, "High Input Z", size=9.8, weight="700", fill=INK, anchor="middle"),
        text(444, 403, "Gate Punch-Through", size=9.1, weight="600", fill=RED, anchor="middle"),

        # Bottom-Right: Resonant Charging Benefit
        panel(556, 294, 300, 138, "Resonant HV Charging (8-18B1)", "Charges PFN to ≈ 2× DC supply voltage"),
        f'  <rect x="576" y="348" width="260" height="66" rx="6" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.5"/>',
        text(706, 373, "Reduces HV Power Supply", size=11.0, weight="700", fill=AMBER, anchor="middle"),
        text(706, 391, "Requirements", size=11.0, weight="700", fill=AMBER, anchor="middle"),
        text(706, 407, "Smaller XFMR, diodes & caps", size=9.0, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "RADAR Switching Power Supply and Power MOSFET",
        "Block diagram of a fixed-frequency PWM switching power supply showing duty-cycle increase when load impedance decreases, power MOSFET ON and OFF equivalent states with gate punch-through risk, and the HV supply advantage of resonant charging.",
        "\n".join(parts),
        marker_prefix="e8k18",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
