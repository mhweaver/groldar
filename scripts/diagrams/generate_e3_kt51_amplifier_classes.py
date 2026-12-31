"""Generate SVG diagram for Element 3 Key Topic 51: Amplifier Classes A, AB, B, and C."""

import math
from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt51" / "amplifier-classes-bias-angles.svg"


def _sine_card(x: float, y: float, w: float, h: float, title: str, angle: str, bias_offset: float, color: str, badges: list[str]) -> str:
    # bias_offset: normalized sine center relative to cutoff (0 = cutoff at center, +1.05 = all above cutoff)
    parts = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{SURFACE}" stroke="{color}" stroke-width="1.6"/>',
        text(x + w / 2, y + 24, title, size=14, weight="700", fill=color, anchor="middle"),
        text(x + w / 2, y + 42, angle, size=11.5, weight="600", fill=INK, anchor="middle", mono=True),
    ]
    gx = x + 16
    gw = w - 32
    cutoff_y = y + 148
    amp = 42
    center_y = cutoff_y - bias_offset * amp

    # Graph background
    parts.append(f'  <rect x="{gx}" y="{y + 58}" width="{gw}" height="146" rx="5" fill="{BG}" stroke="{GRID}" stroke-width="1"/>')
    # Cutoff threshold line
    parts.append(f'  <line x1="{gx + 4}" y1="{cutoff_y}" x2="{gx + gw - 4}" y2="{cutoff_y}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5,3"/>')
    parts.append(text(gx + gw - 6, cutoff_y + 13, "Cutoff", size=9.5, fill=RED, anchor="end"))

    # Full input sine wave (muted dashed)
    n = 90
    full_pts = []
    active_pts = []
    for i in range(n + 1):
        theta = 2 * math.pi * i / n
        px = gx + 8 + (gw - 16) * (i / n)
        py = center_y - amp * math.sin(theta)
        full_pts.append(f"{px:.1f},{py:.1f}")
        cy = min(py, cutoff_y)
        active_pts.append((px, cy))

    parts.append(f'  <polyline points="{" ".join(full_pts)}" fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="3,2"/>')

    # Shaded conduction region above cutoff
    poly_pts = [f"{gx + 8:.1f},{cutoff_y:.1f}"] + [f"{px:.1f},{cy:.1f}" for px, cy in active_pts] + [f"{gx + gw - 8:.1f},{cutoff_y:.1f}"]
    parts.append(f'  <polygon points="{" ".join(poly_pts)}" fill="{color}" fill-opacity="0.18"/>')

    # Active conduction line
    act_line = " ".join(f"{px:.1f},{cy:.1f}" for px, cy in active_pts)
    parts.append(f'  <polyline points="{act_line}" fill="none" stroke="{color}" stroke-width="2.4"/>')

    # Axis ticks
    parts.append(text(gx + 8, y + 198, "0°", size=9.5, fill=MUTED, mono=True))
    parts.append(text(gx + gw / 2, y + 198, "180°", size=9.5, fill=MUTED, anchor="middle", mono=True))
    parts.append(text(gx + gw - 8, y + 198, "360°", size=9.5, fill=MUTED, anchor="end", mono=True))

    # Badges
    by = y + 220
    for b in badges:
        parts.append(f'  <rect x="{x + 12}" y="{by}" width="{w - 24}" height="24" rx="4" fill="{BG}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(text(x + w / 2, by + 16, b, size=10.5, weight="600", fill=INK, anchor="middle"))
        by += 30

    return "\n".join(parts)


def build() -> str:
    w, h = 920, 430
    parts = [
        text(24, 34, "Amplifier Classes A, AB, B, and C: Bias Points & Conduction Angles", size=17, weight="700"),
        text(24, 54, "Moving the bias point further toward (or beyond) cutoff trades linearity for higher DC-to-RF efficiency (3-51G1–3-51G6).", size=12, fill=MUTED),
    ]

    cw = 208
    gap = 13
    start_x = 24
    y = 74
    ch = 290

    parts.append(_sine_card(
        start_x + 0 * (cw + gap), y, cw, ch,
        "Class A", "360° Conduction", 1.15, TEAL,
        ["Never Enters Cutoff", "Highest Linearity / Least Dist."],
    ))
    parts.append(_sine_card(
        start_x + 1 * (cw + gap), y, cw, ch,
        "Class AB", "180° < θ < 360°", 0.45, ACCENT,
        ["Linear Push-Pull / SSB", "Good Balance: Lin. & Eff."],
    ))
    parts.append(_sine_card(
        start_x + 2 * (cw + gap), y, cw, ch,
        "Class B", "180° Conduction", 0.0, AMBER,
        ["Biased at Cutoff", "Half-Wave Conduction"],
    ))
    parts.append(_sine_card(
        start_x + 3 * (cw + gap), y, cw, ch,
        "Class C", "<180° Conduction", -0.58, RED,
        ["Biased Beyond Cutoff", "Highest Efficiency (FM/CW)"],
    ))

    # Bottom gradient trade-off bar
    by = 380
    parts.extend([
        f'  <rect x="24" y="{by}" width="872" height="34" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        f'  <line x1="60" y1="{by + 17}" x2="860" y2="{by + 17}" stroke="{ACCENT}" stroke-width="2" marker-start="url(#e3k51-arr-teal)" marker-end="url(#e3k51-arr-red)"/>',
        f'  <rect x="235" y="{by + 6}" width="450" height="22" rx="4" fill="{SURFACE}"/>',
        text(460, by + 21, "← Higher Linearity (Class A)   |   Higher Efficiency (Class C) →", size=12, weight="700", fill=INK, anchor="middle"),
    ])

    return svg_doc(
        w, h,
        "Amplifier Classes A, AB, B, and C",
        "Comparison of amplifier classes A, AB, B, and C showing bias points relative to cutoff, conduction angles, linearity, and efficiency.",
        "\n".join(parts),
        marker_prefix="e3k51",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
