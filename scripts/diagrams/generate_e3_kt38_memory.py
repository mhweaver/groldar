#!/usr/bin/env python3
"""Generate Semiconductor Memory Matrix Architecture SVG for E3 KT 38."""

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

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt38/memory-matrix-architecture.svg"


def build() -> str:
    W, H = 960, 480
    parts = [
        text(480, 30, "Semiconductor Memory Matrix & Types", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "How 4 address pins and 4 data pins organize 64 memory cells, plus RAM vs. DRAM vs. ROM", size=12, fill=MUTED, anchor="middle"),
        panel(24, 66, 480, 390, "16 × 4 Memory Matrix = 64 Cells", "4-Pin Address Bus (2⁴ = 16 Words) × 4-Pin Data Bus (4 Bits)"),
        panel(528, 66, 408, 390, "Memory & System Terms", "Volatility, refresh, and firmware definitions"),
    ]

    # 16 rows x 4 columns grid
    gx, gy = 186, 128
    cw, rh = 56, 16
    for r in range(16):
        ry = gy + r * rh
        addr = f"{r:04b}"
        parts.append(text(gx - 10, ry + 11.5, addr, size=9, fill=MUTED, anchor="end", mono=True))
        for c in range(4):
            cx = gx + c * cw
            is_hi = r == 5
            fill_col = TEAL if is_hi else BG
            op = ' opacity="0.28"' if is_hi else ""
            parts.append(f'  <rect x="{cx}" y="{ry}" width="{cw}" height="{rh}" fill="{fill_col}"{op} stroke="{GRID}" stroke-width="0.9"/>')
            if is_hi:
                parts.append(text(cx + cw / 2, ry + 11.5, ["1","0","1","1"][c], size=9, weight="700", fill=TEAL, anchor="middle", mono=True))

    # Left address bus label
    parts.append(f'  <line x1="126" y1="{gy}" x2="126" y2="{gy+16*rh}" stroke="{ACCENT}" stroke-width="2.5"/>')
    parts.append(f'  <line x1="126" y1="{gy+5*rh+8}" x2="{gx-44}" y2="{gy+5*rh+8}" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k38-arr-teal)"/>')
    parts.append(text(78, gy + 118, "4-Pin", size=11.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(78, gy + 134, "Address", size=11.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(78, gy + 150, "Bus", size=11.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(78, gy + 170, "2⁴ = 16 rows", size=10, fill=MUTED, anchor="middle", mono=True))

    # Bottom data bus label
    for c in range(4):
        cx = gx + c * cw + cw / 2
        parts.append(f'  <line x1="{cx}" y1="{gy+16*rh}" x2="{cx}" y2="{gy+16*rh+14}" stroke="{AMBER}" stroke-width="1.8"/>')
        parts.append(text(cx, gy + 16 * rh + 26, f"D{3-c}", size=9.5, weight="700", fill=AMBER, anchor="middle", mono=True))
    parts.append(text(gx + 2 * cw, gy + 16 * rh + 42, "4-Pin Data Bus  (4 Bits per Word)", size=10.5, weight="700", fill=AMBER, anchor="middle"))

    # Calculation banner
    parts.append(f'  <rect x="44" y="408" width="440" height="32" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>')
    parts.append(text(264, 429, "2⁴ × 4  =  16 × 4  =  64 Individual Memory Cells", size=12, weight="700", fill=ACCENT, anchor="middle", mono=True))

    # Right panel cards
    cards = [
        (124, "RAM (Random Access Memory)", "Read/Write working memory. Volatile — loses all stored data when power is removed.", ACCENT),
        (206, "DRAM (Dynamic RAM)", "Stores bits as tiny capacitor charges; requires continuous periodic REFRESH cycles.", AMBER),
        (288, "ROM (Read-Only Memory)", "Non-volatile — retains stored firmware/data permanently even when power is OFF.", TEAL),
        (370, "Program & I/O", "Program = sequence of instructions; I/O = Input / Output data pathways.", RED),
    ]
    for cy, title, body, col in cards:
        parts.append(f'  <rect x="548" y="{cy}" width="368" height="68" rx="7" fill="{BG}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(text(564, cy + 23, title, size=12.5, weight="700", fill=col))
        # Wrap at ~50 chars
        words = body.split()
        lines, cur = [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 52:
                lines.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        if cur:
            lines.append(cur)
        for i, ln in enumerate(lines):
            parts.append(text(564, cy + 41 + i * 14, ln, size=10.5, fill=INK))

    return svg_doc(
        W, H,
        "Semiconductor Memory Matrix and Memory Types",
        "16x4 memory cell grid demonstrating 2^4 x 4 = 64 cells, alongside cards summarizing RAM, DRAM, ROM, Program, and I/O.",
        "\n".join(parts),
        marker_prefix="e3k38",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
