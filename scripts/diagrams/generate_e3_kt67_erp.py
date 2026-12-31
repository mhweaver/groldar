"""Generate SVG diagram for Element 3 Key Topic 67: Repeater ERP Link Budget."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt67" / "repeater-erp-link-budget.svg"


def build() -> str:
    w, h = 920, 340
    parts = [
        text(24, 34, "Commercial Repeater ERP System Chain & dB Multiplier Ladder", size=17, weight="700"),
        text(24, 54, "Sum all stage losses (−dB) and antenna gain (+dB) first, then multiply TX power (3-67J1–3-67J6).", size=12, fill=MUTED),

        # Top chain panel
        panel(24, 72, 872, 124, "1. Repeater Signal-Flow Link Budget", "ERP = P_TX × 10^(dB_net / 10)"),

        f'  <rect x="44" y="124" width="142" height="52" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(115, 146, "Repeater TX", size=11.5, weight="700", fill=ACCENT, anchor="middle"),
        text(115, 163, "P_TX (Watts)", size=10, fill=MUTED, anchor="middle", mono=True),
        f'  <line x1="186" y1="150" x2="212" y2="150" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k67-arr-accent)"/>',

        f'  <rect x="216" y="124" width="152" height="52" rx="6" fill="{BG}" stroke="{RED}" stroke-width="1.6"/>',
        text(292, 146, "Duplexer / Isolator", size=11, weight="700", fill=RED, anchor="middle"),
        text(292, 163, "−dB Loss", size=10, fill=RED, anchor="middle", mono=True),
        f'  <line x1="368" y1="150" x2="394" y2="150" stroke="{RED}" stroke-width="2" marker-end="url(#e3k67-arr-red)"/>',

        f'  <rect x="398" y="124" width="142" height="52" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.6"/>',
        text(469, 146, "Tower Feedline", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(469, 163, "−dB Loss", size=10, fill=AMBER, anchor="middle", mono=True),
        f'  <line x1="540" y1="150" x2="566" y2="150" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k67-arr-amber)"/>',

        f'  <rect x="570" y="124" width="142" height="52" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(641, 146, "Tower Antenna", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(641, 163, "+dB Gain", size=10, fill=TEAL, anchor="middle", mono=True),
        f'  <line x1="712" y1="150" x2="738" y2="150" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k67-arr-teal)"/>',

        f'  <rect x="742" y="124" width="134" height="52" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        text(809, 146, "ERP Output", size=12, weight="700", fill=ACCENT, anchor="middle"),
        text(809, 163, "Radiated Watts", size=10, fill=INK, anchor="middle"),

        # Bottom dB ladder
        panel(24, 212, 872, 108, "2. Net dB Power Multiplier Ladder", "Worked example: 50 W TX − 4 dB − 3 dB + 6 dB = −1 dB net → 50 × 0.794 ≈ 39.7 W ERP"),
    ]

    stops = [
        (90, "−3 dB", "× 0.50", RED),
        (238, "−2 dB", "× 0.63", RED),
        (386, "−1 dB", "× 0.79", AMBER),
        (534, "0 dB", "× 1.00", INK),
        (682, "+1 dB", "× 1.26", TEAL),
        (830, "+3 dB", "× 2.00", TEAL),
    ]
    parts.append(f'  <line x1="90" y1="278" x2="830" y2="278" stroke="{GRID}" stroke-width="3"/>')
    for cx, db, mult, color in stops:
        parts.append(f'  <circle cx="{cx}" cy="278" r="6" fill="{SURFACE}" stroke="{color}" stroke-width="2.2"/>')
        parts.append(text(cx, 265, db, size=11, weight="700", fill=color, anchor="middle", mono=True))
        parts.append(text(cx, 300, mult, size=10.5, weight="600", fill=INK, anchor="middle", mono=True))

    return svg_doc(
        w, h,
        "Commercial Repeater ERP System Chain and dB Multiplier Ladder",
        "Signal flow chain from transmitter through duplexer loss, feedline loss, and antenna gain to ERP, with a net dB multiplier scale.",
        "\n".join(parts),
        marker_prefix="e3k67",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
