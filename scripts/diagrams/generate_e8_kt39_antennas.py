"""Generate SVG diagram for Element 8 Key Topic 39: Antenna Systems."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt39/slotted-waveguide-array-and-beamwidth.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 440
    parts = [
        text(28, 34, "Marine Slotted Waveguide Array & Horizontal Beamwidth", size=17, weight="700"),
        text(28, 54, "End-fed frequency scan & squint offset (8-39E1, E2, E4, E6), plus length vs. bearing resolution (8-39E3, E5)", size=10.5, fill=MUTED),

        # Top Panel: End-Fed Slotted Waveguide Array
        panel(24, 72, 852, 178, "1. End-Fed Slotted Waveguide Array (8-39E1, E2, E4, E6)", "Most common commercial marine RADAR antenna — radiates slightly offset from broadside"),
        # Waveguide bar
        f'  <rect x="190" y="176" width="460" height="32" rx="4" fill="{CORE}" fill-opacity="0.45" stroke="{CORE_STROKE}" stroke-width="1.8"/>',
        # Feed input (left)
        f'  <rect x="86" y="180" width="96" height="24" rx="5" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(134, 196, "End Feed In", size=10, weight="700", fill=ACCENT, anchor="middle"),
        f'  <line x1="182" y1="192" x2="194" y2="192" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8e39-arr-accent)"/>',
        # Matched load (right)
        f'  <rect x="658" y="180" width="126" height="24" rx="5" fill="{AMBER}" fill-opacity="0.14" stroke="{AMBER}" stroke-width="1.3"/>',
        text(721, 196, "Matched Load", size=10, weight="700", fill=AMBER, anchor="middle"),
        f'  <line x1="650" y1="192" x2="658" y2="192" stroke="{AMBER}" stroke-width="2"/>',
        # Slanted slots along the waveguide
        *[
            f'  <line x1="{220 + i * 36}" y1="183" x2="{226 + i * 36}" y2="201" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
            for i in range(12)
        ],
        # Dashed 90 deg broadside reference
        f'  <line x1="420" y1="176" x2="420" y2="104" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="5,4"/>',
        text(412, 114, "90° Broadside", size=9.2, fill=MUTED, anchor="end"),
        # Tilted actual radiated beam (squint)
        f'  <path d="M 420 176 L 456 102 L 496 102 Z" fill="{TEAL}" fill-opacity="0.22" stroke="{TEAL}" stroke-width="1.6"/>',
        f'  <line x1="420" y1="176" x2="476" y2="96" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8e39-arr-teal)"/>',
        text(508, 114, "Squint Offset (8-39E4):", size=9.6, weight="700", fill=TEAL),
        text(508, 128, "Several degrees off perpendicular", size=9.2, fill=INK),
        # Frequency scan arrow
        f'  <line x1="452" y1="146" x2="500" y2="146" stroke="{AMBER}" stroke-width="1.5" marker-start="url(#e8e39-arr-amber)" marker-end="url(#e8e39-arr-amber)"/>',
        text(508, 150, "Frequency scan shifts beam w/ freq (8-39E1)", size=9.2, weight="600", fill=AMBER),
        text(420, 232, "Slotted waveguide array = compact, low-wind-load marine standard (8-39E2, E6)", size=9.8, weight="600", fill=INK, anchor="middle"),

        # Bottom Left: Short Antenna (Wide Beam)
        panel(24, 266, 416, 150, "2a. Short Antenna → Wide Beamwidth", "Poor bearing resolution — merges nearby targets"),
        f'  <rect x="112" y="334" width="14" height="28" rx="2" fill="{CORE_STROKE}"/>',
        f'  <path d="M 126 348 L 340 312 L 340 384 Z" fill="{RED}" fill-opacity="0.14" stroke="{RED}" stroke-width="1.5"/>',
        f'  <circle cx="322" cy="332" r="8" fill="{AMBER}"/>',
        f'  <circle cx="322" cy="364" r="8" fill="{AMBER}"/>',
        f'  <ellipse cx="322" cy="348" rx="16" ry="26" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="4,2"/>',
        text(350, 344, "1 blurry", size=9.2, weight="700", fill=RED),
        text(350, 356, "merged blip", size=9.2, fill=RED),
        text(232, 396, "Wide horizontal beam = poor bearing resolution", size=9.2, weight="600", fill=MUTED, anchor="middle"),

        # Bottom Right: Long Antenna (Narrow Beam)
        panel(460, 266, 416, 150, "2b. Long Antenna → Narrow Beamwidth (8-39E3, E5)", "Good bearing resolution — separates close buoys"),
        f'  <rect x="492" y="316" width="14" height="72" rx="2" fill="{TEAL}"/>',
        f'  <path d="M 506 352 L 772 328 L 772 344 Z" fill="{TEAL}" fill-opacity="0.22" stroke="{TEAL}" stroke-width="1.4"/>',
        f'  <path d="M 506 352 L 772 360 L 772 376 Z" fill="{TEAL}" fill-opacity="0.22" stroke="{TEAL}" stroke-width="1.4"/>',
        f'  <circle cx="754" cy="336" r="7" fill="{TEAL}"/>',
        f'  <circle cx="754" cy="368" r="7" fill="{TEAL}"/>',
        text(784, 339, "Buoy A", size=9.2, weight="700", fill=TEAL),
        text(784, 371, "Buoy B", size=9.2, weight="700", fill=TEAL),
        text(668, 396, "Longer array → narrower H-beam → sharp bearing (8-39E3, E5)", size=9.2, weight="700", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Marine Slotted Waveguide Array and Horizontal Beamwidth",
        "End-fed slotted waveguide array with squint offset and frequency scan, plus comparison of short versus long radar antennas showing horizontal beamwidth and bearing resolution.",
        "\n".join(parts),
        marker_prefix="e8e39",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
