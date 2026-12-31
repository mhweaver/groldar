"""Generate SVG diagram for Element 3 Key Topic 69: VOR Phase Radials."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt69" / "vor-phase-radials.svg"


def build() -> str:
    w, h = 920, 420
    cx, cy, r = 460, 224, 96
    parts = [
        text(24, 34, "VOR Azimuth Phase Principle: 30 RPS Radials vs. Magnetic North", size=17, weight="700"),
        text(24, 54, "Phase difference between two 30 Hz AC voltages (FM reference vs. AM variable) gives azimuth (3-69K1–3-69K6).", size=12, fill=MUTED),

        panel(24, 72, 872, 290, "VOR Ground Station Compass Rose (108.00–117.95 MHz)", "All radials are referenced to Magnetic North; variable signal rotates at 30 rev/sec (30 Hz)"),

        # Compass rose circles & radial spokes
        f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{BG}" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <circle cx="{cx}" cy="{cy}" r="62" fill="none" stroke="{GRID}" stroke-width="1"/>',
        f'  <line x1="{cx}" y1="{cy - r}" x2="{cx}" y2="{cy + r}" stroke="{GRID}" stroke-width="1.2" stroke-dasharray="4,3"/>',
        f'  <line x1="{cx - r}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="{GRID}" stroke-width="1.2" stroke-dasharray="4,3"/>',
        f'  <line x1="{cx - 68}" y1="{cy - 68}" x2="{cx + 68}" y2="{cy + 68}" stroke="{GRID}" stroke-width="1" stroke-dasharray="3,4"/>',
        f'  <line x1="{cx - 68}" y1="{cy + 68}" x2="{cx + 68}" y2="{cy - 68}" stroke="{GRID}" stroke-width="1" stroke-dasharray="3,4"/>',

        # Clockwise rotation arc
        f'  <path d="M {cx + 22} {cy - 40} A 45 45 0 0 1 {cx + 42} {cy + 16}" fill="none" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e3k69-arr-amber)"/>',
        text(cx, cy - 6, "VOR", size=13, weight="700", fill=ACCENT, anchor="middle"),
        text(cx, cy + 10, "30 rev/s", size=9.8, weight="600", fill=AMBER, anchor="middle"),
        text(cx, cy + 23, "(30 Hz)", size=9.4, fill=MUTED, anchor="middle"),

        # Cardinal callout boxes
        # Top: 360° Magnetic North (Teal highlight)
        f'  <rect x="616" y="88" width="256" height="58" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="2"/>',
        text(744, 108, "360° Magnetic North (3-69K5)", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(744, 125, "FM Ref & AM Var: IN PHASE (0° diff)", size=10.2, fill=INK, anchor="middle", mono=True),
        f'  <line x1="{cx}" y1="{cy - r}" x2="616" y2="117" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="4,3"/>',
        text(cx, cy - r - 8, "360° (0°)", size=11, weight="700", fill=TEAL, anchor="middle"),

        # Right: 090° East
        f'  <rect x="616" y="195" width="256" height="58" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(744, 216, "090° Magnetic East", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(744, 234, "90° Phase Difference", size=10.5, fill=INK, anchor="middle", mono=True),
        f'  <line x1="{cx + r}" y1="{cy}" x2="616" y2="{cy}" stroke="{ACCENT}" stroke-width="1.4"/>',

        # Bottom: 180° South
        f'  <rect x="616" y="286" width="256" height="58" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(744, 307, "180° Magnetic South", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(744, 325, "180° Phase Difference", size=10.5, fill=INK, anchor="middle", mono=True),
        f'  <line x1="{cx}" y1="{cy + r}" x2="616" y2="315" stroke="{ACCENT}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        text(cx, cy + r + 16, "180°", size=11, weight="700", fill=ACCENT, anchor="middle"),

        # Left: 270° West
        f'  <rect x="48" y="195" width="256" height="58" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(176, 216, "270° Magnetic West", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(176, 234, "270° Phase Difference", size=10.5, fill=INK, anchor="middle", mono=True),
        f'  <line x1="304" y1="{cy}" x2="{cx - r}" y2="{cy}" stroke="{ACCENT}" stroke-width="1.4"/>',

        # Bottom takeaway bar
        f'  <rect x="24" y="374" width="872" height="32" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(460, 395, "VOR measures phase difference between 2 AC voltages → Aircraft Azimuth Position (NOT distance!) (3-69K6)", size=11.5, weight="700", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "VOR Azimuth Phase Principle and Compass Rose Radials",
        "Compass rose centered on a VOR ground station showing the 30 RPS rotating variable signal and cardinal phase differences relative to magnetic north.",
        "\n".join(parts),
        marker_prefix="e3k69",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
