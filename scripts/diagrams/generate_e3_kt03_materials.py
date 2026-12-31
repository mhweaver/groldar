#!/usr/bin/env python3
"""Generate original technical SVG diagrams for Element 3, Key Topic 3: Materials.

Outputs:
  - assets/diagrams/e3-kt03/galvanic-series-marine.svg
  - assets/diagrams/e3-kt03/skin-effect.svg
"""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import style as s  # noqa: E402


def build_galvanic_series_svg() -> str:
    w, h = 760, 380
    parts: list[str] = []

    extra_defs = f"""
  <defs>
    <linearGradient id="gs-grad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{s.TEAL}"/>
      <stop offset="50%" stop-color="{s.ACCENT}"/>
      <stop offset="100%" stop-color="{s.AMBER}"/>
    </linearGradient>
  </defs>"""

    parts.append(
        s.text(
            w / 2,
            26,
            "Marine Galvanic Series and Zinc Sacrificial Anode Protection",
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
            "Dissimilar metals in seawater form a battery cell · Zinc sacrifices itself to protect bronze & stainless (3-3A1, 3-3A3, 3-3A5)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Left panel: Galvanic series vertical scale
    parts.append(s.panel(20, 62, 310, 298, "Seawater Galvanic Series", "Relative nobility in salt water"))

    parts.append(s.text(42, 121, "Most Noble / Cathodic", size=11, weight="700", fill=s.TEAL))
    parts.append(s.text(42, 134, "(Least affected)", size=10.5, fill=s.MUTED))

    bar_x, bar_y, bar_w, bar_h = 46, 144, 24, 168
    parts.append(f'  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="url(#gs-grad)" stroke="{s.GRID}" stroke-width="1"/>')

    metals = [
        (156, "Stainless Steel", "Propeller shaft (protected)", s.TEAL),
        (194, "Bronze", "Through-hull fitting", s.ACCENT),
        (232, "Lead", "Ballast keel", s.INK),
        (270, "Aluminum", "Outdrive housing", s.AMBER),
        (304, "Zinc", "Sacrificial anode (corrodes)", s.RED),
    ]
    for ty, name, desc, color in metals:
        parts.append(f'  <line x1="{bar_x + bar_w}" y1="{ty}" x2="{bar_x + bar_w + 14}" y2="{ty}" stroke="{color}" stroke-width="2"/>')
        parts.append(f'  <circle cx="{bar_x + bar_w + 14}" cy="{ty}" r="3.2" fill="{color}"/>')
        parts.append(s.text(bar_x + bar_w + 24, ty - 2, name, size=11.8, weight="700", fill=color))
        parts.append(s.text(bar_x + bar_w + 24, ty + 12, desc, size=10.5, fill=s.MUTED))

    parts.append(s.text(42, 333, "Most Active / Anodic", size=11, weight="700", fill=s.RED))
    parts.append(s.text(42, 346, "(Corrodes first)", size=10.5, fill=s.MUTED))

    # Right panel: Submerged hull schematic
    parts.append(s.panel(346, 62, 394, 298, "Sacrificial Anode in Action", "Galvanic corrosion current protection loop"))

    # Waterline & seawater region
    parts.append(f'  <rect x="364" y="182" width="358" height="158" rx="6" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1"/>')
    parts.append(f'  <path d="M 364 182 Q 394 176 424 182 T 484 182 T 544 182 T 604 182 T 664 182 T 722 182" fill="none" stroke="{s.TEAL}" stroke-width="2"/>')
    parts.append(s.text(543, 330, "Seawater (Electrolyte) — ion path completes circuit", size=11, weight="600", fill=s.TEAL, anchor="middle"))

    # Hull outline (above/below waterline)
    parts.append(f'  <path d="M 378 142 L 708 142 L 690 218 L 410 218 Z" fill="{s.CORE}" stroke="{s.CORE_STROKE}" stroke-width="1.8"/>')
    parts.append(s.text(543, 162, "Vessel Hull (interior above waterline)", size=11.5, weight="700", fill=s.INK, anchor="middle"))

    # Internal bonding wire connecting all three submerged parts
    parts.append(f'  <polyline points="452,226 452,190 554,190 554,226" fill="none" stroke="{s.ACCENT}" stroke-width="2.4"/>')
    parts.append(f'  <polyline points="554,190 644,190 644,226" fill="none" stroke="{s.ACCENT}" stroke-width="2.4"/>')
    parts.append(f'  <line x1="482" y1="190" x2="526" y2="190" stroke="{s.ACCENT}" stroke-width="2.4" marker-end="url(#gs-arr-accent)"/>')
    parts.append(f'  <line x1="582" y1="190" x2="622" y2="190" stroke="{s.ACCENT}" stroke-width="2.4" marker-end="url(#gs-arr-accent)"/>')
    parts.append(s.text(548, 181, "Bonding wire (e⁻ flow →)", size=10.8, weight="700", fill=s.ACCENT, anchor="middle"))

    # Zinc anode block (left)
    parts.append(f'  <rect x="424" y="218" width="56" height="24" rx="3" fill="{s.AMBER}" stroke="{s.RED}" stroke-width="1.6"/>')
    parts.append(s.text(452, 234, "ZINC", size=11, weight="800", fill=s.SURFACE, anchor="middle", mono=True))
    parts.append(s.text(452, 258, "Sacrificial", size=10.8, weight="700", fill=s.RED, anchor="middle"))
    parts.append(s.text(452, 271, "Anode", size=10.8, fill=s.RED, anchor="middle"))

    # Bronze through-hull (center)
    parts.append(f'  <rect x="536" y="218" width="36" height="22" rx="3" fill="{s.CORE_STROKE}" stroke="{s.INK}" stroke-width="1.4"/>')
    parts.append(s.text(554, 258, "Bronze", size=10.8, weight="700", fill=s.INK, anchor="middle"))
    parts.append(s.text(554, 271, "Through-Hull", size=10.2, fill=s.MUTED, anchor="middle"))

    # Stainless propeller shaft (right)
    parts.append(f'  <rect x="626" y="218" width="36" height="22" rx="3" fill="{s.TEAL}" stroke="{s.INK}" stroke-width="1.4"/>')
    parts.append(s.text(644, 258, "Stainless", size=10.8, weight="700", fill=s.TEAL, anchor="middle"))
    parts.append(s.text(644, 271, "Prop Shaft", size=10.2, fill=s.MUTED, anchor="middle"))

    # Dissolving Zn ion arrows through seawater
    parts.append(f'  <path d="M 452 246 Q 486 306 546 286" fill="none" stroke="{s.RED}" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#gs-arr-red)"/>')
    parts.append(f'  <path d="M 466 246 Q 540 318 636 286" fill="none" stroke="{s.RED}" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#gs-arr-red)"/>')
    parts.append(s.text(538, 309, "Zn²⁺ ions dissolve off zinc (current loop)", size=10.5, weight="600", fill=s.RED, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Marine galvanic series and zinc sacrificial anode protection",
        "Left panel ranks stainless steel, bronze, lead, aluminum, and zinc on a vertical seawater galvanic series from most noble to most active. Right panel shows a vessel hull with a sacrificial zinc anode bonded to a bronze through-hull and stainless propeller shaft in seawater.",
        "\n".join(parts),
        extra_defs=extra_defs,
        marker_prefix="gs",
    )


def build_skin_effect_svg() -> str:
    w, h = 760, 340
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "RF Skin Effect Cross-Section: DC vs. HF vs. VHF / UHF",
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
            "Higher frequency forces AC current to the outer surface · Skin depth δ ∝ 1/√f (3-3A4)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    parts.append(s.panel(20, 62, 720, 258, "Increasing Frequency →", "Cross-section of identical round copper conductors"))

    # Horizontal progression arrows
    parts.append(f'  <line x1="234" y1="186" x2="288" y2="186" stroke="{s.TEAL}" stroke-width="2.4" marker-end="url(#se-arr-teal)"/>')
    parts.append(f'  <line x1="472" y1="186" x2="526" y2="186" stroke="{s.TEAL}" stroke-width="2.4" marker-end="url(#se-arr-teal)"/>')

    cy = 186
    r = 58

    # Circle 1: DC / 60 Hz — full uniform shading
    cx1 = 152
    parts.append(s.text(cx1, 118, "DC / 60 Hz", size=12.5, weight="700", fill=s.INK, anchor="middle"))
    parts.append(f'  <circle cx="{cx1}" cy="{cy}" r="{r}" fill="{s.ACCENT}" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(s.text(cx1, cy + 4, "100% area", size=11.5, weight="700", fill=s.SURFACE, anchor="middle"))
    parts.append(s.text(cx1, 266, "Uniform current across", size=11, fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx1, 281, "entire cross-section", size=11, fill=s.MUTED, anchor="middle"))

    # Circle 2: HF (~10 MHz) — outer ring shaded, hollow center
    cx2 = 380
    parts.append(s.text(cx2, 118, "HF (~10 MHz)", size=12.5, weight="700", fill=s.INK, anchor="middle"))
    parts.append(f'  <circle cx="{cx2}" cy="{cy}" r="{r}" fill="{s.ACCENT}" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(f'  <circle cx="{cx2}" cy="{cy}" r="36" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2" stroke-dasharray="4 3"/>')
    parts.append(s.text(cx2, cy - 3, "Unused", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx2, cy + 11, "core", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx2, 266, "Current crowds toward", size=11, fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx2, 281, "the outer perimeter", size=11, fill=s.MUTED, anchor="middle"))

    # Circle 3: VHF / UHF (~500 MHz) — razor-thin outer rim + callout bracket for δ
    cx3 = 608
    parts.append(s.text(cx3, 118, "VHF / UHF (~500 MHz)", size=12.5, weight="700", fill=s.INK, anchor="middle"))
    parts.append(f'  <circle cx="{cx3}" cy="{cy}" r="{r}" fill="{s.ACCENT}" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(f'  <circle cx="{cx3}" cy="{cy}" r="50" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1"/>')
    parts.append(s.text(cx3, cy - 3, "Unused core", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx3, cy + 11, "area", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))

    # Skin depth bracket callout on right edge of Circle 3
    parts.append(f'  <line x1="{cx3 + 50}" y1="{cy - 22}" x2="{cx3 + 50}" y2="{cy - 40}" stroke="{s.RED}" stroke-width="1.4"/>')
    parts.append(f'  <line x1="{cx3 + 58}" y1="{cy - 22}" x2="{cx3 + 58}" y2="{cy - 40}" stroke="{s.RED}" stroke-width="1.4"/>')
    parts.append(f'  <line x1="{cx3 + 50}" y1="{cy - 36}" x2="{cx3 + 74}" y2="{cy - 36}" stroke="{s.RED}" stroke-width="1.5"/>')
    parts.append(s.text(cx3 + 76, cy - 39, "Skin Depth", size=10.5, weight="700", fill=s.RED))
    parts.append(s.text(cx3 + 76, cy - 26, "δ ∝ 1/√f", size=10.5, weight="700", fill=s.RED, mono=True))

    parts.append(s.text(cx3, 266, "Microscopic surface layer;", size=11, fill=s.MUTED, anchor="middle"))
    parts.append(s.text(cx3, 281, "higher effective RF resistance", size=11, weight="600", fill=s.INK, anchor="middle"))

    # Bottom legend
    parts.append(f'  <rect x="190" y="295" width="14" height="14" rx="3" fill="{s.ACCENT}" stroke="{s.INK}" stroke-width="1"/>')
    parts.append(s.text(210, 306, "Active Current Path", size=11.5, weight="600", fill=s.INK))
    parts.append(f'  <rect x="378" y="295" width="14" height="14" rx="3" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    parts.append(s.text(398, 306, "Unused Core Area", size=11.5, weight="600", fill=s.MUTED))

    return s.svg_doc(
        w,
        h,
        "RF skin effect conductor cross-sections across increasing frequency",
        "Three equal circular wire cross-sections compare uniform DC current flow, outer-ring HF current crowding at 10 MHz, and razor-thin VHF/UHF surface conduction at 500 MHz labeled with skin depth delta proportional to 1 over square root of f.",
        "\n".join(parts),
        marker_prefix="se",
    )


def main() -> int:
    out_dir = ROOT / "assets" / "diagrams" / "e3-kt03"
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        out_dir / "galvanic-series-marine.svg": build_galvanic_series_svg(),
        out_dir / "skin-effect.svg": build_skin_effect_svg(),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"[OK] Wrote {path.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
