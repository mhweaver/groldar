"""Generate SVG diagram for Element 3 Key Topic 47: Butterworth, Constant-k, and m-Derived Filters."""

from pathlib import Path
from style import (
    ACCENT, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt47" / "butterworth-constantk-mderived.svg"


def build() -> str:
    w, h = 920, 320
    parts = [
        text(24, 34, "Filter Design Prototypes Compared", size=17, weight="700"),
        text(24, 54, "Butterworth maximizes passband flatness; Constant-k attenuates far out; m-Derived notches sharply near cutoff.", size=12, fill=MUTED),

        # Column 1: Butterworth
        panel(24, 72, 278, 228, "1. Butterworth (3-47F6)", "Maximally flat over passband"),
        f'<line x1="50" y1="234" x2="278" y2="234" stroke="{INK}" stroke-width="1.5"/>',
        f'<line x1="50" y1="138" x2="50" y2="234" stroke="{INK}" stroke-width="1.5"/>',
        f'<path d="M 50 156 L 156 156 Q 190 158 214 196 L 266 232" fill="none" stroke="{TEAL}" stroke-width="2.8"/>',
        text(112, 149, "0 dB Flat — No Ripple", size=10, weight="700", fill=TEAL, anchor="middle"),
        text(163, 260, "Zero passband ripple", size=11.5, weight="600", fill=TEAL, anchor="middle"),
        text(163, 278, "Smooth monotonic roll-off", size=10.5, fill=MUTED, anchor="middle"),

        # Column 2: Constant-k
        panel(321, 72, 278, 228, "2. Constant-k (3-47F5)", "High attenuation far from cutoff"),
        f'<line x1="347" y1="234" x2="575" y2="234" stroke="{INK}" stroke-width="1.5"/>',
        f'<line x1="347" y1="138" x2="347" y2="234" stroke="{INK}" stroke-width="1.5"/>',
        f'<path d="M 347 156 L 428 156 Q 464 162 496 202 L 568 232" fill="none" stroke="{ACCENT}" stroke-width="2.8"/>',
        text(516, 186, "Deep Far-Out", size=10, weight="700", fill=ACCENT, anchor="middle"),
        text(516, 199, "Attenuation", size=10, weight="700", fill=ACCENT, anchor="middle"),
        text(460, 260, "Gentle knee near cutoff", size=11.5, weight="600", fill=ACCENT, anchor="middle"),
        text(460, 278, "Strong stopband far away", size=10.5, fill=MUTED, anchor="middle"),

        # Column 3: m-Derived
        panel(618, 72, 278, 228, "3. m-Derived (3-46F6, 3-47F4)", "Steep trap notch right past cutoff"),
        f'<line x1="644" y1="234" x2="872" y2="234" stroke="{INK}" stroke-width="1.5"/>',
        f'<line x1="644" y1="138" x2="644" y2="234" stroke="{INK}" stroke-width="1.5"/>',
        f'<path d="M 644 156 L 732 156 L 758 232 L 792 198 Q 832 206 868 220" fill="none" stroke="{RED}" stroke-width="2.8"/>',
        text(758, 250, "Trap Notch", size=9.5, weight="700", fill=RED, anchor="middle"),
        text(757, 266, "Razor-sharp notch near cutoff", size=11.5, weight="600", fill=RED, anchor="middle"),
        text(757, 282, "Often paired with Constant-k", size=10.5, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Butterworth, Constant-k, and m-Derived Filter Comparison",
        "Three-column amplitude vs frequency response comparison of Butterworth, Constant-k, and m-Derived filters.",
        "\n".join(parts),
        marker_prefix="e3k47",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
