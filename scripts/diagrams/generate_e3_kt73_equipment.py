"""Generate SVG diagram for Element 3 Key Topic 73: Aircraft Equipment Functions."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt73" / "aircraft-equipment-functions.svg"


def build() -> str:
    w, h = 920, 400
    parts = [
        text(24, 34, "Avionics Systems Overview: Equipment Functions & Safety", size=17, weight="700"),
        text(24, 54, "Six practical aviation equipment facts for Element 3 Key Topic 73 (3-73K1–3-73K6).", size=12, fill=MUTED),
    ]

    cards = [
        (24, 72, "1. 400 Hz Aircraft Power (3-73K1)", ACCENT,
         "Smaller & lighter magnetic devices",
         "(transformers, chokes, and filters)"),
        (321, 72, "2. Aviation Microphones (3-73K2)", TEAL,
         "Predominantly dynamic microphones",
         "(rugged moving-coil boom headsets)"),
        (618, 72, "3. HF vs. VHF TX Power (3-73K3)", AMBER,
         "Airborne HF = 100 W (skywave)",
         "Airborne VHF = 20 W (line-of-sight)"),
        (24, 232, "4. Ground Radar Safety (3-73K4)", RED,
         "Clear personnel ahead of nose dish",
         "(high-power RF radiation hazard)"),
        (321, 232, "5. VOR / LOC Antenna (3-73K5)", ACCENT,
         "Horizontally polarized V-dipole",
         "(omnidirectional horizontal reception)"),
        (618, 232, "6. SELCAL Alerting (3-73K6)", TEAL,
         "Selective 4-tone ground-to-air call",
         "(no continuous crew audio watch)"),
    ]

    for x, y, title, color, line1, line2 in cards:
        parts.append(panel(x, y, 278, 144, title, ""))
        parts.append(f'  <rect x="{x + 16}" y="{y + 46}" width="246" height="80" rx="6" fill="{BG}" stroke="{color}" stroke-width="1.6"/>')
        parts.append(text(x + 139, y + 80, line1, size=11.5, weight="700", fill=color, anchor="middle"))
        parts.append(text(x + 139, y + 100, line2, size=10.5, fill=MUTED, anchor="middle"))

    return svg_doc(
        w, h,
        "Avionics Systems Overview: Equipment Functions and Safety",
        "3x2 summary card grid covering 400 Hz aircraft power, dynamic microphones, HF vs VHF power, ground radar safety, VOR/LOC antenna polarization, and SELCAL alerting.",
        "\n".join(parts),
        marker_prefix="e3k73",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
