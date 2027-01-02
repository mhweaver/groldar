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
    w, h = 760, 320
    parts: list[str] = []

    # Header band
    parts.append(
        s.text(
            w / 2,
            26,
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

    cy = 186

    # Panel 1: Zero current
    parts.append(s.panel(20, 62, 224, 238, "1. Zero Current (I = 0)", "Open switch or resting voltage"))
    cx1 = 132
    parts.append(f'  <circle cx="{cx1}" cy="{cy}" r="18" fill="{s.CORE}" stroke="{s.CORE_STROKE}" stroke-width="2"/>')
    parts.append(s.text(cx1, cy + 4, "Cu", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
    parts.append(s.text(cx1, 238, "No concentric flux lines", size=11.5, fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx1, 258, "Stationary charge alone", size=11.5, fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx1, 276, "produces no B-field", size=11.5, fill=s.MUTED, anchor="middle"))

    # Panel 2: Moderate current (I)
    parts.append(s.panel(268, 62, 224, 238, "2. Low Current (I)", "Moderate magnetic field"))
    cx2 = 380
    for r in (36, 54):
        parts.append(
            f'  <circle cx="{cx2}" cy="{cy}" r="{r}" fill="none" stroke="{s.TEAL}" stroke-width="2" stroke-dasharray="6 4"/>'
        )
    # Direction ticks (counter-clockwise for conventional current out of page; SVG y increases downward)
    parts.append(f'  <path d="M {cx2 - 36} {cy - 2} L {cx2 - 36} {cy + 4}" stroke="{s.TEAL}" stroke-width="2" marker-end="url(#cf-arr-teal)"/>')
    parts.append(f'  <path d="M {cx2 + 54} {cy + 2} L {cx2 + 54} {cy - 4}" stroke="{s.TEAL}" stroke-width="2" marker-end="url(#cf-arr-teal)"/>')
    parts.append(f'  <circle cx="{cx2}" cy="{cy}" r="18" fill="{s.ACCENT}" stroke="{s.INK}" stroke-width="1.5"/>')
    parts.append(f'  <circle cx="{cx2}" cy="{cy}" r="4.5" fill="{s.SURFACE}"/>')
    parts.append(s.text(cx2, 280, "Current out of page (dot · CCW)", size=11.5, fill=s.MUTED, anchor="middle"))

    # Panel 3: Higher current (2I) + nearby compass deflection
    parts.append(s.panel(516, 62, 224, 238, "3. High Current (2I)", "Stronger, denser flux field"))
    cx3 = 586
    for r, sw in ((28, 2.4), (39, 2.2), (50, 1.9), (60, 1.6)):
        parts.append(
            f'  <circle cx="{cx3}" cy="{cy}" r="{r}" fill="none" stroke="{s.ACCENT}" stroke-width="{sw}"/>'
        )
    parts.append(f'  <path d="M {cx3 - 39} {cy - 2} L {cx3 - 39} {cy + 4}" stroke="{s.ACCENT}" stroke-width="2" marker-end="url(#cf-arr-accent)"/>')
    parts.append(f'  <path d="M {cx3 + 50} {cy + 2} L {cx3 + 50} {cy - 4}" stroke="{s.ACCENT}" stroke-width="2" marker-end="url(#cf-arr-accent)"/>')
    parts.append(f'  <circle cx="{cx3}" cy="{cy}" r="17" fill="{s.ACCENT}" stroke="{s.INK}" stroke-width="1.5"/>')
    parts.append(f'  <circle cx="{cx3}" cy="{cy}" r="4.5" fill="{s.SURFACE}"/>')

    # Small deflected compass next to high-current conductor
    comp_x = 692
    parts.append(f'  <circle cx="{comp_x}" cy="{cy}" r="20" fill="{s.SURFACE}" stroke="{s.AMBER}" stroke-width="1.8"/>')
    parts.append(f'  <polygon points="{comp_x - 7},{cy - 13} {comp_x + 4},{cy} {comp_x - 2},{cy + 2}" fill="{s.RED}"/>')
    parts.append(f'  <polygon points="{comp_x + 7},{cy + 13} {comp_x - 4},{cy} {comp_x + 2},{cy - 2}" fill="{s.MUTED}"/>')
    parts.append(s.text(comp_x, cy + 34, "Compass", size=11, weight="700", fill=s.AMBER, anchor="middle"))
    parts.append(s.text(comp_x, cy + 48, "deflected", size=11, fill=s.AMBER, anchor="middle"))
    parts.append(s.text(628, 280, "Route DC leads away from compasses", size=11.5, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Current flow and magnetic field strength around a straight conductor",
        "Three panels compare zero current with no magnetic field, moderate current with spaced concentric flux rings, and high current with dense flux rings deflecting a nearby magnetic compass.",
        "\n".join(parts),
        marker_prefix="cf",
    )


def build_magnetic_circuits_lenz_svg() -> str:
    w, h = 760, 360
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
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
    parts.append(s.panel(20, 62, 352, 278, "A. Permeability (μ) and Reluctance (R = L / μA)", "Comparing identical coils with different core materials"))

    # Top sub-diagram: Air core centered at y=168
    parts.append(s.text(36, 165, "Air Core", size=12, weight="700", fill=s.INK))
    parts.append(s.text(36, 181, "Low μ · High R", size=11, fill=s.MUTED))
    parts.append(f'  <rect x="136" y="152" width="144" height="32" rx="4" fill="none" stroke="{s.GRID}" stroke-width="1.4" stroke-dasharray="5 3"/>')
    # Wide spreading flux arcs (peak cleanly below subtitle at y=104)
    for dy in (-18, -9, 0, 9, 18):
        y_ctrl = 168 + dy * 1.4
        parts.append(
            f'  <path d="M 118 168 Q 208 {y_ctrl:.1f} 298 168" fill="none" stroke="{s.TEAL}" stroke-width="1.5" opacity="0.88"/>'
        )
    # Coil windings
    for i in range(6):
        wx = 150 + i * 21
        parts.append(f'  <path d="M {wx} 147 L {wx + 10} 189" stroke="{s.ACCENT}" stroke-width="3" stroke-linecap="round"/>')
    parts.append(s.text(304, 172, "Spread flux", size=11, fill=s.TEAL, weight="600"))

    # Bottom sub-diagram: Soft iron core centered at y=254
    parts.append(s.text(36, 251, "Iron Core", size=12, weight="700", fill=s.INK))
    parts.append(s.text(36, 267, "High μ · Low R", size=11, fill=s.TEAL))
    parts.append(f'  <rect x="136" y="238" width="144" height="32" rx="4" fill="{s.CORE}" stroke="{s.CORE_STROKE}" stroke-width="1.6"/>')
    # Tightly concentrated horizontal flux lines inside core
    for y_off in (244, 249, 254, 259, 264):
        parts.append(
            f'  <line x1="120" y1="{y_off}" x2="294" y2="{y_off}" stroke="{s.ACCENT}" stroke-width="1.8" marker-end="url(#mcl-arr-accent)"/>'
        )
    for i in range(6):
        wx = 150 + i * 21
        parts.append(f'  <path d="M {wx} 233 L {wx + 10} 275" stroke="{s.AMBER}" stroke-width="3" stroke-linecap="round"/>')
    parts.append(s.text(302, 258, "Dense flux", size=11, fill=s.ACCENT, weight="600"))

    parts.append(s.text(196, 320, "μ = B / H  (flux density ÷ magnetizing force)", size=11, weight="600", fill=s.MUTED, anchor="middle", mono=True))

    # Right panel: Lenz's law & Back EMF in an inductor
    parts.append(s.panel(388, 62, 352, 278, "B. Lenz's Law & Self-Induced Back EMF", "When applied current increases (dI/dt > 0)"))

    # Label positioned cleanly below subtitle (y=104)
    parts.append(s.text(564, 134, "Expanding magnetic field cuts windings", size=11.5, weight="600", fill=s.TEAL, anchor="middle"))

    # Expanding magnetic field halos centered at (564, 186)
    parts.append(f'  <ellipse cx="564" cy="186" rx="106" ry="24" fill="none" stroke="{s.TEAL}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    parts.append(f'  <ellipse cx="564" cy="186" rx="124" ry="35" fill="none" stroke="{s.TEAL}" stroke-width="1.2" stroke-dasharray="3 4" opacity="0.75"/>')

    # Inductor coil graphic centered around y=204 (loops peaking at y=168)
    coil_path = "M 426 204 L 474 204 "
    x = 474
    for _ in range(5):
        coil_path += f"C {x} 168, {x + 36} 168, {x + 36} 204 "
        x += 36
    coil_path += "L 702 204"
    parts.append(f'  <path d="{coil_path}" fill="none" stroke="{s.ACCENT}" stroke-width="3.2" stroke-linecap="round"/>')

    # Polarity markers just below coil ends
    parts.append(s.text(478, 222, "+", size=14, weight="800", fill=s.RED, anchor="middle", mono=True))
    parts.append(s.text(648, 222, "−", size=14, weight="800", fill=s.RED, anchor="middle", mono=True))

    # Applied current arrow (left -> right)
    parts.append(f'  <line x1="432" y1="236" x2="532" y2="236" stroke="{s.ACCENT}" stroke-width="2.4" marker-end="url(#mcl-arr-accent)"/>')
    parts.append(s.text(482, 254, "Applied EMF / +ΔI", size=11.5, weight="700", fill=s.ACCENT, anchor="middle"))

    # Opposing Back EMF arrow (right -> left)
    parts.append(f'  <line x1="696" y1="236" x2="594" y2="236" stroke="{s.RED}" stroke-width="2.4" marker-end="url(#mcl-arr-red)"/>')
    parts.append(s.text(645, 254, "Back EMF (voltage)", size=11.5, weight="700", fill=s.RED, anchor="middle"))

    # Summary pill inside right panel
    parts.append(f'  <rect x="412" y="272" width="304" height="48" rx="6" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1"/>')
    parts.append(s.text(564, 292, "Back EMF is an opposing VOLTAGE, not a current.", size=12, weight="700", fill=s.INK, anchor="middle"))
    parts.append(s.text(564, 310, "It resists rapid changes in current flow.", size=11.5, fill=s.MUTED, anchor="middle"))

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
