"""Generate SVG diagram for Element 8 Key Topic 4: Duty Cycle and Average Power."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt04/duty-cycle-and-average-power.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 410
    parts = [
        text(28, 34, "Pulse RADAR Duty Cycle & Peak-to-Average Power", size=17, weight="700"),
        text(28, 54, "Equal-area energy rule explains why a 100 kW pulse averages down to just 40 W (8-4A1–8-4A6)", size=11.5, fill=MUTED),

        panel(24, 72, 540, 314, "Equal-Area Rectangle Rule (One Full PRI)", "Energy per pulse = Peak Power × PW = Average Power × PRI"),
        # Axes
        f'  <line x1="68" y1="306" x2="532" y2="306" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="68" y1="306" x2="68" y2="132" stroke="{INK}" stroke-width="1.8"/>',
        # Tall narrow peak pulse
        f'  <rect x="76" y="142" width="26" height="164" fill="{ACCENT}" fill-opacity="0.24" stroke="{ACCENT}" stroke-width="2.2"/>',
        text(112, 160, "P_peak = 100 kW", size=11.5, weight="700", fill=ACCENT),
        text(112, 176, "PW = 1 µs (ON Time)", size=10, fill=MUTED),
        # Long low average power bar
        f'  <rect x="68" y="288" width="446" height="18" fill="{TEAL}" fill-opacity="0.25" stroke="{TEAL}" stroke-width="1.8"/>',
        text(296, 278, "Equal Total Energy Area → P_avg = 40 W", size=11, weight="700", fill=TEAL, anchor="middle"),
        # PRI bracket
        f'  <line x1="68" y1="330" x2="514" y2="330" stroke="{AMBER}" stroke-width="1.6" marker-start="url(#e8k04-arr-amber)" marker-end="url(#e8k04-arr-amber)"/>',
        text(291, 350, "PRI = 1 / PRF = 2,500 µs  (PRF = 400 Hz)", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(291, 368, "Listening time dominates (99.96% OFF)", size=10, fill=MUTED, anchor="middle"),

        # Formula card
        panel(584, 72, 272, 314, "Core Power Formulas", "Keep units consistent (W, s, Hz)"),
        f'  <rect x="604" y="130" width="232" height="58" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        text(720, 152, "Duty Cycle", size=10.5, weight="600", fill=MUTED, anchor="middle"),
        text(720, 172, "DC = PW / PRI = PW × PRF", size=11.8, weight="700", fill=ACCENT, anchor="middle", mono=True),

        f'  <rect x="604" y="202" width="232" height="58" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        text(720, 224, "Average Power", size=10.5, weight="600", fill=MUTED, anchor="middle"),
        text(720, 244, "P_avg = P_peak × DC", size=12.5, weight="700", fill=TEAL, anchor="middle", mono=True),

        f'  <rect x="604" y="274" width="232" height="58" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>',
        text(720, 296, "Peak Power", size=10.5, weight="600", fill=MUTED, anchor="middle"),
        text(720, 316, "P_peak = P_avg / DC", size=12.5, weight="700", fill=AMBER, anchor="middle", mono=True),

        text(720, 360, "DC = 1 µs × 400 Hz = 0.0004", size=10.5, weight="600", fill=INK, anchor="middle", mono=True),
        text(720, 376, "P_avg = 100 kW × 0.0004 = 40 W", size=10.5, weight="600", fill=TEAL, anchor="middle", mono=True),
    ]
    return svg_doc(
        w, h,
        "Pulse RADAR Duty Cycle and Peak-to-Average Power",
        "Equal-area rectangle diagram contrasting a tall narrow 100 kW pulse with its 40 W average power across the full PRI, plus core duty cycle formulas.",
        "\n".join(parts),
        marker_prefix="e8k04",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
