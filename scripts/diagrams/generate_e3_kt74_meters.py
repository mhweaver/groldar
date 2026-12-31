"""Generate SVG diagram for Element 3 Key Topic 74: Indicating Meters."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, CORE_STROKE, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt74" / "meter-multipliers-shunts-and-dmm.svg"


def build() -> str:
    w, h = 920, 480
    parts = [
        text(24, 34, "Indicating Meters: Multipliers, Shunts, Half-Scale Math & DMMs", size=17, weight="700"),
        text(24, 54, "Analog range-extension circuits, D'Arsonval sensitivity math, and bench tools (3-74L1–3-74L6).", size=12, fill=MUTED),
    ]

    # Top-Left: Voltmeter Series Multiplier (3-74L3)
    parts.append(panel(24, 72, 428, 184, "1. Voltmeter — Series Multiplier (3-74L3)", "High-value resistor in series increases voltage range"))
    # Circuit loop
    parts.append(f'  <line x1="70" y1="158" x2="145" y2="158" stroke="{ACCENT}" stroke-width="2.4"/>')
    parts.append(f'  <rect x="145" y="142" width="110" height="32" rx="4" fill="{BG}" stroke="{ACCENT}" stroke-width="2"/>')
    parts.append(text(200, 163, "R_mult (High Ω)", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True))
    parts.append(f'  <line x1="255" y1="158" x2="306" y2="158" stroke="{ACCENT}" stroke-width="2.4"/>')
    parts.append(f'  <circle cx="336" cy="158" r="28" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>')
    parts.append(text(336, 164, "M", size=18, weight="700", fill=INK, anchor="middle"))
    parts.append(f'  <line x1="364" y1="158" x2="412" y2="158" stroke="{ACCENT}" stroke-width="2.4"/>')
    parts.append(f'  <circle cx="70" cy="158" r="4" fill="{ACCENT}"/>')
    parts.append(f'  <circle cx="412" cy="158" r="4" fill="{ACCENT}"/>')
    parts.append(text(70, 146, "+ V_in", size=11, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(412, 146, "−", size=13, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(f'  <rect x="52" y="204" width="372" height="34" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.3"/>')
    parts.append(text(238, 226, "Series multiplier drops excess voltage → Increases V range", size=11.5, weight="700", fill=ACCENT, anchor="middle"))

    # Top-Right: Ammeter Parallel Shunt (3-74L4)
    parts.append(panel(468, 72, 428, 184, "2. Ammeter — Parallel Shunt (3-74L4)", "Low-value resistor in parallel increases ampere range"))
    parts.append(f'  <line x1="510" y1="164" x2="578" y2="164" stroke="{TEAL}" stroke-width="2.6"/>')
    parts.append(f'  <line x1="786" y1="164" x2="854" y2="164" stroke="{TEAL}" stroke-width="2.6"/>')
    parts.append(f'  <circle cx="578" cy="164" r="3.8" fill="{TEAL}"/>')
    parts.append(f'  <circle cx="786" cy="164" r="3.8" fill="{TEAL}"/>')
    # Top branch: Meter
    parts.append(f'  <path d="M 578 164 L 578 134 L 656 134" fill="none" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'  <path d="M 708 134 L 786 134 L 786 164" fill="none" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'  <circle cx="682" cy="134" r="24" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
    parts.append(text(682, 140, "M", size=16, weight="700", fill=INK, anchor="middle"))
    # Bottom branch: Shunt
    parts.append(f'  <path d="M 578 164 L 578 184 L 620 184" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    parts.append(f'  <rect x="620" y="170" width="124" height="28" rx="4" fill="{BG}" stroke="{TEAL}" stroke-width="2.2"/>')
    parts.append(text(682, 189, "R_shunt (Low Ω)", size=10.5, weight="700", fill=TEAL, anchor="middle", mono=True))
    parts.append(f'  <path d="M 744 184 L 786 184 L 786 164" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    parts.append(text(532, 152, "I_in →", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(f'  <rect x="496" y="208" width="372" height="30" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.3"/>')
    parts.append(text(682, 228, "Parallel shunt bypasses excess current → Increases A range", size=11.5, weight="700", fill=TEAL, anchor="middle"))

    # Bottom-Left: Half-Scale Deflection Math (3-74L2)
    parts.append(panel(24, 272, 428, 184, "3. Half-Scale Deflection Math (3-74L2)", "50 µA full-scale movement, 2,000 Ω internal resistance"))
    # Analog arc dial
    parts.append(f'  <path d="M 80 398 A 92 92 0 0 1 256 398" fill="none" stroke="{GRID}" stroke-width="10" stroke-linecap="round"/>')
    parts.append(f'  <path d="M 80 398 A 92 92 0 0 1 168 306" fill="none" stroke="{AMBER}" stroke-width="10" stroke-linecap="round"/>')
    parts.append(f'  <line x1="168" y1="398" x2="168" y2="314" stroke="{AMBER}" stroke-width="3" marker-end="url(#e3k74-arr-amber)"/>')
    parts.append(f'  <circle cx="168" cy="398" r="6" fill="{INK}"/>')
    parts.append(text(78, 420, "0 µA", size=10.5, fill=MUTED, anchor="middle"))
    parts.append(text(168, 299, "25 µA (50%)", size=10.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(258, 420, "50 µA", size=10.5, fill=MUTED, anchor="middle"))
    # Formula card
    parts.append(f'  <rect x="280" y="328" width="154" height="106" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.5"/>')
    parts.append(text(357, 354, "I = 50 µA / 2 = 25 µA", size=10.5, fill=INK, anchor="middle", mono=True))
    parts.append(text(357, 376, "E = I × R", size=11, weight="700", fill=MUTED, anchor="middle", mono=True))
    parts.append(text(357, 396, "= 25×10⁻⁶ × 2,000", size=10.5, fill=INK, anchor="middle", mono=True))
    parts.append(text(357, 420, "= 0.05 V", size=14, weight="700", fill=AMBER, anchor="middle", mono=True))

    # Bottom-Right: 3½-Digit DMM & Bench Tools (3-74L1, L5, L6)
    parts.append(panel(468, 272, 428, 184, "4. 3½-Digit DMM & Bench Tools (3-74L1, L5, L6)", "Half-digit extends accuracy on lower part of range"))
    # LCD display
    parts.append(f'  <rect x="492" y="324" width="184" height="66" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>')
    parts.append(f'  <rect x="504" y="334" width="34" height="46" rx="4" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>')
    parts.append(text(521, 367, "1", size=28, weight="700", fill=AMBER, anchor="middle", mono=True))
    parts.append(text(606, 367, ". 9 9 9", size=26, weight="700", fill=INK, anchor="middle", mono=True))
    parts.append(text(584, 412, "½ digit = 0 or 1 only", size=10.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(584, 428, "Extended lower-range accuracy", size=10, fill=MUTED, anchor="middle"))
    # Logic probe & SWR cards
    parts.append(f'  <rect x="694" y="324" width="182" height="48" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>')
    parts.append(text(785, 344, "Logic Probe (3-74L5)", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(785, 361, "High / Low digital states", size=10, fill=MUTED, anchor="middle"))
    parts.append(f'  <rect x="694" y="384" width="182" height="48" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>')
    parts.append(text(785, 404, "SWR Meter (3-74L6)", size=11, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(785, 421, "Verifies antenna function", size=10, fill=MUTED, anchor="middle"))

    return svg_doc(
        w, h,
        "Indicating Meters: Multipliers, Shunts, Half-Scale Math and DMMs",
        "2x2 diagram showing voltmeter series multiplier, ammeter parallel shunt, half-scale deflection math yielding 0.05 V, and 3.5-digit DMM with logic probe and SWR meter.",
        "\n".join(parts),
        marker_prefix="e3k74",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
