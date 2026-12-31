"""Generate SVG diagram for Element 8 Key Topic 24: RADAR AFC Servo Loop."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt24/radar-afc-servo-loop.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def box(x: float, y: float, w: float, h: float, title: str, sub1: str, sub2: str = "", stroke: str = ACCENT) -> str:
    parts = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{SURFACE}" stroke="{stroke}" stroke-width="1.8"/>',
        text(x + w / 2, y + (20 if sub2 else h / 2 - 3), title, size=11.0, weight="700", fill=INK, anchor="middle"),
        text(x + w / 2, y + (36 if sub2 else h / 2 + 13), sub1, size=9.1, fill=MUTED, anchor="middle"),
    ]
    if sub2:
        parts.append(text(x + w / 2, y + 50, sub2, size=8.7, weight="600", fill=stroke, anchor="middle"))
    return "\n".join(parts)


def build() -> str:
    w, h = 880, 420
    parts = [
        text(28, 34, "RADAR Automatic Frequency Control (AFC) Servo Loop", size=17, weight="700"),
        text(28, 54, "Closed-loop tracker: discriminator compares magnetron vs. klystron (Fig. 8A1 Block 50) and adjusts repeller (8-24C1–C6)", size=10.8, fill=MUTED),

        panel(24, 72, 832, 206, "Closed-Loop Frequency Tracking Path (8-24C1, C2, C3, C4, C6)", "AFC NEVER tunes the magnetron — it steers the klystron / LO repeller plate to hold a constant 30 or 60 MHz IF"),

        box(44, 126, 152, 62, "Magnetron Sample", "3.000 GHz (drifts UP)", "Fixed / unsteered", RED),
        f'  <line x1="196" y1="157" x2="228" y2="157" stroke="{RED}" stroke-width="1.8" marker-end="url(#e8k24-arr-red)"/>',

        box(232, 126, 126, 62, "AFC Mixer", "Magnetron vs. LO", "Beat = 60 MHz", ACCENT),
        f'  <line x1="358" y1="157" x2="390" y2="157" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8k24-arr-accent)"/>',

        box(394, 126, 134, 62, "AFC IF Amp", "60 MHz tuned", "Drives discr.", TEAL),
        f'  <line x1="528" y1="157" x2="560" y2="157" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8k24-arr-teal)"/>',

        box(564, 126, 266, 62, "Discriminator (Block 50)", "Compares mag. vs. klystron", "8-24C2, C3, C6", AMBER),

        # Feedback loop below
        f'  <path d="M 697 188 L 697 242 L 295 242 L 295 190" fill="none" stroke="{AMBER}" stroke-width="2.1" marker-end="url(#e8k24-arr-amber)"/>',
        f'  <rect x="378" y="216" width="248" height="44" rx="7" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.7"/>',
        text(502, 235, "Klystron LO Repeller Plate", size=10.8, weight="700", fill=AMBER, anchor="middle"),
        text(502, 250, "3.060 GHz (8-24C1, C4)", size=9.1, fill=INK, anchor="middle"),

        text(708, 224, "DC Error V", size=9.2, weight="700", fill=AMBER),
        text(222, 232, "Tracks mag. drift", size=8.8, weight="600", fill=TEAL, anchor="middle"),

        # Bottom panel: Repeller Polarity Rule
        panel(24, 294, 832, 106, "Repeller Polarity Rule — Worked Example (8-24C5)", "Keep the IF difference constant by steering the klystron in the SAME direction as the magnetron"),

        f'  <rect x="44" y="344" width="224" height="44" rx="6" fill="{RED}" fill-opacity="0.08" stroke="{RED}" stroke-width="1.4"/>',
        text(156, 362, "Magnetron Drifts HIGHER", size=10.2, weight="700", fill=RED, anchor="middle"),
        text(156, 378, "3.000 GHz → 3.005 GHz", size=9.4, fill=INK, anchor="middle", mono=True),

        f'  <line x1="270" y1="366" x2="310" y2="366" stroke="{ACCENT}" stroke-width="1.9" marker-end="url(#e8k24-arr-accent)"/>',

        f'  <rect x="314" y="344" width="234" height="44" rx="6" fill="{ACCENT}" fill-opacity="0.08" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(431, 362, "Klystron Must Go HIGHER", size=10.2, weight="700", fill=ACCENT, anchor="middle"),
        text(431, 378, "3.060 GHz → 3.065 GHz", size=9.4, fill=INK, anchor="middle", mono=True),

        f'  <line x1="550" y1="366" x2="590" y2="366" stroke="{TEAL}" stroke-width="1.9" marker-end="url(#e8k24-arr-teal)"/>',

        f'  <rect x="594" y="344" width="242" height="44" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.6"/>',
        text(715, 362, "Repeller MORE NEGATIVE", size=10.4, weight="700", fill=TEAL, anchor="middle"),
        text(715, 378, "Faster turnaround → Higher freq", size=9.0, fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "RADAR Automatic Frequency Control Servo Loop",
        "Closed-loop AFC diagram showing magnetron sample, AFC mixer, IF amp, discriminator (Fig. 8A1 Block 50), and DC error voltage steering the klystron LO repeller plate with the 3.000/3.060 GHz polarity rule.",
        "\n".join(parts),
        marker_prefix="e8k24",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
