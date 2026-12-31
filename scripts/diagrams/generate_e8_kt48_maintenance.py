"""Generate SVG diagram for Element 8 Key Topic 48: Maintenance."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt48/radar-maintenance-toolkit.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 420
    cards = [
        (24, 72, "1. Rusty Parabolic Dish (8-48F1)", "Corrosion / paint damage on reflector", "Decreases performance,", "especially for weak targets", AMBER),
        (313, 72, "2. Echo Box (8-48F2)", "Tunable microwave test cavity", "Tests & tunes RADAR by", "providing artificial targets", TEAL),
        (602, 72, "3. Clean Waveguide (8-48F3)", "Prevent moisture & dust buildup", "Keep interior surface", "as clean as possible", ACCENT),
        (24, 244, "4. #1 Servicing Tool (8-48F4)", "Observes pulses & timing live", "Oscilloscope is the most", "useful servicing instrument", TEAL),
        (313, 244, "5. Magnetron Tools (8-48F5)", "Avoid pulling strong magnet", "Use a non-magnetic", "screwdriver when replacing", AMBER),
        (602, 244, "6. Water in Waveguide (8-48F6)", "Moisture pooling symptom on PPI", "Large circular rings", "near the center of display", RED),
    ]
    parts = [
        text(28, 34, "Preventive RADAR Maintenance Toolkit (Key Topic 48)", size=17, weight="700"),
        text(28, 54, "Six core shipboard maintenance habits, test tools, and moisture symptoms (8-48F1–F6)", size=10.5, fill=MUTED),
    ]
    for x, y, title, sub, line1, line2, color in cards:
        parts.append(panel(x, y, 274, 152, title, sub))
        parts.append(f'  <rect x="{x + 16}" y="{y + 62}" width="242" height="72" rx="6" fill="{color}" fill-opacity="0.10" stroke="{color}" stroke-width="1.4"/>')
        parts.append(text(x + 137, y + 92, line1, size=10.8, weight="700", fill=color, anchor="middle"))
        parts.append(text(x + 137, y + 112, line2, size=10, weight="600", fill=INK, anchor="middle"))
    return svg_doc(
        w, h,
        "Preventive RADAR Maintenance Toolkit",
        "Three-by-two checklist summarizing rusty parabolic dish loss, echo box testing, clean waveguide interiors, oscilloscope servicing, non-magnetic magnetron tools, and water-in-waveguide rings.",
        "\n".join(parts),
        marker_prefix="e8e48",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
