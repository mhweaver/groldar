#!/usr/bin/env python3
"""Generate original technical SVG diagrams for Element 3, Key Topic 1: Electrical Elements.

Outputs:
  - assets/diagrams/e3-kt01/electrostatic-capacitor.svg
  - assets/diagrams/e3-kt01/power-triangle.svg
"""

from __future__ import annotations

import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import style as s  # noqa: E402


def build_electrostatic_capacitor_svg() -> str:
    w, h = 760, 350
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "Electrostatic Energy Storage Inside a Parallel-Plate Capacitor",
            size=15,
            weight="700",
            fill=s.INK,
            anchor="middle",
        )
    )
    parts.append(
        s.text(
            w / 2,
            46,
            "Energy stored in the electrostatic field between plates · Units: Joules (3-1A3, 3-1A4)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Left panel (~60% width): Parallel-plate capacitor cross-section
    parts.append(
        s.panel(20, 62, 434, 268, "Parallel-Plate Capacitor (Charged)", "DC voltage separates charge across the dielectric")
    )

    # DC voltage source on the left
    bx, by = 78, 212
    parts.append(f'  <circle cx="{bx}" cy="{by}" r="24" fill="{s.BG}" stroke="{s.INK}" stroke-width="1.8"/>')
    parts.append(s.text(bx, by - 5, "+", size=15, weight="800", fill=s.RED, anchor="middle", mono=True))
    parts.append(s.text(bx, by + 16, "−", size=16, weight="800", fill=s.ACCENT, anchor="middle", mono=True))
    parts.append(s.text(bx, by + 40, "DC Source", size=11, weight="600", fill=s.MUTED, anchor="middle"))
    parts.append(s.text(bx, by + 54, "(+V / −V)", size=10.5, fill=s.MUTED, anchor="middle", mono=True))

    # Top and bottom wires from DC source to capacitor plates
    parts.append(f'  <polyline points="{bx},{by - 24} {bx},134 218,134" fill="none" stroke="{s.INK}" stroke-width="2"/>')
    parts.append(f'  <polyline points="{bx},{by + 24} {bx},290 218,290" fill="none" stroke="{s.INK}" stroke-width="2"/>')

    # Top conductive plate (+)
    px, pw = 160, 200
    parts.append(f'  <rect x="{px}" y="138" width="{pw}" height="20" rx="3" fill="{s.CORE}" stroke="{s.CORE_STROKE}" stroke-width="1.8"/>')
    parts.append(s.text(px + pw / 2, 126, "Conductive Plate (+)", size=11.5, weight="700", fill=s.RED, anchor="middle"))

    # Bottom conductive plate (−)
    parts.append(f'  <rect x="{px}" y="266" width="{pw}" height="20" rx="3" fill="{s.CORE}" stroke="{s.CORE_STROKE}" stroke-width="1.8"/>')
    parts.append(s.text(px + pw / 2, 304, "Conductive Plate (−)", size=11.5, weight="700", fill=s.ACCENT, anchor="middle"))

    # Dielectric insulator block between plates
    parts.append(f'  <rect x="{px + 2}" y="160" width="{pw - 4}" height="104" rx="2" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2" stroke-dasharray="5 3"/>')

    # Charges & vertical electrostatic field arrows (from + to −)
    for i in range(6):
        cx = px + 20 + i * 32
        parts.append(s.text(cx, 153, "+", size=13, weight="800", fill=s.RED, anchor="middle", mono=True))
        parts.append(s.text(cx, 281, "−", size=14, weight="800", fill=s.ACCENT, anchor="middle", mono=True))
        parts.append(
            f'  <line x1="{cx}" y1="166" x2="{cx}" y2="254" stroke="{s.TEAL}" stroke-width="1.8" marker-end="url(#ec-arr-teal)"/>'
        )

    # Labels on the right of the capacitor plates
    parts.append(s.text(370, 198, "Dielectric", size=11.5, weight="700", fill=s.INK))
    parts.append(s.text(370, 213, "Insulator", size=11, fill=s.MUTED))
    parts.append(s.text(370, 233, "Electrostatic", size=11.5, weight="700", fill=s.TEAL))
    parts.append(s.text(370, 248, "Field Lines", size=11, fill=s.TEAL))

    # Right panel (~40% width): Formula & contrast box
    parts.append(s.panel(470, 62, 270, 268, "Energy Formula & Units", "Comparing passive reactive storage"))

    # Formula card
    parts.append(f'  <rect x="488" y="118" width="234" height="62" rx="7" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.6"/>')
    parts.append(s.text(605, 146, "E = ½ · C · V²", size=19, weight="800", fill=s.INK, anchor="middle", mono=True))
    parts.append(s.text(605, 168, "Stored energy in Joules (J)", size=11, weight="600", fill=s.TEAL, anchor="middle"))

    # Unit legend
    parts.append(s.text(494, 202, "E = energy stored  [Joules, J]", size=11.5, fill=s.INK, mono=True))
    parts.append(s.text(494, 220, "C = capacitance    [Farads, F]", size=11.5, fill=s.INK, mono=True))
    parts.append(s.text(494, 238, "V = plate voltage  [Volts, V]", size=11.5, fill=s.INK, mono=True))

    # Contrast badges
    parts.append(f'  <rect x="488" y="254" width="234" height="28" rx="5" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="1.2"/>')
    parts.append(s.text(605, 272, "Capacitor → Electrostatic Field (J)", size=11, weight="700", fill=s.TEAL, anchor="middle"))
    parts.append(f'  <rect x="488" y="289" width="234" height="28" rx="5" fill="{s.BG}" stroke="{s.AMBER}" stroke-width="1.2"/>')
    parts.append(s.text(605, 307, "Inductor → Magnetic Field (J)", size=11, weight="700", fill=s.AMBER, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Electrostatic energy storage inside a parallel-plate capacitor",
        "Left panel shows a DC voltage source charging two conductive plates separated by a dielectric insulator with vertical electrostatic field lines from positive to negative. Right panel lists E equals one-half C V squared in Joules and contrasts capacitor electrostatic storage with inductor magnetic storage.",
        "\n".join(parts),
        marker_prefix="ec",
    )


def build_power_triangle_svg() -> str:
    w, h = 760, 360
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "AC Power Triangle: True, Reactive, and Apparent Power",
            size=15,
            weight="700",
            fill=s.INK,
            anchor="middle",
        )
    )
    parts.append(
        s.text(
            w / 2,
            46,
            "Geometric relationship between Watts (P), VAR (Q), and Volt-Amperes (S) (3-1A1, 3-1A2, 3-1A6)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    parts.append(s.panel(20, 62, 720, 278, "Right-Triangle Relationship in AC Circuits", "Phase angle θ separates in-phase true power from out-of-phase reactive power"))

    # Upper-left legend box
    parts.append(f'  <rect x="42" y="114" width="212" height="106" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    parts.append(s.text(56, 134, "Key Power Equations", size=11.5, weight="700", fill=s.INK))
    parts.append(s.text(56, 155, "S = V_RMS × I_RMS   (VA)", size=11.2, fill=s.ACCENT, weight="600", mono=True))
    parts.append(s.text(56, 173, "P = S × cos(θ)      (W)", size=11.2, fill=s.TEAL, weight="600", mono=True))
    parts.append(s.text(56, 191, "Q = S × sin(θ)      (VAR)", size=11.2, fill=s.AMBER, weight="600", mono=True))
    parts.append(s.text(56, 209, "S² = P² + Q²", size=11.2, fill=s.INK, weight="700", mono=True))

    # Triangle vertices
    ax, ay = 190, 286  # bottom-left (origin)
    bx, by = 526, 286  # bottom-right (right angle)
    cx, cy = 526, 132  # top-right

    # Subtle shaded triangle fill
    parts.append(
        f'  <polygon points="{ax},{ay} {bx},{by} {cx},{cy}" fill="{s.BG}" stroke="none"/>'
    )

    # Right angle square marker at (bx, by)
    parts.append(
        f'  <polyline points="{bx - 16},{by} {bx - 16},{by - 16} {bx},{by - 16}" fill="none" stroke="{s.MUTED}" stroke-width="1.4"/>'
    )

    # Phase angle arc θ at (ax, ay)
    theta = math.atan2(ay - cy, bx - ax)
    r_arc = 58
    arc_x = ax + r_arc * math.cos(theta)
    arc_y = ay - r_arc * math.sin(theta)
    parts.append(
        f'  <path d="M {ax + r_arc},{ay} A {r_arc} {r_arc} 0 0 0 {arc_x:.1f} {arc_y:.1f}" fill="none" stroke="{s.ACCENT}" stroke-width="1.8"/>'
    )
    parts.append(s.text(ax + 70, ay - 12, "Phase Angle θ", size=11.5, weight="700", fill=s.ACCENT))

    # Horizontal base: True Power P
    parts.append(
        f'  <line x1="{ax}" y1="{ay}" x2="{bx - 4}" y2="{by}" stroke="{s.TEAL}" stroke-width="3.2" marker-end="url(#pt-arr-teal)"/>'
    )
    parts.append(s.text((ax + bx) / 2, ay + 22, "True Power (P) — Watts (W)", size=12.5, weight="700", fill=s.TEAL, anchor="middle"))
    parts.append(s.text((ax + bx) / 2, ay + 38, "In-phase · Dissipated as heat / real work", size=11, fill=s.MUTED, anchor="middle"))

    # Vertical side: Reactive Power Q
    parts.append(
        f'  <line x1="{bx}" y1="{by}" x2="{cx}" y2="{cy + 4}" stroke="{s.AMBER}" stroke-width="3.2" marker-end="url(#pt-arr-amber)"/>'
    )
    parts.append(s.text(bx + 16, (by + cy) / 2 - 14, "Reactive Power (Q)", size=12.5, weight="700", fill=s.AMBER))
    parts.append(s.text(bx + 16, (by + cy) / 2 + 4, "VAR (volt-amps reactive)", size=11, fill=s.MUTED))
    parts.append(s.text(bx + 16, (by + cy) / 2 + 20, "Out-of-phase (L & C)", size=11, weight="600", fill=s.INK))
    parts.append(s.text(bx + 16, (by + cy) / 2 + 36, "Stored & returned, not dissipated", size=10.5, fill=s.MUTED))

    # Hypotenuse: Apparent Power S
    parts.append(
        f'  <line x1="{ax}" y1="{ay}" x2="{cx - 4}" y2="{cy + 2}" stroke="{s.ACCENT}" stroke-width="3.6" marker-end="url(#pt-arr-accent)"/>'
    )
    # Hypotenuse label rotated cleanly along slope
    angle_deg = -math.degrees(theta)
    mx = (ax + cx) / 2 - 14
    my = (ay + cy) / 2 - 16
    parts.append(
        f'  <g transform="translate({mx:.1f},{my:.1f}) rotate({angle_deg:.2f})">'
        f'<text x="0" y="0" font-size="12.5" font-weight="700" fill="{s.ACCENT}" text-anchor="middle">Apparent Power (S) — VA</text>'
        f'<text x="0" y="15" font-size="11" font-weight="600" fill="{s.MUTED}" text-anchor="middle" font-family="{s.FONT_MONO}">V_ac × I_ac (meter product)</text>'
        f"</g>"
    )

    # Origin dot
    parts.append(f'  <circle cx="{ax}" cy="{ay}" r="4.5" fill="{s.INK}"/>')

    return s.svg_doc(
        w,
        h,
        "AC power triangle connecting true, reactive, and apparent power",
        "Right triangle with horizontal True Power P in Watts, vertical Reactive Power Q in VAR, hypotenuse Apparent Power S in VA equal to V_ac times I_ac, phase angle theta at the origin, and key power triangle equations.",
        "\n".join(parts),
        marker_prefix="pt",
    )


def main() -> int:
    out_dir = ROOT / "assets" / "diagrams" / "e3-kt01"
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        out_dir / "electrostatic-capacitor.svg": build_electrostatic_capacitor_svg(),
        out_dir / "power-triangle.svg": build_power_triangle_svg(),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"[OK] Wrote {path.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
