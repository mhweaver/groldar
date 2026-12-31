"""Generate SVG diagram for Element 8 Key Topic 49: Installation."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt49/shipboard-radar-installation-rules.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 420
    parts = [
        text(28, 34, "Shipboard RADAR Installation Standards (Key Topic 49)", size=17, weight="700"),
        text(28, 54, "Unshadowed mast location, straight vertical waveguide runs, S-band coax option, and EMI bonding (8-49F1–F6)", size=10.5, fill=MUTED),

        # Ship profile container (left side)
        panel(24, 72, 430, 326, "Ship Masthead & Waveguide Profile", "Clear line-of-sight with dry, straight feedline"),
        # Waterline
        f'  <line x1="44" y1="364" x2="434" y2="364" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="8,4"/>',
        # Hull
        f'  <path d="M 60 326 L 390 326 L 368 364 L 84 364 Z" fill="{CORE}" fill-opacity="0.4" stroke="{CORE_STROKE}" stroke-width="1.8"/>',
        # Bridge / wheelhouse
        f'  <rect x="132" y="266" width="136" height="60" rx="4" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.8"/>',
        text(200, 300, "Wheelhouse", size=10, weight="700", fill=INK, anchor="middle"),
        # Funnel behind mast
        f'  <path d="M 294 326 L 294 238 L 326 238 L 336 326 Z" fill="{CORE}" fill-opacity="0.55" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
        text(312, 232, "Funnel", size=8.5, fill=MUTED, anchor="middle"),
        # Mast
        f'  <line x1="200" y1="266" x2="200" y2="148" stroke="{CORE_STROKE}" stroke-width="6"/>',
        # Radar scanner above funnel
        f'  <rect x="150" y="136" width="100" height="12" rx="3" fill="{TEAL}"/>',
        # Unshadowed horizon sight line
        f'  <line x1="250" y1="142" x2="424" y2="142" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="5,3" marker-end="url(#e8e49-arr-teal)"/>',
        text(336, 134, "Unshadowed!", size=9, weight="700", fill=TEAL, anchor="middle"),
        # Straight vertical waveguide run highlighted
        f'  <line x1="212" y1="148" x2="212" y2="274" stroke="{AMBER}" stroke-width="3.5"/>',
        text(224, 212, "Straight vertical", size=8.8, weight="700", fill=AMBER),
        text(224, 224, "waveguide run", size=8.8, fill=AMBER),
        # Ground strap inside wheelhouse
        f'  <line x1="170" y1="326" x2="170" y2="352" stroke="{ACCENT}" stroke-width="3"/>',
        text(162, 348, "Bond", size=8.4, weight="700", fill=ACCENT, anchor="end"),

        # Four Installation Standard Cards (right side)
        panel(470, 72, 406, 74, "1. Top Priority Location (8-49F6)", "Avoid funnels, cranes, and masts"),
        text(486, 134, "Choose a location NOT shadowed by other structures.", size=9.6, weight="700", fill=TEAL),

        panel(470, 156, 406, 74, "2. Waveguide Routing (8-49F3, F4, F5)", "Straightness & moisture prevention"),
        text(486, 218, "Install straight (less distortion); avoid long horizontal runs (moisture).", size=9.2, weight="700", fill=AMBER),

        panel(470, 240, 406, 74, "3. S-Band Coax Option (8-49F1)", "3 GHz marine radar feedline choice"),
        text(486, 302, "Reasonable S-band losses with lower installation cost.", size=9.6, weight="700", fill=ACCENT),

        panel(470, 324, 406, 74, "4. Eliminate Comm RX EMI (8-49F2)", "Radio room & bridge bonding"),
        text(486, 386, "Properly ground, bond, and shield all radar units.", size=9.6, weight="700", fill=RED),
    ]
    return svg_doc(
        w, h,
        "Shipboard RADAR Installation Standards",
        "Ship masthead profile showing an unshadowed scanner above the funnel, straight vertical waveguide routing, S-band coax option, and proper grounding, bonding, and shielding.",
        "\n".join(parts),
        marker_prefix="e8e49",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
