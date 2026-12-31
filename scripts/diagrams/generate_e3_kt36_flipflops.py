#!/usr/bin/env python3
"""Generate Flip-Flop Divider & Register Timing SVG for E3 KT 36."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import (
    ACCENT,
    AMBER,
    BG,
    GRID,
    INK,
    MUTED,
    RED,
    SURFACE,
    TEAL,
    panel,
    svg_doc,
    text,
)

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt36/flipflop-divider-and-register.svg"


def square_wave(x0: float, y_mid: float, amp: float, cycles: int, total_w: float, stroke: str) -> str:
    step = total_w / (cycles * 2)
    d = [f"M {x0} {y_mid + amp}"]
    for i in range(cycles * 2):
        x1 = x0 + i * step
        x2 = x0 + (i + 1) * step
        y = y_mid - amp if i % 2 == 0 else y_mid + amp
        d.append(f"L {x1} {y} L {x2} {y}")
    return f'  <path d="{" ".join(d)}" fill="none" stroke="{stroke}" stroke-width="2.4"/>'


def build() -> str:
    W, H = 960, 470
    parts = [
        text(480, 30, "Flip-Flops: 1-Bit Storage, ÷4 Divider Timing & R-S vs. J-K", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "Bistable multivibrators store 1 bit (2 stable states), divide clock frequency by 2 per stage, and form shift registers", size=12, fill=MUTED, anchor="middle"),
        panel(24, 66, 912, 240, "Two Cascaded Flip-Flops = Divide-by-4 Counter", "Each stage toggles on the falling clock edge and halves the frequency"),
        panel(24, 322, 444, 126, "R-S Flip-Flop vs. J-K Flip-Flop", "Toggle behavior when both inputs are active"),
        panel(492, 322, 444, 126, "Core Bistable Facts", "Shift registers & binary storage"),
    ]

    # Top block chain
    parts.append(text(112, 138, "f_in (Clock)", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True))
    parts.append(f'  <line x1="158" y1="134" x2="210" y2="134" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k36-arr-accent)"/>')
    parts.append(f'  <rect x="214" y="114" width="124" height="40" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="2"/>')
    parts.append(text(276, 132, "FF1 (÷2)", size=12, weight="700", fill=INK, anchor="middle"))
    parts.append(text(276, 146, "1 Bit", size=9.5, fill=MUTED, anchor="middle"))

    parts.append(f'  <line x1="338" y1="134" x2="438" y2="134" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k36-arr-teal)"/>')
    parts.append(text(388, 126, "f_in / 2", size=10.5, weight="700", fill=TEAL, anchor="middle", mono=True))

    parts.append(f'  <rect x="442" y="114" width="124" height="40" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="2"/>')
    parts.append(text(504, 132, "FF2 (÷2)", size=12, weight="700", fill=INK, anchor="middle"))
    parts.append(text(504, 146, "1 Bit", size=9.5, fill=MUTED, anchor="middle"))

    parts.append(f'  <line x1="566" y1="134" x2="660" y2="134" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k36-arr-amber)"/>')
    parts.append(text(692, 138, "f_out = f_in / 4", size=11.5, weight="700", fill=AMBER, anchor="start", mono=True))

    # Aligned timing waveforms
    wx, ww = 190, 680
    # Grid guide lines
    for i in range(9):
        gx = wx + i * (ww / 8)
        parts.append(f'  <line x1="{gx}" y1="168" x2="{gx}" y2="294" stroke="{GRID}" stroke-width="1" stroke-dasharray="3 3"/>')

    parts.append(text(wx - 16, 190, "f_in (Clock)", size=11, weight="700", fill=ACCENT, anchor="end", mono=True))
    parts.append(square_wave(wx, 186, 14, 4, ww, ACCENT))

    parts.append(text(wx - 16, 234, "Q₁ (÷2)", size=11, weight="700", fill=TEAL, anchor="end", mono=True))
    parts.append(square_wave(wx, 230, 14, 2, ww, TEAL))

    parts.append(text(wx - 16, 278, "Q₂ (÷4)", size=11, weight="700", fill=AMBER, anchor="end", mono=True))
    parts.append(square_wave(wx, 274, 14, 1, ww, AMBER))

    # Bottom-left: R-S vs J-K
    parts.append(f'  <rect x="44" y="376" width="194" height="56" rx="6" fill="{BG}" stroke="{RED}" stroke-width="1.4"/>')
    parts.append(text(141, 397, "R-S Flip-Flop", size=12, weight="700", fill=RED, anchor="middle"))
    parts.append(text(141, 414, "S=1, R=1 is INVALID", size=10.5, fill=INK, anchor="middle"))
    parts.append(text(141, 426, "Does NOT toggle cleanly", size=9.5, fill=MUTED, anchor="middle"))

    parts.append(f'  <rect x="254" y="376" width="194" height="56" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>')
    parts.append(text(351, 397, "J-K Flip-Flop", size=12, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(351, 414, "J=1, K=1 → TOGGLE", size=10.5, fill=INK, anchor="middle"))
    parts.append(text(351, 426, "Ideal for binary counters", size=9.5, fill=MUTED, anchor="middle"))

    # Bottom-right: Core facts
    parts.append(text(512, 392, "•  2 stable states → stores exactly 1 binary bit (0 or 1)", size=11.5, fill=INK))
    parts.append(text(512, 412, "•  Chained flip-flops form a Shift Register or Counter", size=11.5, fill=INK))
    parts.append(text(512, 432, "•  n stages divide frequency by 2ⁿ  (2 stages → ÷4)", size=11.5, weight="700", fill=ACCENT))

    return svg_doc(
        W, H,
        "Flip-Flop Divide-by-4 Counter Timing and R-S vs. J-K",
        "Two cascaded flip-flops dividing a clock by 4 with aligned timing waveforms, plus comparison of R-S and J-K toggle rules.",
        "\n".join(parts),
        marker_prefix="e3k36",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
