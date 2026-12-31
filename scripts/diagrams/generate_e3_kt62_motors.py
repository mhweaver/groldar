"""Generate SVG diagram for Element 3 Key Topic 62: DC Motors, AC Generators & HP Math."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt62" / "dc-motors-ac-gen-and-hp-math.svg"


def build() -> str:
    w, h = 920, 420
    parts = [
        text(24, 34, "DC Motor Runaway Physics, AC Generator Control & Horsepower Math", size=17, weight="700"),
        text(24, 54, "Weakening magnetic field flux makes a DC motor accelerate; AC alternator output is set by DC field current (3-62I1–3-62I6).", size=12, fill=MUTED),

        # Top-Left: DC Motor Speed Law
        panel(24, 72, 428, 198, "1. DC Motor Speed Law: Speed ∝ Back EMF / Φ", "A weaker magnetic field (Φ) always causes overspeed"),

        f'  <rect x="44" y="128" width="388" height="58" rx="6" fill="{BG}" stroke="{RED}" stroke-width="1.5"/>',
        text(58, 149, "Series DC Motor — Load Removed (3-62I1)", size=11.5, weight="700", fill=RED),
        text(58, 169, "Load gone → I ↓ → Φ ↓ → Accelerates until it falls apart!", size=10.5, fill=INK),

        f'  <rect x="44" y="198" width="388" height="58" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.5"/>',
        text(58, 219, "Shunt DC Motor — Open Field (3-62I2)", size=11.5, weight="700", fill=AMBER),
        text(58, 239, "Shunt field opens → Φ collapses → Motor speeds up!", size=10.5, fill=INK),

        # Top-Right: Generators
        panel(468, 72, 428, 198, "2. Generators & Voltage Regulation (3-62I3, I6)", "Field current controls output of separately-excited AC alternator"),

        # Rheostat + DC field
        f'  <rect x="488" y="132" width="132" height="54" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.6"/>',
        text(554, 154, "DC Field Current", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(554, 171, "(Variable Rheostat)", size=9.8, fill=MUTED, anchor="middle"),

        f'  <line x1="620" y1="159" x2="652" y2="159" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k62-arr-amber)"/>',

        # AC Alternator
        f'  <rect x="656" y="128" width="116" height="62" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(714, 155, "AC Gen", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        text(714, 173, "Const. RPM", size=10, fill=MUTED, anchor="middle"),

        f'  <line x1="772" y1="159" x2="800" y2="159" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k62-arr-teal)"/>',

        f'  <rect x="804" y="134" width="72" height="50" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(840, 155, "AC Out", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(840, 171, "V_out", size=10, fill=INK, anchor="middle", mono=True),

        f'  <rect x="488" y="204" width="388" height="50" rx="6" fill="{BG}" stroke="{GRID}" stroke-width="1.2"/>',
        text(682, 224, "Shunt DC Generator Voltage Regulation (3-62I3):", size=10.5, weight="700", fill=INK, anchor="middle"),
        text(682, 241, "Voltage fluctuations from full load to no-load", size=10.5, fill=MUTED, anchor="middle"),

        # Bottom banner: Motor Line Current Calculator
        panel(24, 286, 872, 114, "3. Motor Line Current Calculator  (1 HP = 746 W)", "Always divide output watts by efficiency (η) — and power factor (PF) for AC motors"),

        f'  <rect x="44" y="336" width="406" height="50" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(247, 356, "AC Motor (3-62I4):  I = (HP × 746) / (V × η × PF)", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(247, 376, "(7 × 746) / (120 × 0.95 × 0.8) = 57.2 A", size=11.5, weight="700", fill=INK, anchor="middle", mono=True),

        f'  <rect x="470" y="336" width="406" height="50" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(673, 356, "DC Motor (3-62I5):  I = (HP × 746) / (V × η)", size=11, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(673, 376, "(3 × 746) / (100 × 0.85) = 26.3 A", size=11.5, weight="700", fill=INK, anchor="middle", mono=True),
    ]

    return svg_doc(
        w, h,
        "DC Motor Runaway Physics, AC Generator Control, and Horsepower Math",
        "Diagram illustrating series and shunt DC motor runaway conditions, separately-excited AC alternator field current control, and AC/DC horsepower current formulas.",
        "\n".join(parts),
        marker_prefix="e3k62",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
