"""Generate SVG diagram for Element 3 Key Topic 46: IF Stage Roles & Filter Families."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt46" / "if-stages-and-filter-families.svg"


def build() -> str:
    w, h = 920, 420
    parts = [
        text(24, 34, "IF Stage Division of Labor & Chebyshev vs. m-Derived Filter Shapes", size=17, weight="700"),
        text(24, 54, "First IF drives selectivity; final IF drives gain. Filter prototypes trade passband flatness for skirt steepness.", size=12, fill=MUTED),

        # Top panel: IF Strip roles
        panel(24, 70, 872, 118, "1. Superheterodyne IF Strip Roles", "Selecting IF frequency balances Image Rejection vs. Selectivity (3-46F2)"),

        f'<rect x="52" y="124" width="136" height="48" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.6"/>',
        text(120, 152, "1st Mixer", size=12.5, weight="700", fill=INK, anchor="middle"),
        f'<line x1="188" y1="148" x2="226" y2="148" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k46-arr-accent)"/>',

        f'<rect x="230" y="118" width="218" height="60" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2.2"/>',
        text(339, 141, "1st IF Stage", size=12.5, weight="700", fill=TEAL, anchor="middle"),
        text(339, 158, "Primary: SELECTIVITY (3-46F3)", size=10.5, weight="600", fill=INK, anchor="middle"),
        text(339, 171, "Narrow roofing / crystal filter", size=9.5, fill=MUTED, anchor="middle"),
        f'<line x1="448" y1="148" x2="486" y2="148" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k46-arr-accent)"/>',

        f'<rect x="490" y="118" width="218" height="60" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2.2"/>',
        text(599, 141, "Final IF Stage", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        text(599, 158, "Primary: GAIN (3-46F1)", size=10.5, weight="600", fill=INK, anchor="middle"),
        text(599, 171, "Brings signal up for detection", size=9.5, fill=MUTED, anchor="middle"),
        f'<line x1="708" y1="148" x2="746" y2="148" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e3k46-arr-accent)"/>',

        f'<rect x="750" y="124" width="120" height="48" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.6"/>',
        text(810, 152, "Detector", size=12.5, weight="700", fill=INK, anchor="middle"),

        # Bottom-Left: Chebyshev vs Butterworth
        panel(24, 204, 426, 198, "2. Chebyshev vs. Butterworth", "Chebyshev allows passband ripple for steeper roll-off (3-46F5)"),
        f'<line x1="60" y1="372" x2="424" y2="372" stroke="{INK}" stroke-width="1.5"/>',
        f'<line x1="60" y1="262" x2="60" y2="372" stroke="{INK}" stroke-width="1.5"/>',
        # Butterworth (flat, gentler skirt)
        f'<path d="M 60 284 L 220 284 Q 262 284 290 326 L 348 368" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="5,3"/>',
        text(165, 274, "Butterworth (flat)", size=10.5, fill=MUTED, anchor="middle"),
        # Chebyshev (ripples in passband, steeper cliff)
        f'<path d="M 60 284 Q 82 272 104 284 Q 126 296 148 284 Q 170 272 192 284 Q 214 296 234 284 L 254 366 L 310 370" fill="none" stroke="{ACCENT}" stroke-width="2.5"/>',
        text(146, 314, "Passband Ripple", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(336, 326, "Steeper Skirt", size=10.5, weight="700", fill=ACCENT, anchor="middle"),

        # Bottom-Right: m-Derived vs Constant-k
        panel(470, 204, 426, 198, "3. m-Derived vs. Constant-k", "m-Derived adds a deep trap notch right past cutoff (3-46F6)"),
        f'<line x1="506" y1="372" x2="870" y2="372" stroke="{INK}" stroke-width="1.5"/>',
        f'<line x1="506" y1="262" x2="506" y2="372" stroke="{INK}" stroke-width="1.5"/>',
        # Constant-k gentle rolloff
        f'<path d="M 506 284 L 642 284 Q 704 292 752 332 L 856 368" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="5,3"/>',
        text(790, 328, "Constant-k", size=10.5, fill=MUTED, anchor="middle"),
        # m-Derived sharp notch close to cutoff
        f'<path d="M 506 284 L 640 284 L 672 370 L 714 334 Q 778 344 856 364" fill="none" stroke="{RED}" stroke-width="2.5"/>',
        text(672, 390, "Sharp Trap Notch", size=10.5, weight="700", fill=RED, anchor="middle"),
        text(578, 274, "Passband", size=10.5, fill=INK, anchor="middle"),
        text(768, 278, "Near-Cutoff Notch", size=10.5, weight="700", fill=RED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "IF Stage Roles and Filter Families",
        "Diagram comparing 1st IF selectivity vs final IF gain, plus Chebyshev passband ripple and m-derived near-cutoff notch responses.",
        "\n".join(parts),
        marker_prefix="e3k46",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
