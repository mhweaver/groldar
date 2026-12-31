#!/usr/bin/env python3
"""Generate Microcontroller (MCU) Block Architecture SVG for E3 KT 39."""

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

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt39/mcu-block-architecture.svg"


def b(x: float, y: float, w: float, h: float, title: str, sub: str, col: str) -> str:
    return "\n".join([
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{SURFACE}" stroke="{col}" stroke-width="1.8"/>',
        text(x + w / 2, y + h / 2 - (4 if sub else -4), title, size=12, weight="700", fill=col, anchor="middle"),
        text(x + w / 2, y + h / 2 + 12, sub, size=9.8, fill=MUTED, anchor="middle") if sub else "",
    ])


def build() -> str:
    W, H = 960, 450
    parts = [
        text(480, 30, "Microcontroller (MCU) Internal Architecture", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "Clock timing, CPU/ALU, memory (RAM/ROM), data bus, I/O, DAC output, and watchdog timer inside a single package", size=12, fill=MUTED, anchor="middle"),
        # Outer dashed MCU package
        f'  <rect x="34" y="68" width="892" height="354" rx="12" fill="{BG}" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="7 5"/>',
        text(54, 92, "Microcontroller (MCU) Package", size=13, weight="700", fill=ACCENT),
    ]

    # Clock source top-left
    parts.append(b(64, 122, 162, 68, "Clock Oscillator", "Synchronizes all logic", AMBER))
    parts.append(f'  <line x1="226" y1="156" x2="278" y2="156" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k39-arr-amber)"/>')

    # CPU + ALU center-top
    parts.append(f'  <rect x="282" y="108" width="330" height="104" rx="8" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2.2"/>')
    parts.append(text(447, 130, "CPU Core (Central Processing Unit)", size=12.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(f'  <rect x="312" y="142" width="270" height="54" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(text(447, 165, "ALU — Arithmetical Logic Unit", size=12.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(447, 183, "Performs math (+, −) & logic (AND, OR, NOT)", size=10, fill=MUTED, anchor="middle"))

    # Watchdog Timer top-right
    parts.append(b(674, 122, 214, 68, "Watchdog Timer", "Auto-resets hung MCU", RED))
    parts.append(f'  <line x1="674" y1="156" x2="616" y2="156" stroke="{RED}" stroke-width="2" marker-end="url(#e3k39-arr-red)"/>')
    parts.append(text(645, 146, "Reset", size=9.5, weight="700", fill=RED, anchor="middle"))

    # Shared Data Bus bar
    parts.append(f'  <rect x="84" y="252" width="792" height="24" rx="5" fill="{ACCENT}" opacity="0.16" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(480, 268, "Internal Bidirectional Data Bus  (Moves bytes between CPU, Memory & I/O)", size=11, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(f'  <line x1="447" y1="212" x2="447" y2="250" stroke="{ACCENT}" stroke-width="2.4" marker-end="url(#e3k39-arr-accent)"/>')

    # Bottom row of peripherals
    blocks = [
        (64, "RAM", "Volatile data", ACCENT),
        (234, "ROM / Flash", "Stored firmware", TEAL),
        (404, "I/O Ports", "Input / Output pins", ACCENT),
        (574, "Timers / Serial", "Peripherals", AMBER),
        (744, "DAC Output", "Digital → Analog", TEAL),
    ]
    for bx, title, sub, col in blocks:
        parts.append(f'  <line x1="{bx+74}" y1="276" x2="{bx+74}" y2="310" stroke="{col}" stroke-width="2"/>')
        parts.append(b(bx, 312, 148, 72, title, sub, col))

    # Note at bottom
    parts.append(text(480, 408, "Typical radio roles: frequency synthesis control, LCD display driving, DSP setup, and fault-recovery watchdog resets", size=10.5, fill=MUTED, anchor="middle"))

    return svg_doc(
        W, H,
        "Microcontroller Internal Architecture",
        "Block diagram of a microcontroller showing clock, CPU/ALU, watchdog timer, internal data bus, RAM, ROM, I/O, timers, and DAC.",
        "\n".join(parts),
        marker_prefix="e3k39",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
