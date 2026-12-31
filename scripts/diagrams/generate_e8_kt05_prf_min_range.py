"""Generate SVG diagram for Element 8 Key Topic 5: Max Unambiguous PRF and Minimum Range."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt05/max-unambiguous-prf-and-min-range.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 420
    # Curve mapping: range 5..100 NM -> x 76..420, PRF 0..18 kHz -> y 312..140
    def pt(nm: float, khz: float) -> tuple[float, float]:
        x = 76 + (nm / 105.0) * 344
        y = 312 - (khz / 18.0) * 168
        return x, y

    curve_pts = []
    for nm in [5, 7, 10, 15, 20, 30, 40, 50, 60, 75, 90, 100]:
        x, y = pt(nm, 81.0 / nm)
        curve_pts.append(f"{'M' if nm == 5 else 'L'} {x:.1f} {y:.1f}")
    curve_d = " ".join(curve_pts)

    dots = [
        (5, 16.2, "5 NM → 16.2 kHz or less (8-5A1)", 10, -4),
        (10, 8.1, "10 NM → 8.1 kHz or less (8-5A6)", 10, -4),
        (30, 2.7, "30 NM → 2.7 kHz or less (8-5A5)", 8, -14),
        (100, 0.81, "100 NM → 810 Hz or less (8-5A2)", -18, -16),
    ]
    dot_svg = []
    for nm, khz, label, dx, dy in dots:
        x, y = pt(nm, khz)
        anchor = "end" if nm == 100 else "start"
        dot_svg.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4.8" fill="{ACCENT}" stroke="{SURFACE}" stroke-width="1.6"/>')
        dot_svg.append(text(x + dx, y + dy, label, size=9.8, weight="700", fill=INK, anchor=anchor))

    parts = [
        text(28, 34, "Maximum Unambiguous PRF & Minimum Range", size=17, weight="700"),
        text(28, 54, "PRF ≤ 81,000 ÷ NM ceiling and pulse-width close-in blind zone (8-5A1–8-5A6)", size=11.5, fill=MUTED),

        # Left panel: PRF curve
        panel(24, 72, 434, 322, "Max Unambiguous PRF = 81 kHz ÷ NM", "Always choose 'OR LESS' — prevents second-time-around echoes"),
        f'  <line x1="76" y1="312" x2="430" y2="312" stroke="{INK}" stroke-width="1.6"/>',
        f'  <line x1="76" y1="312" x2="76" y2="138" stroke="{INK}" stroke-width="1.6"/>',
        text(253, 338, "Target Range (Nautical Miles)", size=10.5, fill=MUTED, anchor="middle"),
        text(66, 134, "kHz", size=9.5, fill=MUTED, anchor="end"),
        f'  <path d="{curve_d}" fill="none" stroke="{ACCENT}" stroke-width="2.6"/>',
        *dot_svg,
        f'  <rect x="64" y="348" width="354" height="32" rx="6" fill="{AMBER}" fill-opacity="0.11" stroke="{AMBER}" stroke-width="1.2"/>',
        text(241, 368, "PRF ≤ 81,000 ÷ NM  (Always 'OR LESS'!)", size=10.8, weight="700", fill=AMBER, anchor="middle"),

        # Right panel: Minimum range blind zone
        panel(476, 72, 380, 322, "Minimum Range Blind Zone (8-5A3, 8-5A4)", "Receiver is muted while the magnetron is transmitting"),
        # Ship hull
        f'  <path d="M 508 228 L 570 228 L 594 214 L 570 200 L 508 200 Z" fill="{INK}" fill-opacity="0.82"/>',
        text(544, 218, "Ship", size=10.5, weight="700", fill=SURFACE, anchor="middle"),
        # Blind zone
        f'  <path d="M 594 214 L 748 158 A 164 164 0 0 1 748 270 Z" fill="{RED}" fill-opacity="0.15" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5,3"/>',
        text(692, 210, "Blind While TX", size=10.5, weight="700", fill=RED, anchor="middle"),
        text(692, 226, "R_min = 150 m/µs × PW", size=10, fill=INK, anchor="middle", mono=True),
        # Narrow pulse comparison
        f'  <path d="M 594 214 L 648 194 A 58 58 0 0 1 648 234 Z" fill="{TEAL}" fill-opacity="0.30" stroke="{TEAL}" stroke-width="1.6"/>',
        text(666, 294, "Narrow Pulse → Tiny Blind Zone", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        text(666, 312, "Min range is set by Transmitted Pulse Width (8-5A3)", size=9.8, fill=MUTED, anchor="middle"),

        f'  <rect x="498" y="336" width="336" height="44" rx="6" fill="{TEAL}" fill-opacity="0.11" stroke="{TEAL}" stroke-width="1.4"/>',
        text(666, 355, "Short-Range RADAR (8-5A4)", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        text(666, 371, "Narrow Pulses at a Fast Rate (High PRF)", size=10.5, fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Maximum Unambiguous PRF and Minimum Range",
        "Inverse curve of maximum unambiguous PRF = 81 kHz / NM with 5, 10, 30, and 100 NM points, paired with pulse-width minimum range blind-zone geometry.",
        "\n".join(parts),
        marker_prefix="e8k05",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
