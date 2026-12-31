"""Generate SVG diagram for Element 8 Key Topic 22: Marine RADAR IF Amplifier Strip."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt22/radar-if-strip-bw-and-log-gain.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 440
    parts = [
        text(28, 34, "Marine RADAR 30 / 60 MHz IF Amplifier Strip", size=17, weight="700"),
        text(28, 54, "Adaptive bandwidth, 120 dB voltage gain math, logarithmic dynamic range, AGC/IAGC span, and overcoupling (8-22C1–C6)", size=10.8, fill=MUTED),

        # Top panel: Multi-stage IF strip
        panel(24, 72, 832, 166, "Multi-Stage IF Amplifier Strip (Usual IF: 30 or 60 MHz — 8-22C2)", "Shielded high-gain stages boost microvolt mixer output to detector-ready volts"),

        f'  <rect x="44" y="130" width="96" height="54" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(92, 154, "2 µV In", size=11.5, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(92, 171, "from Mixer", size=9.2, fill=MUTED, anchor="middle"),
        f'  <line x1="140" y1="157" x2="170" y2="157" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8k22-arr-accent)"/>',

        # 3 IF stages
        f'  <rect x="174" y="124" width="388" height="66" rx="8" fill="{ACCENT}" fill-opacity="0.05" stroke="{ACCENT}" stroke-width="1.5" stroke-dasharray="5,3"/>',
        f'  <polygon points="194,136 194,178 264,157" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(219, 161, "IF 1", size=10, weight="700", fill=ACCENT, anchor="middle"),
        f'  <line x1="264" y1="157" x2="314" y2="157" stroke="{ACCENT}" stroke-width="1.6"/>',
        f'  <polygon points="314,136 314,178 384,157" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(339, 161, "IF 2", size=10, weight="700", fill=ACCENT, anchor="middle"),
        f'  <line x1="384" y1="157" x2="434" y2="157" stroke="{ACCENT}" stroke-width="1.6"/>',
        f'  <polygon points="434,136 434,178 504,157" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(459, 161, "IF 3", size=10, weight="700", fill=ACCENT, anchor="middle"),
        text(528, 152, "···", size=16, weight="700", fill=ACCENT, anchor="middle"),

        f'  <line x1="562" y1="157" x2="594" y2="157" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e8k22-arr-amber)"/>',
        f'  <rect x="598" y="130" width="96" height="54" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.6"/>',
        text(646, 154, "2 V Out", size=11.5, weight="700", fill=AMBER, anchor="middle", mono=True),
        text(646, 171, "to Detector", size=9.2, fill=MUTED, anchor="middle"),

        # Gain math badge
        f'  <rect x="708" y="128" width="132" height="58" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.6"/>',
        text(774, 148, "Voltage Gain", size=9.8, weight="700", fill=TEAL, anchor="middle"),
        text(774, 164, "20 log₁₀(10⁶)", size=9.6, fill=INK, anchor="middle", mono=True),
        text(774, 180, "= 120 dB (C6)", size=10.6, weight="700", fill=TEAL, anchor="middle", mono=True),

        # AGC/IAGC feedback bar + Overcoupling warning
        f'  <path d="M 646 184 L 646 212 L 230 212 L 230 192" fill="none" stroke="{AMBER}" stroke-width="1.6" marker-end="url(#e8k22-arr-amber)"/>',
        text(420, 226, "AGC / IAGC Control Range: 20 to 40 dB (8-22C5)", size=9.6, weight="700", fill=AMBER, anchor="middle"),
        f'  <rect x="688" y="200" width="152" height="28" rx="5" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.3"/>',
        text(764, 218, "Overcoupling → Osc. (C1)", size=9.0, weight="700", fill=RED, anchor="middle"),

        # Bottom-Left: Adaptive IF Bandwidth
        panel(24, 254, 408, 162, "Adaptive IF Bandwidth (8-22C3)", "Centered on 60 MHz — switched with pulse width & range"),
        f'  <line x1="56" y1="382" x2="404" y2="382" stroke="{GRID}" stroke-width="1.4"/>',
        f'  <line x1="230" y1="306" x2="230" y2="386" stroke="{GRID}" stroke-width="1" stroke-dasharray="3,3"/>',
        text(230, 398, "60 MHz", size=9.0, fill=MUTED, anchor="middle", mono=True),
        # Wide curve (Teal)
        f'  <path d="M 88 382 Q 112 316 146 316 L 314 316 Q 348 316 372 382" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="2.2"/>',
        # Narrow curve (Accent)
        f'  <path d="M 182 382 Q 198 312 230 312 Q 262 312 278 382" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-width="2.2"/>',
        text(118, 308, "WIDE BW", size=9.5, weight="700", fill=TEAL, anchor="middle"),
        text(118, 322, "Short range", size=8.6, fill=MUTED, anchor="middle"),
        text(344, 308, "NARROW BW", size=9.5, weight="700", fill=ACCENT, anchor="middle"),
        text(344, 322, "Long range", size=8.6, fill=MUTED, anchor="middle"),

        # Bottom-Right: Logarithmic vs Linear IF
        panel(448, 254, 408, 162, "Logarithmic vs. Linear IF (8-22C4)", "Log IF compresses strong clutter for greater dynamic range"),
        f'  <line x1="490" y1="382" x2="824" y2="382" stroke="{GRID}" stroke-width="1.4"/>',
        f'  <line x1="490" y1="306" x2="490" y2="382" stroke="{GRID}" stroke-width="1.4"/>',
        text(656, 398, "Input Signal Strength (dB)", size=9.0, fill=MUTED, anchor="middle"),
        # Linear IF clips flat
        f'  <path d="M 490 382 L 585 322 L 814 322" fill="none" stroke="{RED}" stroke-width="2.0" stroke-dasharray="5,3"/>',
        text(764, 315, "Linear IF (clips early)", size=9.0, weight="600", fill=RED, anchor="middle"),
        # Log IF smooth curve
        f'  <path d="M 490 382 Q 550 344 650 330 T 814 304" fill="none" stroke="{TEAL}" stroke-width="2.5"/>',
        text(742, 352, "Logarithmic IF", size=9.8, weight="700", fill=TEAL, anchor="middle"),
        text(742, 366, "Greater Dynamic Range!", size=9.0, fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Marine RADAR IF Amplifier Strip",
        "Diagram of a 30/60 MHz marine radar IF strip showing 120 dB gain math, AGC/IAGC 20-40 dB range, overcoupling warning, adaptive short/long range bandwidth curves, and logarithmic vs linear dynamic range.",
        "\n".join(parts),
        marker_prefix="e8k22",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
