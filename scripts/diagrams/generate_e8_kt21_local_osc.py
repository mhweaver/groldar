"""Generate SVG diagram for Element 8 Key Topic 21: RADAR Local Oscillators (Klystron & Gunn)."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt21/radar-lo-klystron-gunn-afc.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 410
    parts = [
        text(28, 34, "RADAR Receiver Local Oscillators: Klystron & Gunn Diode", size=17, weight="700"),
        text(28, 54, "Reflex klystron (Fig. 8A1 Block 48), Gunn diode solid-state option, coarse cavity vs. fine repeller AFC tuning (8-21C1–C6)", size=10.8, fill=MUTED),

        # Left Panel: Reflex Klystron cross-section
        panel(24, 72, 512, 314, "Reflex Klystron LO — Fig. 8A1 Block 48", "Two tuning mechanisms: mechanical cavity size (coarse) & repeller voltage (fine / AFC)"),

        # Outer tube body
        f'  <rect x="66" y="160" width="320" height="106" rx="14" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="2.0"/>',
        # Cathode / Heater (left)
        f'  <rect x="86" y="190" width="22" height="46" rx="4" fill="{AMBER}" fill-opacity="0.25" stroke="{AMBER}" stroke-width="1.6"/>',
        text(97, 252, "Cathode", size=9.0, fill=MUTED, anchor="middle"),

        # Resonant cavity block (center)
        f'  <path d="M168 160 L168 192 L192 192 L192 178 L272 178 L272 192 L294 192 L294 160" fill="{CORE}" fill-opacity="0.35" stroke="{ACCENT}" stroke-width="1.8"/>',
        f'  <path d="M168 266 L168 234 L192 234 L192 248 L272 248 L272 234 L294 234 L294 266" fill="{CORE}" fill-opacity="0.35" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(231, 217, "Resonant Cavity", size=10.2, weight="700", fill=ACCENT, anchor="middle"),

        # Electron beam dashed arrows
        f'  <line x1="112" y1="205" x2="322" y2="205" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="5,3" marker-end="url(#e8k21-arr-teal)"/>',
        f'  <line x1="322" y1="223" x2="178" y2="223" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="5,3" marker-end="url(#e8k21-arr-teal)"/>',

        # Mechanical tuning screw above cavity
        f'  <rect x="220" y="128" width="22" height="32" rx="2" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="1.4"/>',
        f'  <rect x="210" y="122" width="42" height="8" rx="2" fill="{CORE_STROKE}"/>',
        text(266, 134, "LARGE changes (coarse):", size=9.6, weight="700", fill=ACCENT),
        text(266, 148, "Adjust resonant cavity size (8-21C6)", size=9.0, fill=MUTED),

        # Repeller plate (right)
        f'  <rect x="336" y="180" width="16" height="66" rx="3" fill="{AMBER}" fill-opacity="0.3" stroke="{AMBER}" stroke-width="2"/>',
        text(344, 260, "Repeller", size=9.0, weight="600", fill=AMBER, anchor="middle"),

        # Lead from repeller to AFC box
        f'  <path d="M352 213 L416 213 L416 296" fill="none" stroke="{AMBER}" stroke-width="2" marker-end="url(#e8k21-arr-amber)"/>',
        f'  <rect x="314" y="298" width="204" height="70" rx="7" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.7"/>',
        text(416, 319, "AFC Discriminator Error V", size=10.4, weight="700", fill=AMBER, anchor="middle"),
        text(416, 336, "SMALL / FINE changes (8-21C6):", size=9.3, weight="600", fill=INK, anchor="middle"),
        text(416, 352, "Adjust repeller voltage (8-21C1, C5)", size=9.0, fill=MUTED, anchor="middle"),

        # RF probe out
        f'  <rect x="48" y="298" width="240" height="70" rx="7" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="1.5"/>',
        text(168, 320, "How AFC Locks the Klystron", size=10.4, weight="700", fill=TEAL, anchor="middle"),
        text(168, 338, "Keeps LO on frequency constantly", size=9.4, fill=INK, anchor="middle"),
        text(168, 354, "to track magnetron drift (8-21C1)", size=9.0, fill=MUTED, anchor="middle"),

        # Right Panel: LO Device Options
        panel(554, 72, 302, 314, "RADAR LO Device Options", "Tube vs. solid-state sources (8-21C2–C4)"),

        f'  <rect x="574" y="138" width="262" height="100" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(705, 166, "Reflex Klystron", size=13, weight="700", fill=ACCENT, anchor="middle"),
        text(705, 185, "Classic Microwave Vacuum Tube", size=10, fill=INK, anchor="middle"),
        text(705, 203, "Fig. 8A1 Block 48 • Repeller-tuned", size=9.2, fill=MUTED, anchor="middle"),
        text(705, 222, "8-21C2, 8-21C3, 8-21C4", size=9.2, weight="600", fill=ACCENT, anchor="middle"),

        f'  <rect x="574" y="260" width="262" height="100" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(705, 288, "Gunn Diode", size=13, weight="700", fill=TEAL, anchor="middle"),
        text(705, 307, "Modern Solid-State Oscillator", size=10, fill=INK, anchor="middle"),
        text(705, 325, "Compact, low-voltage, reliable", size=9.2, fill=MUTED, anchor="middle"),
        text(705, 344, "8-21C2, 8-21C4", size=9.2, weight="600", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "RADAR Receiver Local Oscillators",
        "Reflex klystron cross-section showing mechanical cavity tuning for large frequency changes and AFC repeller voltage tuning for fine frequency tracking, paired with Gunn diode solid-state option.",
        "\n".join(parts),
        marker_prefix="e8k21",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
