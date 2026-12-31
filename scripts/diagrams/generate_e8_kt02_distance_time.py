"""Generate SVG diagram for Element 8 Key Topic 2: RADAR Distance and Time Constants."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt02/radar-distance-time-constants.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 420
    parts = [
        text(28, 34, "RADAR Propagation Constants Compared", size=17, weight="700"),
        text(28, 54, "One-way travel (6.17 µs/NM) vs. round-trip RADAR mile (12.34 µs/NM) and metric 150 m/µs (8-2A1–8-2A6)", size=11.5, fill=MUTED),

        # Top track: One-way
        panel(24, 74, 832, 102, "One-Way Radio Wave Travel (8-2A1)", "Single trip from transmitter to target — NO echo return"),
        f'  <rect x="52" y="126" width="84" height="32" rx="6" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(94, 146, "Ship TX", size=11, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="470" y="126" width="84" height="32" rx="6" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="1.5"/>',
        text(512, 146, "Buoy (1 NM)", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        f'  <line x1="142" y1="142" x2="464" y2="142" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e8k02-arr-accent)"/>',
        text(303, 134, "6.17 µs / NM   (300 m/µs)", size=11, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="590" y="122" width="244" height="40" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        text(712, 139, "3 NM One-Way Example", size=10, fill=MUTED, anchor="middle"),
        text(712, 155, "3 × 6.17 = 18.51 µs", size=11.5, weight="700", fill=ACCENT, anchor="middle", mono=True),

        # Middle track: Round-trip
        panel(24, 190, 832, 114, "Two-Way Round-Trip RADAR Echo (8-2A2–8-2A6)", "Outgoing pulse + returning echo = 1 RADAR Mile"),
        f'  <rect x="52" y="246" width="84" height="36" rx="6" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(94, 268, "Ship TX/RX", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="470" y="246" width="84" height="36" rx="6" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="1.5"/>',
        text(512, 268, "Target (1 NM)", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        f'  <line x1="142" y1="256" x2="464" y2="256" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8k02-arr-accent)"/>',
        text(303, 249, "Out: 6.17 µs", size=10.5, weight="600", fill=ACCENT, anchor="middle"),
        f'  <line x1="464" y1="274" x2="142" y2="274" stroke="{TEAL}" stroke-width="2" marker-end="url(#e8k02-arr-teal)"/>',
        text(303, 290, "Back: 6.17 µs", size=10.5, weight="600", fill=TEAL, anchor="middle"),
        f'  <rect x="590" y="236" width="244" height="54" rx="6" fill="{TEAL}" fill-opacity="0.09" stroke="{TEAL}" stroke-width="1.4"/>',
        text(712, 258, "12.34 µs / NM (RADAR Mile)", size=12, weight="700", fill=TEAL, anchor="middle"),
        text(712, 278, "Metric: 150 meters / µs (8-2A3)", size=11, weight="600", fill=INK, anchor="middle"),

        # Bottom quick examples
        panel(24, 318, 264, 80, "5 NM Echo Time (8-2A4)", ""),
        text(156, 372, "5 × 12.34 = 61.7 µs", size=14, weight="700", fill=ACCENT, anchor="middle", mono=True),
        panel(308, 318, 264, 80, "10 NM Echo Time (8-2A5)", ""),
        text(440, 372, "10 × 12.34 = 123.4 µs", size=14, weight="700", fill=TEAL, anchor="middle", mono=True),
        panel(592, 318, 264, 80, "308.5 µs Delay → Range", ""),
        text(724, 372, "308.5 ÷ 12.34 = 25 NM", size=14, weight="700", fill=AMBER, anchor="middle", mono=True),
    ]
    return svg_doc(
        w, h,
        "RADAR Propagation Constants Compared",
        "Comparison of one-way 6.17 µs/NM propagation vs. round-trip 12.34 µs/NM RADAR mile and 150 m/µs metric constant with worked examples.",
        "\n".join(parts),
        marker_prefix="e8k02",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
