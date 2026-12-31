#!/usr/bin/env python3
"""Generate Standard Logic Gate Symbols & Truth Tables SVG for E3 KT 34."""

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
    svg_doc,
    text,
)

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt34/logic-gate-gallery.svg"


def gate_card(x: float, y: float, name: str, rule: str, kind: str, rows: list[tuple[str, str, str]], col: str) -> str:
    w, h = 294, 184
    p = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.4"/>',
        text(x + 14, y + 24, name, size=14, weight="700", fill=col),
        text(x + 14, y + 40, rule, size=10, weight="600", fill=MUTED),
    ]
    # Gate symbol origin
    gx, gy = x + 44, y + 86
    if kind == "AND":
        p.append(f'  <line x1="{gx-22}" y1="{gy-12}" x2="{gx}" y2="{gy-12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <line x1="{gx-22}" y1="{gy+12}" x2="{gx}" y2="{gy+12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <path d="M {gx} {gy-24} L {gx+24} {gy-24} A 24 24 0 0 1 {gx+24} {gy+24} L {gx} {gy+24} Z" fill="{BG}" stroke="{col}" stroke-width="2.2"/>')
        p.append(f'  <line x1="{gx+48}" y1="{gy}" x2="{gx+74}" y2="{gy}" stroke="{INK}" stroke-width="1.8"/>')
    elif kind == "NAND":
        p.append(f'  <line x1="{gx-22}" y1="{gy-12}" x2="{gx}" y2="{gy-12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <line x1="{gx-22}" y1="{gy+12}" x2="{gx}" y2="{gy+12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <path d="M {gx} {gy-24} L {gx+22} {gy-24} A 24 24 0 0 1 {gx+22} {gy+24} L {gx} {gy+24} Z" fill="{BG}" stroke="{col}" stroke-width="2.2"/>')
        p.append(f'  <circle cx="{gx+52}" cy="{gy}" r="5" fill="{SURFACE}" stroke="{col}" stroke-width="2"/>')
        p.append(f'  <line x1="{gx+57}" y1="{gy}" x2="{gx+74}" y2="{gy}" stroke="{INK}" stroke-width="1.8"/>')
    elif kind == "OR":
        p.append(f'  <line x1="{gx-22}" y1="{gy-12}" x2="{gx+6}" y2="{gy-12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <line x1="{gx-22}" y1="{gy+12}" x2="{gx+6}" y2="{gy+12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <path d="M {gx} {gy-24} Q {gx+14} {gy} {gx} {gy+24} Q {gx+32} {gy+24} {gx+48} {gy} Q {gx+32} {gy-24} {gx} {gy-24} Z" fill="{BG}" stroke="{col}" stroke-width="2.2"/>')
        p.append(f'  <line x1="{gx+48}" y1="{gy}" x2="{gx+74}" y2="{gy}" stroke="{INK}" stroke-width="1.8"/>')
    elif kind == "NOR":
        p.append(f'  <line x1="{gx-22}" y1="{gy-12}" x2="{gx+6}" y2="{gy-12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <line x1="{gx-22}" y1="{gy+12}" x2="{gx+6}" y2="{gy+12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <path d="M {gx} {gy-24} Q {gx+14} {gy} {gx} {gy+24} Q {gx+30} {gy+24} {gx+46} {gy} Q {gx+30} {gy-24} {gx} {gy-24} Z" fill="{BG}" stroke="{col}" stroke-width="2.2"/>')
        p.append(f'  <circle cx="{gx+52}" cy="{gy}" r="5" fill="{SURFACE}" stroke="{col}" stroke-width="2"/>')
        p.append(f'  <line x1="{gx+57}" y1="{gy}" x2="{gx+74}" y2="{gy}" stroke="{INK}" stroke-width="1.8"/>')
    elif kind == "NOT":
        p.append(f'  <line x1="{gx-22}" y1="{gy}" x2="{gx+4}" y2="{gy}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <polygon points="{gx+4},{gy-22} {gx+4},{gy+22} {gx+44},{gy}" fill="{BG}" stroke="{col}" stroke-width="2.2"/>')
        p.append(f'  <circle cx="{gx+50}" cy="{gy}" r="5" fill="{SURFACE}" stroke="{col}" stroke-width="2"/>')
        p.append(f'  <line x1="{gx+55}" y1="{gy}" x2="{gx+74}" y2="{gy}" stroke="{INK}" stroke-width="1.8"/>')
    elif kind == "XOR":
        p.append(f'  <line x1="{gx-22}" y1="{gy-12}" x2="{gx+2}" y2="{gy-12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <line x1="{gx-22}" y1="{gy+12}" x2="{gx+2}" y2="{gy+12}" stroke="{INK}" stroke-width="1.8"/>')
        p.append(f'  <path d="M {gx-6} {gy-24} Q {gx+8} {gy} {gx-6} {gy+24}" fill="none" stroke="{col}" stroke-width="2.2"/>')
        p.append(f'  <path d="M {gx+2} {gy-24} Q {gx+16} {gy} {gx+2} {gy+24} Q {gx+34} {gy+24} {gx+50} {gy} Q {gx+34} {gy-24} {gx+2} {gy-24} Z" fill="{BG}" stroke="{col}" stroke-width="2.2"/>')
        p.append(f'  <line x1="{gx+50}" y1="{gy}" x2="{gx+74}" y2="{gy}" stroke="{INK}" stroke-width="1.8"/>')

    # Input/Output labels
    if kind == "NOT":
        p.append(text(gx - 26, gy + 4, "A", size=9.5, weight="700", fill=MUTED, anchor="end", mono=True))
    else:
        p.append(text(gx - 26, gy - 8, "A", size=9.5, weight="700", fill=MUTED, anchor="end", mono=True))
        p.append(text(gx - 26, gy + 16, "B", size=9.5, weight="700", fill=MUTED, anchor="end", mono=True))
    p.append(text(gx + 78, gy + 4, "Y", size=9.5, weight="700", fill=MUTED, mono=True))

    # Mini truth table on right side of card
    tx, ty = x + 178, y + 60
    tw = 98
    p.append(f'  <rect x="{tx}" y="{ty}" width="{tw}" height="{20 + 20 * len(rows)}" rx="4" fill="{BG}" stroke="{GRID}" stroke-width="1"/>')
    if kind == "NOT":
        p.append(text(tx + 24, ty + 14, "A", size=9.5, weight="700", fill=INK, anchor="middle", mono=True))
        p.append(text(tx + 72, ty + 14, "Y", size=9.5, weight="700", fill=col, anchor="middle", mono=True))
        for i, (a, _, yv) in enumerate(rows):
            ry = ty + 34 + i * 20
            p.append(f'  <line x1="{tx}" y1="{ry-14}" x2="{tx+tw}" y2="{ry-14}" stroke="{GRID}" stroke-width="1"/>')
            p.append(text(tx + 24, ry, a, size=10, fill=INK, anchor="middle", mono=True))
            p.append(text(tx + 72, ry, yv, size=10, weight="700", fill=col if yv == "1" else MUTED, anchor="middle", mono=True))
    else:
        p.append(text(tx + 18, ty + 14, "A", size=9.5, weight="700", fill=INK, anchor="middle", mono=True))
        p.append(text(tx + 49, ty + 14, "B", size=9.5, weight="700", fill=INK, anchor="middle", mono=True))
        p.append(text(tx + 80, ty + 14, "Y", size=9.5, weight="700", fill=col, anchor="middle", mono=True))
        for i, (a, b, yv) in enumerate(rows):
            ry = ty + 34 + i * 20
            p.append(f'  <line x1="{tx}" y1="{ry-14}" x2="{tx+tw}" y2="{ry-14}" stroke="{GRID}" stroke-width="1"/>')
            p.append(text(tx + 18, ry, a, size=10, fill=INK, anchor="middle", mono=True))
            p.append(text(tx + 49, ry, b, size=10, fill=INK, anchor="middle", mono=True))
            p.append(text(tx + 80, ry, yv, size=10, weight="700", fill=col if yv == "1" else MUTED, anchor="middle", mono=True))

    return "\n".join(p)


def build() -> str:
    W, H = 960, 470
    parts = [
        text(480, 30, "Standard Logic Gate Symbols & Truth Tables", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "ANSI/IEEE symbols, inversion bubbles, one-line rules, and binary truth tables for the six core gates", size=12, fill=MUTED, anchor="middle"),
        gate_card(24, 68, "AND Gate", "Y = 1 ONLY if ALL inputs = 1", "AND", [("0","0","0"),("0","1","0"),("1","0","0"),("1","1","1")], ACCENT),
        gate_card(333, 68, "OR Gate", "Y = 1 if ANY input = 1", "OR", [("0","0","0"),("0","1","1"),("1","0","1"),("1","1","1")], TEAL),
        gate_card(642, 68, "NOT (Inverter)", "Y = opposite of input A", "NOT", [("0","","1"),("1","","0")], AMBER),
        gate_card(24, 268, "NAND Gate", "Y = 0 ONLY if ALL inputs = 1", "NAND", [("0","0","1"),("0","1","1"),("1","0","1"),("1","1","0")], RED),
        gate_card(333, 268, "NOR Gate", "Y = 1 ONLY if ALL inputs = 0", "NOR", [("0","0","1"),("0","1","0"),("1","0","0"),("1","1","0")], ACCENT),
        gate_card(642, 268, "XOR (Exclusive-OR)", "Y = 1 if inputs DIFFER", "XOR", [("0","0","0"),("0","1","1"),("1","0","1"),("1","1","0")], TEAL),
    ]
    return svg_doc(
        W, H,
        "Standard Logic Gate Symbols and Truth Tables",
        "Visual reference grid of AND, OR, NOT, NAND, NOR, and XOR logic gate symbols with compact truth tables.",
        "\n".join(parts),
        marker_prefix="e3k34",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
