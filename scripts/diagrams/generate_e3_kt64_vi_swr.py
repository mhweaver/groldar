"""Generate SVG diagram for Element 3 Key Topic 64: Half-Wave V/I & SWR Power."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt64" / "halfwave-vi-and-swr-power.svg"


def build() -> str:
    w, h = 920, 410
    parts = [
        text(24, 34, "Half-Wave Dipole V/I Distribution, SWR Power & Harmonic Attenuation", size=17, weight="700"),
        text(24, 54, "Voltage and current standing waves along a λ/2 dipole plus core RF power formulas (3-64J1–3-64J6).", size=12, fill=MUTED),

        # Top panel: Dipole V/I curves
        panel(24, 72, 872, 198, "Half-Wave Dipole (λ/2) Voltage & Current Standing Waves (3-64J4)", "Maximum current at the center feedpoint; maximum voltage at both open ends"),

        # Dipole wire
        f'  <line x1="120" y1="210" x2="452" y2="210" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>',
        f'  <line x1="468" y1="210" x2="800" y2="210" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>',
        f'  <circle cx="460" cy="210" r="5" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <line x1="455" y1="215" x2="455" y2="246" stroke="{MUTED}" stroke-width="1.6"/>',
        f'  <line x1="465" y1="215" x2="465" y2="246" stroke="{MUTED}" stroke-width="1.6"/>',

        # Insulator ends
        f'  <circle cx="114" cy="210" r="5" fill="{BG}" stroke="{AMBER}" stroke-width="2"/>',
        f'  <circle cx="806" cy="210" r="5" fill="{BG}" stroke="{AMBER}" stroke-width="2"/>',

        # Current curve (I - Solid Teal, max at center, zero at ends)
        f'  <path d="M 120 210 Q 460 66 800 210" fill="none" stroke="{TEAL}" stroke-width="3"/>',
        # Voltage curve (E - Dashed Amber, min at center, max at ends)
        f'  <path d="M 120 132 Q 290 210 460 210 Q 630 210 800 132" fill="none" stroke="{AMBER}" stroke-width="2.6" stroke-dasharray="7,5"/>',

        # Labels on curves
        text(460, 128, "Current I_max (Center)", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(460, 260, "Feedpoint: I_max, E_min (~73 Ω)", size=10.5, weight="600", fill=INK, anchor="middle"),
        text(120, 122, "E_max (I = 0)", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(800, 122, "E_max (I = 0)", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(120, 232, "High-Z End", size=10, fill=MUTED, anchor="middle"),
        text(800, 232, "High-Z End", size=10, fill=MUTED, anchor="middle"),

        # Legend
        f'  <line x1="650" y1="96" x2="682" y2="96" stroke="{TEAL}" stroke-width="3"/>',
        text(688, 100, "Current (I)", size=10.5, fill=TEAL, weight="600"),
        f'  <line x1="766" y1="96" x2="798" y2="96" stroke="{AMBER}" stroke-width="2.6" stroke-dasharray="6,4"/>',
        text(804, 100, "Voltage (E)", size=10.5, fill=AMBER, weight="600"),

        # Bottom 3-card math strip
        panel(24, 286, 278, 102, "1. Line Current (3-64J1)", "From P = I²R  →  I = √(P / R)"),
        f'  <rect x="40" y="338" width="246" height="36" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(163, 360, "√(1872 W / 52 Ω) = √36 = 6 A", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True),

        panel(321, 286, 278, 102, "2. SWR & Net Power (3-64J3, J6)", "Best SWR = 1:1 (perfect match)"),
        f'  <rect x="337" y="338" width="246" height="36" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.3"/>',
        text(460, 360, "30 W Fwd − 5 W Ref = 25 W", size=11, weight="700", fill=TEAL, anchor="middle", mono=True),

        panel(618, 286, 278, 102, "3. Harmonic dB (3-64J5)", "10·log₁₀(500 W / 0.5 W)"),
        f'  <rect x="634" y="338" width="246" height="36" rx="5" fill="{BG}" stroke="{AMBER}" stroke-width="1.3"/>',
        text(757, 360, "10·log₁₀(1000) = 30 dB", size=11, weight="700", fill=AMBER, anchor="middle", mono=True),
    ]
    return svg_doc(
        w, h,
        "Half-Wave Dipole V/I Distribution, SWR Power and Harmonic Attenuation",
        "Voltage and current curves along a half-wave dipole alongside worked examples for line current, net radiated power, and harmonic attenuation.",
        "\n".join(parts),
        marker_prefix="e3k64",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
