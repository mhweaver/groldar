"""Generate SVG diagram for Element 8 Key Topic 38: Miscellaneous Display & Processing."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt38/heading-flash-nyquist-and-rc-integrator.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 420
    cw, ch = 272, 152
    xs = [24, 314, 604]
    ys = [72, 240]

    parts = [
        text(28, 34, "Display & Signal Processing Essentials (KT 38)", size=17, weight="700"),
        text(28, 54, "Heading flash, bearing resolution, DSP weak-target gain, Nyquist >2× sampling, RC integrator & Doppler discriminator (8-38D1–D6)", size=10.1, fill=MUTED),

        # Card 1: Heading Flash (8-38D1)
        panel(xs[0], ys[0], cw, ch, "1. Heading Flash (8-38D1)", "Dead-ahead bow reference line"),
        f'  <circle cx="{xs[0] + 74}" cy="{ys[0] + 98}" r="42" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        f'  <line x1="{xs[0] + 74}" y1="{ys[0] + 98}" x2="{xs[0] + 74}" y2="{ys[0] + 56}" stroke="{AMBER}" stroke-width="3"/>',
        f'  <circle cx="{xs[0] + 74}" cy="{ys[0] + 98}" r="3" fill="{ACCENT}"/>',
        text(xs[0] + 130, ys[0] + 88, "Informs operator", size=9.8, weight="700", fill=INK),
        text(xs[0] + 130, ys[0] + 103, "of dead-ahead", size=9.8, weight="700", fill=AMBER),
        text(xs[0] + 130, ys[0] + 118, "vessel position", size=9.2, fill=MUTED),

        # Card 2: Bearing Resolution (8-38D4)
        panel(xs[1], ys[0], cw, ch, "2. Bearing Resolution (8-38D4)", "Two adjacent targets, same range"),
        f'  <path d="M {xs[1] + 28} {ys[0] + 118} A 64 64 0 0 1 {xs[1] + 118} {ys[0] + 70}" fill="none" stroke="{GRID}" stroke-width="1.5" stroke-dasharray="4,3"/>',
        f'  <circle cx="{xs[1] + 52}" cy="{ys[0] + 84}" r="6" fill="{TEAL}"/>',
        f'  <circle cx="{xs[1] + 88}" cy="{ys[0] + 72}" r="6" fill="{TEAL}"/>',
        text(xs[1] + 132, ys[0] + 86, "Distinguishes", size=9.8, weight="700", fill=INK),
        text(xs[1] + 132, ys[0] + 101, "2 adjacent targets", size=9.5, weight="700", fill=TEAL),
        text(xs[1] + 132, ys[0] + 116, "of equal distance", size=9.2, fill=MUTED),

        # Card 3: Digital RADAR Processing (8-38D2)
        panel(xs[2], ys[0], cw, ch, "3. Digital Processing (8-38D2)", "DSP boosts faint target echoes"),
        # Noise -> DSP -> clean spike
        f'  <polyline points="{xs[2]+20},{ys[0]+110} {xs[2]+30},{ys[0]+102} {xs[2]+40},{ys[0]+114} {xs[2]+50},{ys[0]+98} {xs[2]+60},{ys[0]+112} {xs[2]+70},{ys[0]+88} {xs[2]+80},{ys[0]+112} {xs[2]+90},{ys[0]+104}" fill="none" stroke="{MUTED}" stroke-width="1.5"/>',
        f'  <line x1="{xs[2]+98}" y1="{ys[0]+100}" x2="{xs[2]+124}" y2="{ys[0]+100}" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8d38-arr-accent)"/>',
        f'  <polyline points="{xs[2]+130},{ys[0]+116} {xs[2]+152},{ys[0]+116} {xs[2]+158},{ys[0]+72} {xs[2]+164},{ys[0]+116} {xs[2]+190},{ys[0]+116}" fill="none" stroke="{TEAL}" stroke-width="2.4"/>',
        text(xs[2] + 136, ys[0] + 136, "Enhancement of weak target returns", size=9.2, weight="700", fill=TEAL, anchor="middle"),

        # Card 4: Nyquist Sampling (8-38D3)
        panel(xs[0], ys[1], cw, ch, "4. Nyquist Sampling (8-38D3)", "Practical digital anti-aliasing"),
        f'  <rect x="{xs[0] + 24}" y="{ys[1] + 62}" width="224" height="50" rx="6" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(xs[0] + 136, ys[1] + 92, "f_s > 2 × f_max", size=15.0, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(xs[0] + 136, ys[1] + 132, "Greater than 2× highest sampled freq", size=9.2, fill=INK, anchor="middle"),

        # Card 5: RC Integrator (8-38D5)
        panel(xs[1], ys[1], cw, ch, "5. RC Integrator (8-38D5)", "Square wave (T ≪ RC) → triangle"),
        # Square wave in
        f'  <polyline points="{xs[1]+20},{ys[1]+104} {xs[1]+28},{ys[1]+104} {xs[1]+28},{ys[1]+72} {xs[1]+46},{ys[1]+72} {xs[1]+46},{ys[1]+104} {xs[1]+64},{ys[1]+104} {xs[1]+64},{ys[1]+72} {xs[1]+82},{ys[1]+72} {xs[1]+82},{ys[1]+104}" fill="none" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <line x1="{xs[1]+90}" y1="{ys[1]+88}" x2="{xs[1]+116}" y2="{ys[1]+88}" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e8d38-arr-amber)"/>',
        # RC pill
        f'  <rect x="{xs[1]+118}" y="{ys[1]+74}" width="38" height="28" rx="4" fill="{AMBER}" fill-opacity="0.14" stroke="{AMBER}" stroke-width="1.3"/>',
        text(xs[1] + 137, ys[1] + 92, "RC", size=9.8, weight="700", fill=AMBER, anchor="middle", mono=True),
        f'  <line x1="{xs[1]+156}" y1="{ys[1]+88}" x2="{xs[1]+176}" y2="{ys[1]+88}" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8d38-arr-teal)"/>',
        # Triangle wave out
        f'  <polyline points="{xs[1]+180},{ys[1]+104} {xs[1]+198},{ys[1]+72} {xs[1]+216},{ys[1]+104} {xs[1]+234},{ys[1]+72} {xs[1]+252},{ys[1]+104}" fill="none" stroke="{TEAL}" stroke-width="2.2"/>',
        text(xs[1] + 136, ys[1] + 132, "Output: Triangle Wave", size=9.5, weight="700", fill=TEAL, anchor="middle"),

        # Card 6: Discriminator / Stationary Objects (8-38D6)
        panel(xs[2], ys[1], cw, ch, "6. Remove Stationary (8-38D6)", "Doppler discriminator as 2nd detector"),
        f'  <rect x="{xs[2]+24}" y="{ys[1]+66}" width="102" height="36" rx="5" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.3"/>',
        text(xs[2] + 75, ys[1] + 82, "✗ Fixed Bridge", size=9.0, weight="700", fill=RED, anchor="middle"),
        text(xs[2] + 75, ys[1] + 95, "0 Hz Doppler", size=8.0, fill=MUTED, anchor="middle", mono=True),
        f'  <rect x="{xs[2]+146}" y="{ys[1]+66}" width="102" height="36" rx="5" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.3"/>',
        text(xs[2] + 197, ys[1] + 82, "✓ Moving Ship", size=9.0, weight="700", fill=TEAL, anchor="middle"),
        text(xs[2] + 197, ys[1] + 95, "±Δf Passed!", size=8.0, fill=TEAL, anchor="middle", mono=True),
        text(xs[2] + 136, ys[1] + 124, "Discriminator as 2nd detector", size=9.4, weight="700", fill=INK, anchor="middle"),
        text(xs[2] + 136, ys[1] + 138, "eliminates stationary objects", size=8.8, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Display & Signal Processing Essentials (Key Topic 38)",
        "3x2 summary grid covering heading flash, bearing resolution, digital radar weak-target enhancement, Nyquist >2x sampling, RC integrator triangle wave output, and Doppler discriminator removing stationary objects.",
        "\n".join(parts),
        marker_prefix="e8d38",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
