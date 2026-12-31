"""Generate SVG diagram for Element 3 Key Topic 79: Repair Procedures."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, INK, MUTED, RED, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt79" / "pcb-rework-and-bench-safety.svg"


def build() -> str:
    w, h = 920, 400
    parts = [
        text(24, 34, "Electronics Repair Best Practices & PCB Bench Safety", size=17, weight="700"),
        text(24, 54, "Six professional rework and safety techniques covered in Key Topic 79 (3-79L1–3-79L6).", size=12, fill=MUTED),
    ]

    cards = [
        (24, 72, "1. Safety Glasses (3-79L6)", RED,
         "Most important PCB repair item",
         "Stops flying leads & hot solder pop"),
        (321, 72, "2. Vacuum Desoldering (3-79L2)", ACCENT,
         "Preferred for plated-through holes",
         "Protects copper barrel (no pick / >900 °F)"),
        (618, 72, "3. Hot Gas Bonder (3-79L5)", AMBER,
         "Non-contact melting of solder",
         "Hot-air reflow for surface-mount (SMD)"),
        (24, 232, "4. Thermal Wire Stripper (3-79L4)", TEAL,
         "Ideal wire-stripping method",
         "Melts insulation without nicking strands"),
        (321, 232, "5. Flush-Cut Pliers (3-79L3)", ACCENT,
         "Cut cable ties cleanly flush",
         "Prevents sharp angled stub razor hazards"),
        (618, 232, "6. ESD Wrist Strap (3-79L1)", RED,
         "Protects CMOS static-sensitive ICs",
         "Exam key: < 100,000 Ω resistance path"),
    ]

    for x, y, title, color, l1, l2 in cards:
        parts.append(panel(x, y, 278, 144, title, ""))
        parts.append(f'  <rect x="{x + 16}" y="{y + 46}" width="246" height="80" rx="6" fill="{BG}" stroke="{color}" stroke-width="1.6"/>')
        parts.append(text(x + 139, y + 80, l1, size=11.5, weight="700", fill=color, anchor="middle"))
        parts.append(text(x + 139, y + 100, l2, size=10.5, fill=MUTED, anchor="middle"))

    return svg_doc(
        w, h,
        "Electronics Repair Best Practices and PCB Bench Safety",
        "3x2 card grid covering safety glasses, vacuum desoldering, hot gas bonder reflow, thermal wire stripper, flush-cut pliers for cable ties, and ESD wrist strap.",
        "\n".join(parts),
        marker_prefix="e3k79",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
