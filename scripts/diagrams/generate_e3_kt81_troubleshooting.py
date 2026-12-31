"""Generate SVG diagram for Element 3 Key Topic 81: Troubleshooting."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, INK, MUTED, RED, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt81" / "field-troubleshooting-scenarios.svg"


def build() -> str:
    w, h = 920, 400
    parts = [
        text(24, 34, "Field Troubleshooting Playbook: Six Practical Scenarios", size=17, weight="700"),
        text(24, 54, "SSB carrier leak, elevator EMI bypass, programming, SDR BIST, and marine DSC/MMSI (3-81L1–3-81L6).", size=12, fill=MUTED),
    ]

    cards = [
        (24, 72, "1. Marine SSB Carrier Fault (3-81L1)", RED,
         "Keyed 150 W SSB reads 75 W (no voice)",
         "Defect causing carrier leak (normal = 0 W)"),
        (321, 72, "2. Elevator Tach EMI (3-81L2)", AMBER,
         ".01 µF ceramic cap across tach leads",
         "Shunts RF EMI; leaves low-freq signal intact"),
        (618, 72, "3. Radio Programming (3-81L3)", ACCENT,
         "Laptop computer via interface cable",
         "Common commercial programming method"),
        (24, 232, "4. SDR Quick Evaluation (3-81L4)", TEAL,
         "Built-in self-test (BIST) feature",
         "Fast overall hardware/firmware check"),
        (321, 232, "5. Verify DSC GPS Feed (3-81L5)", ACCENT,
         "Check lat/lon coordinates on display",
         "NEVER press red Distress button to test!"),
        (618, 232, "6. Activate VHF DSC (3-81L6)", TEAL,
         "Input registered 9-digit MMSI number",
         "Enables DSC emergency & selective calling"),
    ]

    for x, y, title, color, l1, l2 in cards:
        parts.append(panel(x, y, 278, 144, title, ""))
        parts.append(f'  <rect x="{x + 16}" y="{y + 46}" width="246" height="80" rx="6" fill="{BG}" stroke="{color}" stroke-width="1.6"/>')
        parts.append(text(x + 139, y + 80, l1, size=11, weight="700", fill=color, anchor="middle"))
        parts.append(text(x + 139, y + 100, l2, size=10, fill=MUTED, anchor="middle"))

    return svg_doc(
        w, h,
        "Field Troubleshooting Playbook: Six Practical Scenarios",
        "3x2 troubleshooting card grid covering SSB carrier leak, .01 uF EMI bypass capacitor, laptop radio programming, SDR built-in self-test, DSC GPS check, and MMSI activation.",
        "\n".join(parts),
        marker_prefix="e3k81",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
