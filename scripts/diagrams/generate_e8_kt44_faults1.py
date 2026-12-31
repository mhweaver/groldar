"""Generate SVG diagram for Element 8 Key Topic 44: Equipment Faults-1 (PPI Fault Gallery)."""

from pathlib import Path
from style import ACCENT, AMBER, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt44/ppi-display-fault-gallery.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def mini_screen(cx: float, cy: float, r: float = 42) -> str:
    return f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}" fill-opacity="0.90" stroke="{CORE_STROKE}" stroke-width="1.8"/>'


def build() -> str:
    w, h = 900, 440
    parts = [
        text(28, 34, "Visual RADAR Screen Fault Diagnosis Gallery (Key Topic 44)", size=17, weight="700"),
        text(28, 54, "Recognize all six classic bridge display symptoms on sight (8-44F1 through 8-44F6)", size=10.5, fill=MUTED),

        # Row 1
        panel(24, 72, 274, 168, "1. Blank Center — STC (8-44F1)", "Shrinks on higher range"),
        mini_screen(92, 168, 40),
        f'  <circle cx="92" cy="168" r="32" fill="none" stroke="{TEAL}" stroke-width="1" stroke-dasharray="3,2"/>',
        f'  <circle cx="92" cy="168" r="16" fill="{SURFACE}" fill-opacity="0.18" stroke="{AMBER}" stroke-width="1.6"/>',
        text(146, 152, "Front-Panel Control:", size=9.2, weight="700", fill=AMBER),
        text(146, 166, "STC Misadjusted", size=9.8, weight="700", fill=INK),
        text(146, 182, "Turn STC down", size=8.8, fill=MUTED),
        text(146, 195, "to restore center", size=8.8, fill=MUTED),

        panel(313, 72, 274, 168, "2. Oval Range Rings (8-44F2)", "Stretched ellipse instead of circle"),
        mini_screen(381, 168, 40),
        f'  <ellipse cx="381" cy="168" rx="34" ry="20" fill="none" stroke="{RED}" stroke-width="1.5"/>',
        f'  <ellipse cx="381" cy="168" rx="18" ry="10" fill="none" stroke="{RED}" stroke-width="1.5"/>',
        text(435, 152, "Defective Circuit:", size=9.2, weight="700", fill=RED),
        text(435, 166, "Sweep Generation", size=9.8, weight="700", fill=INK),
        text(435, 182, "Horizontal / vertical", size=8.8, fill=MUTED),
        text(435, 195, "gain mismatch", size=8.8, fill=MUTED),

        panel(602, 72, 274, 168, "3. Blank Center — TR (8-44F3)", "Persists even with STC off"),
        mini_screen(670, 168, 40),
        f'  <circle cx="670" cy="168" r="32" fill="none" stroke="{TEAL}" stroke-width="1" stroke-dasharray="3,2"/>',
        f'  <circle cx="670" cy="168" r="18" fill="{SURFACE}" fill-opacity="0.18" stroke="{RED}" stroke-width="1.8"/>',
        text(724, 152, "Defective Hardware:", size=9.2, weight="700", fill=RED),
        text(724, 166, "TR / TRL Cell", size=9.8, weight="700", fill=INK),
        text(724, 182, "Slow recovery after", size=8.8, fill=MUTED),
        text(724, 195, "transmit pulse", size=8.8, fill=MUTED),

        # Row 2
        panel(24, 254, 274, 168, "4. Concave Bent Pier (8-44F4)", "Straight dock bends near center"),
        mini_screen(92, 350, 40),
        f'  <path d="M 60 330 Q 92 346 124 330" fill="none" stroke="{AMBER}" stroke-width="2.6"/>',
        f'  <line x1="60" y1="330" x2="124" y2="330" stroke="{TEAL}" stroke-width="1" stroke-dasharray="3,2"/>',
        text(146, 334, "Adjustment Fix:", size=9.2, weight="700", fill=AMBER),
        text(146, 348, "Waveguide Comp.", size=9.8, weight="700", fill=INK),
        text(146, 362, "Delay Line", size=9.8, weight="700", fill=INK),
        text(146, 378, "(fixes timing offset)", size=8.8, fill=MUTED),

        panel(313, 254, 274, 168, "5. Fixed Bright Ring (8-44F5)", "Same radius on all digital ranges"),
        mini_screen(381, 350, 40),
        f'  <circle cx="381" cy="350" r="24" fill="none" stroke="{TEAL}" stroke-width="6"/>',
        text(435, 334, "Faulty Digital Part:", size=9.2, weight="700", fill=ACCENT),
        text(435, 348, "Video Storage RAM", size=9.8, weight="700", fill=INK),
        text(435, 362, "or Shift Register", size=9.8, weight="700", fill=INK),
        text(435, 378, "(stuck bright bit)", size=8.8, fill=MUTED),

        panel(602, 254, 274, 168, "6. Missing Block (8-44F6)", "Rectangular cutout on raster screen"),
        f'  <rect x="34" y="314" width="116" height="72" rx="4" fill="{INK}" fill-opacity="0.90" stroke="{CORE_STROKE}" stroke-width="1.8"/>' if False else "",
        f'  <rect x="614" y="314" width="104" height="72" rx="4" fill="{INK}" fill-opacity="0.90" stroke="{CORE_STROKE}" stroke-width="1.8"/>',
        f'  <rect x="636" y="328" width="38" height="28" fill="{SURFACE}" stroke="{RED}" stroke-width="1.6"/>',
        text(730, 334, "Faulty Digital Area:", size=9.2, weight="700", fill=RED),
        text(730, 348, "Memory Area", size=9.8, weight="700", fill=INK),
        text(730, 362, "Failure", size=9.8, weight="700", fill=INK),
        text(730, 378, "(dead RAM block)", size=8.8, fill=MUTED),
    ]
    return svg_doc(
        w, h,
        "Visual RADAR Screen Fault Diagnosis Gallery",
        "Six-panel visual reference showing classic radar screen faults: STC blank center, oval range rings, TR slow recovery, concave bent pier, fixed bright ring, and missing rectangular memory block.",
        "\n".join(parts),
        marker_prefix="e8e44",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
