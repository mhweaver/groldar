"""Generate SVG diagram for Element 8 Key Topic 47: Equipment Faults-4."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt47/field-radar-fault-isolation.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 420
    cards = [
        (24, 72, "1. No Magnetic Field (8-47F1)", "Magnet removed from magnetron", "Quickly destroys itself", "from excessive current flow", RED),
        (313, 72, "2. Bearing Mismatch (8-47F2)", "Visual dead-ahead vs. rotated PPI", "1st Suspect: Incorrect", "antenna position information", AMBER),
        (602, 72, "3. Loss After Rain (8-47F3)", "Distant targets vanish post-rain", "Leak in waveguide", "or rotary joint", ACCENT),
        (24, 244, "4. High VSWR (8-47F4)", "Waveguide & rotary joint test OK", "Malfunctioning waveguide", "array termination load", RED),
        (313, 244, "5. Dual-Radar Disagreement (8-47F5)", "Two consoles show different NM", "Check sweep & timing", "circuits of both indicators", TEAL),
        (602, 244, "6. High Current Meter (8-47F6)", "Magnetron current pegged high", "Decrease of magnetic", "field strength", RED),
    ]
    parts = [
        text(28, 34, "Field RADAR Fault Isolation Playbook (Key Topic 47)", size=17, weight="700"),
        text(28, 54, "Six shipboard symptom-to-root-cause cards covering magnetrons, bearing, rain leaks, VSWR, and range checks (8-47F1–F6)", size=10.5, fill=MUTED),
    ]
    for x, y, title, sub, line1, line2, color in cards:
        parts.append(panel(x, y, 274, 152, title, sub))
        parts.append(f'  <rect x="{x + 16}" y="{y + 62}" width="242" height="72" rx="6" fill="{color}" fill-opacity="0.10" stroke="{color}" stroke-width="1.4"/>')
        parts.append(text(x + 137, y + 92, line1, size=11, weight="700", fill=color, anchor="middle"))
        parts.append(text(x + 137, y + 112, line2, size=10.2, weight="600", fill=INK, anchor="middle"))
    return svg_doc(
        w, h,
        "Field RADAR Fault Isolation Playbook",
        "Three-by-two grid of shipboard radar fault-isolation cards covering missing magnetron magnet, bearing error, rain leak, high VSWR array termination, dual-radar range disagreement, and high current meter deflection.",
        "\n".join(parts),
        marker_prefix="e8e47",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
