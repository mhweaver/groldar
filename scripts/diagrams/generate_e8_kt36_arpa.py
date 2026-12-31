"""Generate SVG diagram for Element 8 Key Topic 36: ARPA / CAS."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt36/arpa-vectors-cpa-and-trial-mode.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 410
    cx, cy, r = 236, 236, 114
    parts = [
        text(28, 34, "ARPA / CAS Collision Avoidance Display & Sensor Inputs", size=17, weight="700"),
        text(28, 54, "Target vectors (course & speed), CPA, Trial Maneuver mode, LOG OUT alarm, and non-inputs (8-36D1–D6)", size=10.4, fill=MUTED),

        # Left panel: ARPA Bridge Display
        panel(24, 72, 466, 314, "ARPA Bridge Display (8-36D2, D4–D6)", "Acquires & tracks targets — does NOT auto-steer the vessel"),
        f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <circle cx="{cx}" cy="{cy}" r="{r * 0.66:.1f}" fill="none" stroke="{GRID}" stroke-width="1"/>',
        f'  <circle cx="{cx}" cy="{cy}" r="{r * 0.33:.1f}" fill="none" stroke="{GRID}" stroke-width="1"/>',

        # Own ship center + heading vector
        f'  <circle cx="{cx}" cy="{cy}" r="5" fill="{ACCENT}"/>',
        f'  <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 44}" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8d36-arr-accent)"/>',
        text(cx - 10, cy + 16, "Own Ship", size=8.6, weight="700", fill=ACCENT, anchor="end"),

        # Target 1 with vector & CPA
        f'  <circle cx="304" cy="176" r="5" fill="{TEAL}"/>',
        f'  <line x1="304" y1="176" x2="256" y2="218" stroke="{TEAL}" stroke-width="2.4" marker-end="url(#e8d36-arr-teal)"/>',
        # Dashed extended path & CPA bracket
        f'  <line x1="256" y1="218" x2="220" y2="250" stroke="{AMBER}" stroke-width="1.3" stroke-dasharray="4,3"/>',
        f'  <line x1="{cx}" y1="{cy}" x2="246" y2="227" stroke="{RED}" stroke-width="1.8" stroke-dasharray="3,2"/>',
        text(312, 174, "Target 1", size=9.0, weight="700", fill=TEAL),
        text(266, 232, "CPA", size=9.0, weight="700", fill=RED),

        # Target 2 with vector
        f'  <circle cx="176" cy="196" r="5" fill="{AMBER}"/>',
        f'  <line x1="176" y1="196" x2="152" y2="154" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#e8d36-arr-amber)"/>',
        text(162, 212, "Target 2", size=8.8, weight="700", fill=AMBER, anchor="middle"),

        # Trial mode dashed alternate maneuver from own ship
        f'  <line x1="{cx}" y1="{cy}" x2="278" y2="282" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#e8d36-arr-amber)"/>',
        text(370, 208, "Vector Length = Speed", size=9.0, weight="700", fill=TEAL),
        text(370, 222, "Vector Direction = Course", size=9.0, fill=INK),
        text(370, 236, "(8-36D6)", size=8.4, fill=MUTED, mono=True),
        text(370, 272, "CPA = Closest Point", size=9.0, weight="700", fill=RED),
        text(370, 286, "of Approach (8-36D4)", size=8.8, fill=INK),
        text(370, 318, "Trial Mode = Assess", size=9.0, weight="700", fill=AMBER),
        text(370, 332, "proposed maneuvers", size=8.8, fill=INK),
        text(370, 345, "(8-36D2)", size=8.4, fill=MUTED, mono=True),

        # Right panel: Sensor inputs & alarms
        panel(506, 72, 370, 314, "ARPA Sensor Inputs & Alarms (8-36D1, D3)", "Required navigation feeds vs. excluded weather sensors"),

        # Valid green inputs
        f'  <rect x="526" y="132" width="330" height="36" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.3"/>',
        text(542, 154, "✓  GPS / Electronic Position Input", size=10.2, weight="700", fill=TEAL),

        f'  <rect x="526" y="176" width="330" height="36" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.3"/>',
        text(542, 198, "✓  Gyrocompass Heading Input", size=10.2, weight="700", fill=TEAL),

        f'  <rect x="526" y="220" width="330" height="66" rx="6" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.6"/>',
        text(542, 241, "✓  Doppler Speed Log Input", size=10.2, weight="700", fill=INK),
        text(542, 259, "Alarm: Speed doesn't auto-update →", size=9.2, fill=AMBER, weight="700"),
        text(542, 275, "\"LOG OUT\" displayed on ARPA (8-36D1)", size=9.2, weight="700", fill=AMBER, mono=True),

        # Crossed-out non-input
        f'  <rect x="526" y="304" width="330" height="58" rx="6" fill="{RED}" fill-opacity="0.09" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5,3"/>',
        text(542, 328, "✗  Wind Velocity From Anemometer", size=10.4, weight="700", fill=RED),
        text(542, 347, "NOT an ARPA input! (8-36D3)", size=9.2, weight="700", fill=RED),
    ]
    return svg_doc(
        w, h,
        "ARPA / CAS Collision Avoidance Display and Sensor Inputs",
        "Radar display showing tracked target vectors (speed and course), CPA dashed line, trial maneuver projection, valid GPS/gyro/speed-log inputs with LOG OUT alarm, and excluded anemometer.",
        "\n".join(parts),
        marker_prefix="e8d36",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
