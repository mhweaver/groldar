"""Generate SVG diagram for Element 8 Key Topic 12: Cavity Magnetron Cutaway & Pulse Rise Time."""

import math
from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt12/magnetron-cutaway-and-risetime.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 440
    cx, cy = 228, 252
    parts = [
        text(28, 34, "Cavity Magnetron Cutaway & Pulse Rise Time", size=17, weight="700"),
        text(28, 54, "Diode with external magnetic field, grounded anode safety, negative HV cathode, and leading-edge ranging (8-12B1–8-12B6)", size=11.1, fill=MUTED),

        # Left Panel: Cutaway
        panel(24, 72, 412, 344, "Cavity Magnetron Cross-Section", "8-12B1, 8-12B3–8-12B6 • Diode + External Magnetic Field"),

        # External permanent magnet produces axial B-field perpendicular to page (into page, matching clockwise electron drift)
        f'  <rect x="{cx - 142}" y="{cy - 118}" width="284" height="24" rx="5" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(cx, cy - 102, "External Magnet (8-12B4): Axial B-Field ⊗ Into Page", size=9.6, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="{cx - 142}" y="{cy + 94}" width="284" height="24" rx="5" fill="{ACCENT}" fill-opacity="0.08" stroke="{ACCENT}" stroke-width="1.2" stroke-dasharray="4,3"/>',
        text(cx, cy + 110, "Poles sit in front of & behind plane (B ⊥ radial E)", size=9.2, weight="600", fill=INK, anchor="middle"),

        # Solid copper anode block
        f'  <circle cx="{cx}" cy="{cy}" r="82" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="2.2"/>',
        f'  <circle cx="{cx}" cy="{cy}" r="42" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
    ]

    # 8 keyhole resonant cavities around the anode
    for i in range(8):
        ang = math.radians(i * 45)
        hx = cx + 60 * math.cos(ang)
        hy = cy + 60 * math.sin(ang)
        sx = cx + 48 * math.cos(ang)
        sy = cy + 48 * math.sin(ang)
        parts.append(f'  <line x1="{sx:.1f}" y1="{sy:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{CORE_STROKE}" stroke-width="6"/>')
        parts.append(f'  <circle cx="{hx:.1f}" cy="{hy:.1f}" r="11" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.4"/>')
        parts.append(f'  <line x1="{sx:.1f}" y1="{sy:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{SURFACE}" stroke-width="3.6"/>')

    # Spiraling electron spoke arcs
    for i in range(4):
        a0 = math.radians(i * 90 + 15)
        x1 = cx + 19 * math.cos(a0)
        y1 = cy + 19 * math.sin(a0)
        xm = cx + 31 * math.cos(a0 + 0.45)
        ym = cy + 31 * math.sin(a0 + 0.45)
        x2 = cx + 40 * math.cos(a0 + 0.9)
        y2 = cy + 40 * math.sin(a0 + 0.9)
        parts.append(f'  <path d="M {x1:.1f} {y1:.1f} Q {xm:.1f} {ym:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{AMBER}" stroke-width="1.7" stroke-dasharray="3,2" marker-end="url(#e8k12-arr-amber)"/>')

    # Central cathode
    parts.extend([
        f'  <circle cx="{cx}" cy="{cy}" r="15" fill="{RED}" fill-opacity="0.18" stroke="{RED}" stroke-width="2"/>',
        text(cx, cy + 4, "K", size=12, weight="700", fill=RED, anchor="middle"),

        # Ground symbol on right of anode
        f'  <line x1="{cx + 82}" y1="{cy}" x2="{cx + 112}" y2="{cy}" stroke="{TEAL}" stroke-width="2"/>',
        f'  <line x1="{cx + 112}" y1="{cy}" x2="{cx + 112}" y2="{cy + 20}" stroke="{TEAL}" stroke-width="2"/>',
        f'  <line x1="{cx + 100}" y1="{cy + 20}" x2="{cx + 124}" y2="{cy + 20}" stroke="{TEAL}" stroke-width="2"/>',
        f'  <line x1="{cx + 104}" y1="{cy + 25}" x2="{cx + 120}" y2="{cy + 25}" stroke="{TEAL}" stroke-width="1.8"/>',
        f'  <line x1="{cx + 108}" y1="{cy + 30}" x2="{cx + 116}" y2="{cy + 30}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(cx + 118, cy - 6, "0 V GND", size=9.2, weight="700", fill=TEAL, anchor="start"),
        text(cx + 118, cy + 6, "Safety", size=8.8, fill=MUTED, anchor="start"),

        # Negative HV callout to cathode on bottom-left
        f'  <line x1="60" y1="{cy}" x2="{cx - 16}" y2="{cy}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#e8k12-arr-red)"/>',
        text(58, cy - 8, "−10 kV HV", size=9.5, weight="700", fill=RED, anchor="start"),
        text(58, cy + 14, "to Cathode", size=8.8, fill=INK, anchor="start"),

        # Summary pills inside left panel
        text(cx, 392, "Anode = 0 V Ground (Safety: 8-12B5, B6)  •  HV on Cathode (8-12B1)", size=9.5, weight="600", fill=INK, anchor="middle"),
        text(cx, 406, "No Grids (Diode)  •  Transmitter Tube in Marine RADAR (8-12B3)", size=9.3, fill=MUTED, anchor="middle"),

        # Right Panel: Rise Time & Range Accuracy
        panel(452, 72, 404, 344, "Pulse Rise Time & Range Accuracy (8-12B2)", "Leading-edge sharpness sets distance measurement accuracy"),

        # Axes
        f'  <line x1="488" y1="286" x2="830" y2="286" stroke="{INK}" stroke-width="1.5" marker-end="url(#e8k12-arr-accent)"/>',
        f'  <line x1="488" y1="286" x2="488" y2="140" stroke="{INK}" stroke-width="1.5"/>',
        text(480, 152, "Power", size=9.5, fill=MUTED, anchor="end"),
        text(828, 304, "Time (t)", size=9.5, fill=MUTED, anchor="end"),

        # Fast rise time pulse (teal)
        f'  <path d="M 488 286 L 538 286 L 544 166 L 680 166 L 686 286 L 810 286" fill="none" stroke="{TEAL}" stroke-width="2.6"/>',
        text(548, 156, "Fast Rise Time (Sharp Edge)", size=10, weight="700", fill=TEAL),

        # Slow rise time pulse (red dashed)
        f'  <path d="M 538 286 C 562 286 588 210 618 166 L 680 166 L 700 286" fill="none" stroke="{RED}" stroke-width="2.2" stroke-dasharray="6,3"/>',
        text(606, 206, "Slow Rise Time", size=9.8, weight="700", fill=RED),
        text(606, 220, "(Sluggish Edge)", size=9, fill=RED),

        # Uncertainty band
        f'  <rect x="542" y="230" width="60" height="56" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1" stroke-dasharray="3,2"/>',
        f'  <line x1="542" y1="308" x2="602" y2="308" stroke="{RED}" stroke-width="1.4" marker-start="url(#e8k12-arr-red)" marker-end="url(#e8k12-arr-red)"/>',
        text(572, 323, "Range Error", size=9.2, weight="700", fill=RED, anchor="middle"),

        # Contrast box
        f'  <rect x="476" y="340" width="356" height="58" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(654, 361, "Fast Rise Time  →  Accurate Range Measurement (8-12B2)", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        text(654, 381, "Contrast: Pulse Width sets Min Range & Resolution (not accuracy)", size=9.6, fill=MUTED, anchor="middle"),
    ])

    return svg_doc(
        w, h,
        "Cavity Magnetron Cutaway and Pulse Rise Time",
        "Cross-section of a cavity magnetron showing grounded copper anode block with eight cavities, central cathode fed with negative high voltage, axial external magnetic field into the page, and comparison of fast versus slow pulse rise time.",
        "\n".join(parts),
        marker_prefix="e8k12",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
