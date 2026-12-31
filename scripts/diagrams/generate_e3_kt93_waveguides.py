"""Generate SVG diagram for Element 3 Key Topic 93: Waveguides, Slotted Array & Dish Gain."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt93/waveguide-slotted-array-and-gain.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 440
    parts = [
        text(28, 34, "Shipboard Microwave Waveguides & RADAR Antennas", size=17, weight="700"),
        text(28, 54, "E/H fields, probe & J-hook coupling, slotted array, beamwidth vs. gain, and +6 dB dish rule (3-93O1–3-93O6)", size=11.5, fill=MUTED),
        # TL: Rectangular waveguide
        panel(24, 72, 396, 168, "Rectangular Waveguide Coupling (3-93O2, O5, O6)", "E & H fields propagate inside hollow walls"),
        f'  <rect x="66" y="132" width="312" height="62" rx="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        # E-field vertical arrows
        f'  <line x1="158" y1="186" x2="158" y2="140" stroke="{RED}" stroke-width="1.8" marker-end="url(#e3k93-arr-red)"/>',
        f'  <line x1="222" y1="140" x2="222" y2="186" stroke="{RED}" stroke-width="1.8" marker-end="url(#e3k93-arr-red)"/>',
        f'  <line x1="286" y1="186" x2="286" y2="140" stroke="{RED}" stroke-width="1.8" marker-end="url(#e3k93-arr-red)"/>',
        # Thin wire probe left
        f'  <line x1="100" y1="118" x2="100" y2="164" stroke="{TEAL}" stroke-width="2.5"/>',
        text(100, 212, "Thin Wire Probe", size=10, weight="700", fill=TEAL, anchor="middle"),
        # J-hook right
        f'  <path d="M 342 118 L 342 162 Q 342 178 326 178 Q 312 178 312 164" fill="none" stroke="{AMBER}" stroke-width="2.4"/>',
        text(334, 212, "J-Hook (Extract)", size=10, weight="700", fill=AMBER, anchor="middle"),
        text(222, 228, "E-fields (vertical) & H-field loops inside walls", size=10, fill=MUTED, anchor="middle"),

        # TR: Slotted waveguide array
        panel(440, 72, 396, 168, "Slotted Waveguide Array (3-93O4)", "Common shipboard rotating marine RADAR scanner"),
        f'  <rect x="476" y="148" width="324" height="32" rx="4" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2"/>',
    ]
    for i in range(9):
        sx = 496 + i * 33
        tilt = 6 if i % 2 == 0 else -6
        parts.append(f'  <line x1="{sx - tilt}" y1="154" x2="{sx + tilt}" y2="174" stroke="{AMBER}" stroke-width="2.4"/>')
    parts += [
        text(638, 206, "Alternating slanted slots radiate sharp fan beam", size=10.5, weight="600", fill=TEAL, anchor="middle"),
        text(638, 226, "Lightweight, low wind drag, high aperture efficiency", size=10, fill=MUTED, anchor="middle"),

        # BL: Gain vs Beamwidth
        panel(24, 256, 396, 160, "Gain vs. Beamwidth (3-93O3)", "Increasing antenna gain narrows the beamwidth"),
        f'  <ellipse cx="164" cy="350" rx="88" ry="34" fill="{AMBER}" fill-opacity="0.14" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4,3"/>',
        f'  <ellipse cx="218" cy="350" rx="142" ry="12" fill="{ACCENT}" fill-opacity="0.22" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <circle cx="76" cy="350" r="4" fill="{INK}"/>',
        text(146, 312, "Low Gain (Wide)", size=10, weight="600", fill=AMBER, anchor="middle"),
        text(286, 332, "High Gain (Narrow)", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(222, 400, "Gain ↑  →  Beamwidth DECREASES ↓", size=11, weight="700", fill=INK, anchor="middle"),

        # BR: Parabolic dish f -> 2f
        panel(440, 256, 396, 160, "Parabolic Dish Frequency Doubling (3-93O1)", "Gain ∝ f² — doubling frequency multiplies gain by 4×"),
        f'  <path d="M 526 306 Q 486 346 526 386" fill="none" stroke="{ACCENT}" stroke-width="3"/>',
        f'  <line x1="506" y1="346" x2="546" y2="346" stroke="{MUTED}" stroke-width="1.5"/>',
        f'  <circle cx="546" cy="346" r="4" fill="{RED}"/>',
        text(606, 334, "f  →  2f", size=16, weight="700", fill=INK),
        text(606, 356, "4× Power Gain", size=12, weight="700", fill=TEAL),
        text(606, 376, "10 log₁₀(4) = +6 dB", size=12.5, weight="700", fill=ACCENT, mono=True),
        text(638, 400, "Same dish diameter at 2× frequency = +6 dB gain", size=10.5, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Shipboard Microwave Waveguides and RADAR Antennas",
        "2x2 diagram showing rectangular waveguide E-field & probe/J-hook coupling, slotted waveguide array, gain vs beamwidth, and +6 dB frequency doubling rule.",
        "\n".join(parts),
        marker_prefix="e3k93",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
