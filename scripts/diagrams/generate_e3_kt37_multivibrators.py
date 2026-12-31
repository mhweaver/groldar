#!/usr/bin/env python3
"""Generate Three Multivibrator Families SVG for E3 KT 37."""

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
    SURFACE,
    TEAL,
    svg_doc,
    text,
)

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt37/three-multivibrators.svg"


def build() -> str:
    W, H = 960, 440
    parts = [
        text(480, 30, "The Three Multivibrator Families", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "Classified by the number of stable output states: Astable (0), Monostable (1), and Bistable (2)", size=12, fill=MUTED, anchor="middle"),
    ]

    rows = [
        (72, "Astable (Free-Running)", "0 Stable States  •  2 Unstable States",
         "No trigger needed • Continuous Square Wave", "Collector output of CE stage", AMBER),
        (194, "Monostable (One-Shot)", "1 Stable State",
         "1 trigger → 1 fixed-width pulse → returns LOW", "Pulse stretcher / timer", TEAL),
        (316, "Bistable (Flip-Flop)", "2 Stable States",
         "Toggles & latches on each input trigger", "1-bit memory / ÷2 divider", ACCENT),
    ]

    for y, title, states, desc, app, col in rows:
        parts.append(f'  <rect x="24" y="{y}" width="912" height="106" rx="8" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.4"/>')
        parts.append(f'  <rect x="24" y="{y}" width="8" height="106" rx="3" fill="{col}"/>')
        parts.append(text(48, y + 30, title, size=15, weight="700", fill=col))
        parts.append(text(48, y + 50, states, size=12, weight="700", fill=INK))
        parts.append(text(48, y + 70, desc, size=11, fill=MUTED))
        parts.append(text(48, y + 88, f"Use: {app}", size=10.5, weight="600", fill=col))

        # Waveform box
        wx, wy, ww, wh = 430, y + 18, 482, 70
        parts.append(f'  <rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="6" fill="{BG}" stroke="{GRID}" stroke-width="1.2"/>')

    # Astable continuous square wave
    y0 = 72 + 18 + 35
    parts.append(
        f'  <path d="M 450 {y0+18} L 450 {y0-18} L 502 {y0-18} L 502 {y0+18} L 554 {y0+18} L 554 {y0-18} '
        f'L 606 {y0-18} L 606 {y0+18} L 658 {y0+18} L 658 {y0-18} L 710 {y0-18} L 710 {y0+18} '
        f'L 762 {y0+18} L 762 {y0-18} L 814 {y0-18} L 814 {y0+18} L 866 {y0+18} L 866 {y0-18} L 892 {y0-18}" '
        f'fill="none" stroke="{AMBER}" stroke-width="2.6"/>'
    )
    parts.append(text(671, 72 + 14, "No trigger required (oscillates continuously)", size=10, fill=MUTED, anchor="middle"))

    # Monostable one-shot pulse
    y1 = 194 + 18 + 35
    parts.append(f'  <path d="M 450 {y1+18} L 550 {y1+18} L 550 {y1-18} L 650 {y1-18} L 650 {y1+18} L 892 {y1+18}" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    # Trigger spike
    parts.append(f'  <path d="M 550 {y1+30} L 550 {y1+19}" fill="none" stroke="{INK}" stroke-width="1.8" marker-end="url(#e3k37-arr-teal)"/>')
    parts.append(text(550, y1 + 32, "", size=9))
    parts.append(text(600, y1 - 22, "Fixed width T", size=9.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(770, y1 + 10, "Returns to stable LOW", size=10, fill=MUTED, anchor="middle"))

    # Bistable flip-flop
    y2 = 316 + 18 + 35
    parts.append(
        f'  <path d="M 450 {y2+18} L 540 {y2+18} L 540 {y2-18} L 720 {y2-18} L 720 {y2+18} L 892 {y2+18}" '
        f'fill="none" stroke="{ACCENT}" stroke-width="2.6"/>'
    )
    parts.append(text(540, y2 + 30, "Trigger 1", size=9.5, weight="700", fill=INK, anchor="middle"))
    parts.append(text(720, y2 + 30, "Trigger 2", size=9.5, weight="700", fill=INK, anchor="middle"))
    parts.append(text(630, y2 - 22, "Latched HIGH", size=9.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(808, y2 + 10, "Latched LOW", size=9.5, fill=MUTED, anchor="middle"))

    return svg_doc(
        W, H,
        "The Three Multivibrator Families",
        "Comparison of astable (0 stable states), monostable (1 stable state), and bistable (2 stable states) multivibrator waveforms.",
        "\n".join(parts),
        marker_prefix="e3k37",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
