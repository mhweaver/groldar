#!/usr/bin/env python3
"""Generate Positive vs. Negative Logic Conventions SVG for E3 KT 35."""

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
    panel,
    svg_doc,
    text,
)

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt35/positive-vs-negative-logic.svg"


def build() -> str:
    W, H = 960, 420
    parts = [
        text(480, 30, "Positive Logic vs. Negative Logic & Truth Tables", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "How voltage levels map to binary 1 and 0 under each convention, and how a truth table summarizes gate behavior", size=12, fill=MUTED, anchor="middle"),
        panel(24, 66, 540, 330, "Voltage-to-Binary Mapping", "Same physical voltages (+5 V / 0 V), opposite logical meaning"),
        panel(588, 66, 348, 330, "Truth Table Definition", "Lists ALL possible input combinations & outputs"),
    ]

    # Positive Logic bar
    px = 96
    parts.append(text(px + 70, 134, "Positive Logic", size=13.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(f'  <rect x="{px}" y="150" width="140" height="82" rx="6" fill="{TEAL}" opacity="0.22" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(text(px + 70, 186, "HIGH (+5 V)", size=12, weight="700", fill=INK, anchor="middle", mono=True))
    parts.append(text(px + 70, 206, "= Logic 1 (TRUE)", size=11.5, weight="700", fill=TEAL, anchor="middle"))

    parts.append(f'  <rect x="{px}" y="256" width="140" height="82" rx="6" fill="{ACCENT}" opacity="0.16" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(px + 70, 292, "LOW (0 V)", size=12, weight="700", fill=INK, anchor="middle", mono=True))
    parts.append(text(px + 70, 312, "= Logic 0 (FALSE)", size=11.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(px + 70, 362, "More-positive voltage = 1", size=10.5, fill=MUTED, anchor="middle"))

    # Negative Logic bar
    nx = 336
    parts.append(text(nx + 70, 134, "Negative Logic", size=13.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(f'  <rect x="{nx}" y="150" width="140" height="82" rx="6" fill="{ACCENT}" opacity="0.16" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(nx + 70, 186, "HIGH (+5 V)", size=12, weight="700", fill=INK, anchor="middle", mono=True))
    parts.append(text(nx + 70, 206, "= Logic 0 (FALSE)", size=11.5, weight="700", fill=ACCENT, anchor="middle"))

    parts.append(f'  <rect x="{nx}" y="256" width="140" height="82" rx="6" fill="{AMBER}" opacity="0.22" stroke="{AMBER}" stroke-width="1.8"/>')
    parts.append(text(nx + 70, 292, "LOW (0 V)", size=12, weight="700", fill=INK, anchor="middle", mono=True))
    parts.append(text(nx + 70, 312, "= Logic 1 (TRUE)", size=11.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(nx + 70, 362, "More-negative voltage = 1", size=10.5, fill=MUTED, anchor="middle"))

    # Cross arrows
    parts.append(text(286, 248, "⇄", size=24, weight="700", fill=MUTED, anchor="middle"))

    # Right panel: Truth table example
    tx, ty = 636, 146
    tw = 252
    parts.append(f'  <rect x="{tx}" y="{ty}" width="{tw}" height="162" rx="6" fill="{BG}" stroke="{GRID}" stroke-width="1.4"/>')
    parts.append(text(tx + 54, ty + 24, "Input A", size=11, weight="700", fill=INK, anchor="middle"))
    parts.append(text(tx + 126, ty + 24, "Input B", size=11, weight="700", fill=INK, anchor="middle"))
    parts.append(text(tx + 206, ty + 24, "Output Y", size=11, weight="700", fill=TEAL, anchor="middle"))
    sample = [("LOW (0)", "LOW (0)", "LOW (0)"), ("LOW (0)", "HIGH (1)", "LOW (0)"), ("HIGH (1)", "LOW (0)", "LOW (0)"), ("HIGH (1)", "HIGH (1)", "HIGH (1)")]
    for i, (a, b, yv) in enumerate(sample):
        ry = ty + 54 + i * 30
        parts.append(f'  <line x1="{tx}" y1="{ry-20}" x2="{tx+tw}" y2="{ry-20}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(text(tx + 54, ry, a, size=10.5, fill=INK, anchor="middle", mono=True))
        parts.append(text(tx + 126, ry, b, size=10.5, fill=INK, anchor="middle", mono=True))
        parts.append(text(tx + 206, ry, yv, size=10.5, weight="700", fill=TEAL if "HIGH" in yv else MUTED, anchor="middle", mono=True))

    parts.append(text(762, 336, "2-input example (positive-logic AND)", size=10.5, fill=MUTED, anchor="middle"))
    parts.append(text(762, 356, "n inputs  →  2ⁿ rows total", size=11.5, weight="700", fill=ACCENT, anchor="middle", mono=True))

    return svg_doc(
        W, H,
        "Positive Logic vs. Negative Logic Conventions",
        "Comparison of positive logic (HIGH=1, LOW=0) and negative logic (LOW=1, HIGH=0) alongside a sample truth table.",
        "\n".join(parts),
        marker_prefix="e3k35",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
