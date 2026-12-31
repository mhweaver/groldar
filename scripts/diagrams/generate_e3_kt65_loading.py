"""Generate SVG diagram for Element 3 Key Topic 65: Electrical Loading & Radiation."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt65" / "electrical-loading-and-radiation.svg"


def build() -> str:
    w, h = 920, 410
    parts = [
        text(24, 34, "Electrical Loading (L vs. C), 1/4-Wave Vertical & E+H Fields", size=17, weight="700"),
        text(24, 54, "Omnidirectional vertical reception, perpendicular E and H fields, and series reactive tuning (3-65J1–3-65J6).", size=12, fill=MUTED),

        # Left panel: 1/4-wave vertical & E+H fields
        panel(24, 72, 428, 316, "1. 1/4-Wave Vertical & E+H Fields (3-65J1, J3)", "Equal horizontal reception; orthogonal electric & magnetic waves"),

        # Top-down circular omni pattern
        f'  <circle cx="150" cy="212" r="68" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="6,4"/>',
        f'  <circle cx="150" cy="212" r="46" fill="none" stroke="{GRID}" stroke-width="1"/>',
        f'  <circle cx="150" cy="212" r="5" fill="{ACCENT}"/>',
        f'  <line x1="150" y1="136" x2="150" y2="288" stroke="{GRID}" stroke-width="1"/>',
        f'  <line x1="74" y1="212" x2="226" y2="212" stroke="{GRID}" stroke-width="1"/>',
        text(150, 128, "N", size=10, fill=MUTED, anchor="middle"),
        text(150, 300, "S", size=10, fill=MUTED, anchor="middle"),
        text(66, 216, "W", size=10, fill=MUTED, anchor="end"),
        text(234, 216, "E", size=10, fill=MUTED, anchor="start"),
        text(150, 326, "1/4-Wave Vertical (3-65J1)", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(150, 344, "Omnidirectional horizontal", size=10, fill=MUTED, anchor="middle"),
        text(150, 358, "pattern (all directions equal)", size=10, fill=MUTED, anchor="middle"),

        # Right half of left panel: E and H fields
        f'  <line x1="270" y1="212" x2="424" y2="212" stroke="{MUTED}" stroke-width="1.4" marker-end="url(#e3k65-arr-accent)"/>',
        # E vertical arrows
        f'  <line x1="316" y1="212" x2="316" y2="158" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k65-arr-accent)"/>',
        f'  <line x1="316" y1="212" x2="316" y2="266" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k65-arr-accent)"/>',
        text(316, 146, "E (Electro-Static)", size=10, weight="700", fill=ACCENT, anchor="middle"),
        # H diagonal arrows
        f'  <line x1="354" y1="212" x2="386" y2="180" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e3k65-arr-amber)"/>',
        f'  <line x1="354" y1="212" x2="322" y2="244" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e3k65-arr-amber)"/>',
        text(390, 174, "H (Magnetic)", size=10, weight="700", fill=AMBER, anchor="middle"),
        text(350, 326, "λ/2 Dipole Fields (3-65J3)", size=11, weight="700", fill=INK, anchor="middle"),
        text(350, 344, "Both Electro-Magnetic (H)", size=10, fill=MUTED, anchor="middle"),
        text(350, 358, "& Electro-Static (E) fields", size=10, fill=MUTED, anchor="middle"),

        # Right panel: Series Reactive Loading
        panel(468, 72, 428, 316, "2. Series Reactive Tuning (3-65J2, J4, J5, J6)", "Adding inductance vs. capacitance in series with an antenna"),

        # Series COIL card
        f'  <rect x="490" y="132" width="384" height="114" rx="8" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(510, 156, "Add Series COIL / Inductor (3-65J2, J5, J6)", size=12, weight="700", fill=ACCENT),
        # Coil icon
        f'  <line x1="514" y1="196" x2="536" y2="196" stroke="{ACCENT}" stroke-width="2.2"/>',
        f'  <path d="M 536 196 C 536 178, 554 178, 554 196 C 554 178, 572 178, 572 196 C 572 178, 590 178, 590 196" fill="none" stroke="{ACCENT}" stroke-width="2.2"/>',
        f'  <line x1="590" y1="196" x2="612" y2="196" stroke="{ACCENT}" stroke-width="2.2"/>',
        text(628, 180, "• Electrically LENGTHENS antenna", size=10.8, fill=INK),
        text(628, 198, "• LOWERS resonant frequency (f_r ↓)", size=10.8, fill=INK),
        text(628, 216, "• DECREASES bandwidth (higher Q)", size=10.8, weight="600", fill=ACCENT),

        # Series CAPACITOR card
        f'  <rect x="490" y="260" width="384" height="106" rx="8" fill="{BG}" stroke="{AMBER}" stroke-width="1.6"/>',
        text(510, 284, "Add Series CAPACITOR (3-65J4)", size=12, weight="700", fill=AMBER),
        # Capacitor icon
        f'  <line x1="514" y1="322" x2="554" y2="322" stroke="{AMBER}" stroke-width="2.2"/>',
        f'  <line x1="554" y1="306" x2="554" y2="338" stroke="{AMBER}" stroke-width="2.8"/>',
        f'  <line x1="570" y1="306" x2="570" y2="338" stroke="{AMBER}" stroke-width="2.8"/>',
        f'  <line x1="570" y1="322" x2="612" y2="322" stroke="{AMBER}" stroke-width="2.2"/>',
        text(628, 308, "• Electrically SHORTENS antenna", size=10.8, fill=INK),
        text(628, 326, "• INCREASES resonant frequency (f_r ↑)", size=10.8, weight="600", fill=AMBER),
        text(628, 344, "• Cancels excess inductive reactance", size=10.8, fill=MUTED),
    ]
    return svg_doc(
        w, h,
        "Electrical Loading, Quarter-Wave Vertical and E+H Fields",
        "Diagram comparing quarter-wave vertical omnidirectional reception, orthogonal E and H fields, and series coil versus capacitor loading.",
        "\n".join(parts),
        marker_prefix="e3k65",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
