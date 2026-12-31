#!/usr/bin/env python3
"""Generate original technical SVG diagrams for Element 3, Key Topic 2: Magnetism.

Outputs:
  - assets/diagrams/e3-kt02/conductor-field.svg
  - assets/diagrams/e3-kt02/magnetic-circuits-lenz.svg
"""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import style as s  # noqa: E402


def build_conductor_field_svg() -> str:
    w, h = 760, 290
    parts: list[str] = []

    # Header band
    parts.append(
        s.text(
            w / 2,
            28,
            "Current Flow and Magnetic Field Strength Around a Straight Conductor",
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
            "No current = no magnetic field · Higher current = denser concentric flux lines (3-2A1, 3-2A2)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Panel 1: Zero current
    parts.append(s.panel(20, 62, 224, 206, "1. Zero Current (I = 0)", "Open switch or resting voltage"))
    cx1, cy1 = 132, 168
    parts.append(f'  <circle cx="{cx1}" cy="{cy1}" r="18" fill="{s.CORE}" stroke="{s.CORE_STROKE}" stroke-width="2"/>')
    parts.append(s.text(cx1, cy1 + 4, "Cu", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
    parts.append(s.text(cx1, 218, "No concentric flux lines", size=11.5, fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx1, 236, "Stationary charge alone", size=11, fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx1, 250, "produces no B-field", size=11, fill=s.MUTED, anchor="middle"))

    # Panel 2: Moderate current (I)
    parts.append(s.panel(268, 62, 224, 206, "2. Low Current (I)", "Moderate magnetic field"))
    cx2, cy2 = 380, 168
    for r in (36, 56):
        parts.append(
            f'  <circle cx="{cx2}" cy="{cy2}" r="{r}" fill="none" stroke="{s.TEAL}" stroke-width="2" stroke-dasharray="6 4"/>'
        )
    # Direction ticks (counter-clockwise for current out of page)
    parts.append(f'  <path d="M {cx2 - 36} {cy2 + 2} L {cx2 - 36} {cy2 - 4}" stroke="{s.TEAL}" stroke-width="2" marker-end="url(#cf-arr-teal)"/>')
    parts.append(f'  <path d="M {cx2 + 56} {cy2 - 2} L {cx2 + 56} {cy2 + 4}" stroke="{s.TEAL}" stroke-width="2" marker-end="url(#cf-arr-teal)"/>')
    parts.append(f'  <circle cx="{cx2}" cy="{cy2}" r="18" fill="{s.ACCENT}" stroke="{s.INK}" stroke-width="1.5"/>')
    parts.append(f'  <circle cx="{cx2}" cy="{cy2}" r="4.5" fill="{s.SURFACE}"/>')
    parts.append(s.text(cx2, 250, "Current out of page (dot)", size=11, fill=s.MUTED, anchor="middle"))

    # Panel 3: Higher current (2I) + nearby compass deflection
    parts.append(s.panel(516, 62, 224, 206, "3. High Current (2I)", "Stronger, denser flux field"))
    cx3, cy3 = 612, 168
    for r, sw in ((30, 2.4), (44, 2.2), (58, 1.9), (72, 1.6)):
        parts.append(
            f'  <circle cx="{cx3}" cy="{cy3}" r="{r}" fill="none" stroke="{s.ACCENT}" stroke-width="{sw}"/>'
        )
    parts.append(f'  <path d="M {cx3 - 44} {cy3 + 2} L {cx3 - 44} {cy3 - 4}" stroke="{s.ACCENT}" stroke-width="2" marker-end="url(#cf-arr-accent)"/>')
    parts.append(f'  <path d="M {cx3 + 58} {cy3 - 2} L {cx3 + 58} {cy3 + 4}" stroke="{s.ACCENT}" stroke-width="2" marker-end="url(#cf-arr-accent)"/>')
    parts.append(f'  <circle cx="{cx3}" cy="{cy3}" r="18" fill="{s.ACCENT}" stroke="{s.INK}" stroke-width="1.5"/>')
    parts.append(f'  <circle cx="{cx3}" cy="{cy3}" r="4.5" fill="{s.SURFACE}"/>')

    # Small deflected compass next to high-current conductor
    comp_x, comp_y = 706, 168
    parts.append(f'  <circle cx="{comp_x}" cy="{comp_y}" r="19" fill="{s.SURFACE}" stroke="{s.AMBER}" stroke-width="1.8"/>')
    parts.append(f'  <polygon points="{comp_x - 7},{comp_y - 12} {comp_x + 4},{comp_y} {comp_x - 2},{comp_y + 2}" fill="{s.RED}"/>')
    parts.append(f'  <polygon points="{comp_x + 7},{comp_y + 12} {comp_x - 4},{comp_y} {comp_x + 2},{comp_y - 2}" fill="{s.MUTED}"/>')
    parts.append(s.text(comp_x, comp_y + 32, "Compass", size=10, weight="700", fill=s.AMBER, anchor="middle"))
    parts.append(s.text(comp_x, comp_y + 44, "deflected", size=10, fill=s.AMBER, anchor="middle"))
    parts.append(s.text(628, 250, "Route DC leads away from compasses", size=11, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Current flow and magnetic field strength around a straight conductor",
        "Three panels compare zero current with no magnetic field, moderate current with spaced concentric flux rings, and high current with dense flux rings deflecting a nearby magnetic compass.",
        "\n".join(parts),
        marker_prefix="cf",
    )


def build_magnetic_circuits_lenz_svg() -> str:
    w, h = 760, 320
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            28,
            "Magnetic Core Reluctance and Lenz's Law (Back EMF)",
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
            "High permeability (μ) lowers reluctance (R) · Changing flux induces opposing voltage (3-2A3, 3-2A4, 3-2A5, 3-2A6)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Left panel: Air core vs Iron core
    parts.append(s.panel(20, 62, 352, 238, "A. Permeability (μ) and Reluctance (R = L / μA)", "Comparing identical coils with different core materials"))

    # Top sub-diagram: Air core
    parts.append(s.text(38, 128, "Air Core", size=12, weight="700", fill=s.INK))
    parts.append(s.text(38, 144, "Low μ · High R", size=10.5, fill=s.MUTED))
    parts.append(f'  <rect x="136" y="114" width="144" height="32" rx="4" fill="none" stroke="{s.GRID}" stroke-width="1.4" stroke-dasharray="5 3"/>')
    # Wide spreading flux arcs
    for dy in (-22, -10, 0, 10, 22):
        y_mid = 130 + dy * 1.45
        parts.append(
            f'  <path d="M 118 130 Q 208 {y_mid + dy * 0.9} 298 130" fill="none" stroke="{s.TEAL}" stroke-width="1.4" opacity="0.85"/>'
        )
    # Coil windings
    for i in range(6):
        wx = 150 + i * 21
        parts.append(f'  <path d="M {wx} 109 L {wx + 10} 151" stroke="{s.ACCENT}" stroke-width="3" stroke-linecap="round"/>')
    parts.append(s.text(308, 134, "Spread flux", size=10.5, fill=s.TEAL, weight="600"))

    # Bottom sub-diagram: Soft iron core
    parts.append(s.text(38, 224, "Iron Core", size=12, weight="700", fill=s.INK))
    parts.append(s.text(38, 240, "High μ · Low R", size=10.5, fill=s.TEAL))
    parts.append(f'  <rect x="136" y="210" width="144" height="32" rx="4" fill="{s.CORE}" stroke="{s.CORE_STROKE}" stroke-width="1.6"/>')
    # Tightly concentrated horizontal flux lines inside core
    for y_off in (217, 222, 226, 231, 236):
        parts.append(
            f'  <line x1="120" y1="{y_off}" x2="294" y2="{y_off}" stroke="{s.ACCENT}" stroke-width="1.8" marker-end="url(#mcl-arr-accent)"/>'
        )
    for i in range(6):
        wx = 150 + i * 21
        parts.append(f'  <path d="M {wx} 205 L {wx + 10} 247" stroke="{s.AMBER}" stroke-width="3" stroke-linecap="round"/>')
    parts.append(s.text(302, 229, "Dense flux", size=10.5, fill=s.ACCENT, weight="600"))

    parts.append(s.text(196, 282, "μ = B / H  (flux density ÷ magnetizing force)", size=11, weight="600", fill=s.MUTED, anchor="middle", mono=True))

    # Right panel: Lenz's law & Back EMF in an inductor
    parts.append(s.panel(388, 62, 352, 238, "B. Lenz's Law & Self-Induced Back EMF", "When applied current increases (dI/dt > 0)"))

    # Inductor coil graphic
    coil_y = 176
    coil_path = "M 426 176 L 462 176 "
    x = 462
    for _ in range(5):
        coil_path += f"C {x} 138, {x + 36} 138, {x + 36} 176 "
        x += 36
    coil_path += "L 702 176"
    parts.append(f'  <path d="{coil_path}" fill="none" stroke="{s.ACCENT}" stroke-width="3.2" stroke-linecap="round"/>')

    # Expanding magnetic field halos above coil
    parts.append(f'  <ellipse cx="552" cy="158" rx="108" ry="30" fill="none" stroke="{s.TEAL}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    parts.append(f'  <ellipse cx="552" cy="158" rx="126" ry="42" fill="none" stroke="{s.TEAL}" stroke-width="1.2" stroke-dasharray="3 4" opacity="0.75"/>')
    parts.append(s.text(552, 110, "Expanding magnetic field cuts windings", size=11, weight="600", fill=s.TEAL, anchor="middle"))

    # Applied current arrow (left -> right)
    parts.append(f'  <line x1="432" y1="204" x2="528" y2="204" stroke="{s.ACCENT}" stroke-width="2.4" marker-end="url(#mcl-arr-accent)"/>')
    parts.append(s.text(480, 222, "Applied EMF / +ΔI", size=11, weight="700", fill=s.ACCENT, anchor="middle"))

    # Opposing Back EMF arrow (right -> left)
    parts.append(f'  <line x1="672" y1="204" x2="574" y2="204" stroke="{s.RED}" stroke-width="2.4" marker-end="url(#mcl-arr-red)"/>')
    parts.append(s.text(624, 222, "Back EMF (voltage)", size=11, weight="700", fill=s.RED, anchor="middle"))

    # Polarity markers above coil ends
    parts.append(s.text(468, 193, "+", size=14, weight="800", fill=s.RED, anchor="middle", mono=True))
    parts.append(s.text(638, 193, "−", size=14, weight="800", fill=s.RED, anchor="middle", mono=True))

    # Summary pill inside right panel
    parts.append(f'  <rect x="412" y="242" width="304" height="44" rx="6" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1"/>')
    parts.append(s.text(564, 260, "Back EMF is an opposing VOLTAGE, not a current.", size=11.5, weight="700", fill=s.INK, anchor="middle"))
    parts.append(s.text(564, 276, "It resists rapid changes in current flow.", size=11, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Magnetic core reluctance and Lenz's law back EMF diagram",
        "Left panel compares a low-permeability air core with spread magnetic flux against a high-permeability iron core with concentrated flux. Right panel shows an inductor generating an opposing back EMF voltage when applied current increases.",
        "\n".join(parts),
        marker_prefix="mcl",
    )


def main() -> int:
    out_dir = ROOT / "assets" / "diagrams" / "e3-kt02"
    out_dir.mkdir(parents=True, exist_ok=True)

    outputs = {
        out_dir / "conductor-field.svg": build_conductor_field_svg(),
        out_dir / "magnetic-circuits-lenz.svg": build_magnetic_circuits_lenz_svg(),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"[OK] Wrote {path.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
