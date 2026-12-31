"""Generate SVG diagram for Element 3 Key Topic 60: Battery Cells, Trickle Charge & Capacity."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt60" / "battery-cells-trickle-capacity.svg"


def build() -> str:
    w, h = 920, 420
    parts = [
        text(24, 34, "Battery Cell Voltages, Trickle-Charge Resistor & Reserve Capacity", size=17, weight="700"),
        text(24, 54, "Cell chemistry sets nominal voltage; hydrogen venting requires safety; series resistance sets trickle current (3-60I1–3-60I6).", size=12, fill=MUTED),

        # Top-Left: Cell Voltages & Safety
        panel(24, 72, 428, 198, "1. Cell Voltages & Safety (3-60I1, I4–I6)", "Standard commercial battery chemistries"),

        # Lead-Acid card
        f'  <rect x="44" y="128" width="186" height="122" rx="7" fill="{BG}" stroke="{RED}" stroke-width="1.5"/>',
        text(137, 152, "Lead-Acid Cell", size=12.5, weight="700", fill=INK, anchor="middle"),
        text(137, 178, "2.06 V", size=20, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(137, 195, "Fully Charged (3-60I5)", size=9.8, fill=MUTED, anchor="middle"),
        f'  <rect x="56" y="206" width="162" height="34" rx="4" fill="{SURFACE}" stroke="{RED}" stroke-width="1.2"/>',
        text(137, 221, "⚠ Charging Emits", size=9.8, weight="700", fill=RED, anchor="middle"),
        text(137, 234, "HYDROGEN Gas (3-60I1)", size=9.5, weight="700", fill=RED, anchor="middle"),

        # NiCad card
        f'  <rect x="246" y="128" width="186" height="122" rx="7" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(339, 152, "NiCad Cell", size=12.5, weight="700", fill=INK, anchor="middle"),
        text(339, 178, "1.25 V", size=20, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(339, 195, "Operating (3-60I6)", size=9.8, fill=MUTED, anchor="middle"),
        f'  <rect x="258" y="206" width="162" height="34" rx="4" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.2"/>',
        text(339, 221, "12 Cells in Series =", size=9.8, weight="600", fill=INK, anchor="middle"),
        text(339, 234, "12 × 1.25 V = 15 V (I4)", size=9.8, weight="700", fill=TEAL, anchor="middle", mono=True),

        # Top-Right: Trickle-Charge Circuit
        panel(468, 72, 428, 198, "2. Series Trickle-Charge Resistor (3-60I2)", "Limit charging current to 0.5 A from a 110 V DC line"),

        # Simple loop schematic
        f'  <rect x="492" y="148" width="96" height="58" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(540, 172, "110 V DC", size=12, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(540, 190, "Source (+/−)", size=9.8, fill=MUTED, anchor="middle"),

        f'  <line x1="588" y1="164" x2="624" y2="164" stroke="{INK}" stroke-width="2"/>',
        f'  <rect x="624" y="148" width="112" height="32" rx="4" fill="{BG}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(680, 168, "R = 195 Ω", size=11.5, weight="700", fill=AMBER, anchor="middle", mono=True),
        f'  <line x1="736" y1="164" x2="774" y2="164" stroke="{INK}" stroke-width="2" marker-end="url(#e3k60-arr-accent)"/>',

        f'  <rect x="778" y="148" width="98" height="58" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(827, 172, "12.5 V Batt.", size=11.5, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(827, 190, "Opposing (+)", size=9.8, fill=MUTED, anchor="middle"),

        # Return wire
        f'  <path d="M 827 206 L 827 224 L 540 224 L 540 206" fill="none" stroke="{INK}" stroke-width="1.8"/>',
        text(680, 139, "Drops 97.5 V at I = 0.5 A", size=10, weight="600", fill=AMBER, anchor="middle"),
        text(682, 248, "R = (110 − 12.5) / 0.5 = 97.5 / 0.5 = 195 Ω", size=11.5, weight="700", fill=ACCENT, anchor="middle", mono=True),

        # Bottom banner: 6-Hour Reserve Capacity
        panel(24, 286, 872, 114, "3. 6-Hour Emergency Reserve Battery Sizing (3-60I3)", "Multiply total average current draw by required operating hours"),

        f'  <rect x="44" y="336" width="194" height="48" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(141, 356, "TX (70% × 40 A)", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(141, 374, "= 28.0 A", size=13, weight="700", fill=INK, anchor="middle", mono=True),

        text(252, 366, "+", size=20, weight="700", fill=MUTED, anchor="middle"),

        f'  <rect x="268" y="336" width="136" height="48" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(336, 356, "Emergency Light", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(336, 374, "= 1.5 A", size=13, weight="700", fill=INK, anchor="middle", mono=True),

        text(419, 366, "=", size=20, weight="700", fill=MUTED, anchor="middle"),

        f'  <rect x="434" y="336" width="166" height="48" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.4"/>',
        text(517, 356, "29.5 A Total × 6 h", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(517, 374, "Reserve Spec", size=11, fill=MUTED, anchor="middle"),

        text(618, 366, "=", size=20, weight="700", fill=MUTED, anchor="middle"),

        f'  <rect x="636" y="336" width="238" height="48" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2"/>',
        text(755, 366, "177 Ampere-Hours (Ah)", size=15, weight="700", fill=TEAL, anchor="middle", mono=True),
    ]

    return svg_doc(
        w, h,
        "Lead-Acid vs. NiCad Cells, Trickle-Charge Resistor, and Reserve Capacity",
        "Battery cell voltage specs, hydrogen safety warning, series trickle-charge resistor calculation, and 6-hour 177 Ah reserve battery sizing.",
        "\n".join(parts),
        marker_prefix="e3k60",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
