#!/usr/bin/env python3
"""Generate 5 V TTL Logic Thresholds & Logic Probe SVG for E3 KT 33."""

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

OUT = Path(__file__).resolve().parents[2] / "assets/diagrams/e3-kt33/ttl-voltage-thresholds.svg"


def build() -> str:
    W, H = 960, 460
    parts = [
        text(480, 30, "5 V TTL Logic Input Voltage Thresholds & Logic Probe", size=18, weight="700", fill=INK, anchor="middle"),
        text(480, 48, "Transistor-Transistor Logic (TTL): +5 V nominal supply, valid LOW/HIGH bands, indeterminate zone, and floating-HIGH behavior", size=12, fill=MUTED, anchor="middle"),
        panel(24, 66, 560, 370, "TTL Input Voltage Ranges (Nominal Vcc = +5.0 V)", "Thresholds referenced to ground (0.0 V)"),
        panel(608, 66, 328, 370, "Quick Diagnostics & Facts", "Logic probe + TTL rules"),
    ]

    # Voltage thermometer bar
    bx, by, bw = 118, 126, 130
    # 5.5 -> 2.0 (HIGH), 2.0 -> 0.8 (INDETERMINATE), 0.8 -> 0.0 (LOW)
    h_high = 160
    h_ind = 66
    h_low = 54
    parts.append(f'  <rect x="{bx}" y="{by}" width="{bw}" height="{h_high}" fill="{TEAL}" opacity="0.22" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(f'  <rect x="{bx}" y="{by+h_high}" width="{bw}" height="{h_ind}" fill="{AMBER}" opacity="0.25" stroke="{AMBER}" stroke-width="1.8"/>')
    parts.append(f'  <rect x="{bx}" y="{by+h_high+h_ind}" width="{bw}" height="{h_low}" fill="{ACCENT}" opacity="0.20" stroke="{ACCENT}" stroke-width="1.8"/>')

    # Voltage ticks on left
    ticks = [
        (by, "+5.0 V (Vcc)"),
        (by + h_high, "+2.0 V"),
        (by + h_high + h_ind, "+0.8 V"),
        (by + h_high + h_ind + h_low, "0.0 V (GND)"),
    ]
    for ty, lbl in ticks:
        parts.append(f'  <line x1="{bx-10}" y1="{ty}" x2="{bx}" y2="{ty}" stroke="{INK}" stroke-width="1.6"/>')
        parts.append(text(bx - 16, ty + 4, lbl, size=10.5, weight="700", fill=INK, anchor="end", mono=True))

    # Band text inside bar
    parts.append(text(bx + bw / 2, by + 76, "HIGH", size=14, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(bx + bw / 2, by + 94, 'Logic "1"', size=11.5, weight="600", fill=TEAL, anchor="middle"))
    parts.append(text(bx + bw / 2, by + h_high + 30, "INVALID", size=11.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(bx + bw / 2, by + h_high + 45, "Indeterminate", size=10, fill=AMBER, anchor="middle"))
    parts.append(text(bx + bw / 2, by + h_high + h_ind + 25, "LOW", size=13, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(bx + bw / 2, by + h_high + h_ind + 41, 'Logic "0"', size=11, weight="600", fill=ACCENT, anchor="middle"))

    # Annotations on right side of bar
    ax = 276
    parts.append(f'  <line x1="{bx+bw+2}" y1="{by+66}" x2="{ax-4}" y2="{by+66}" stroke="{TEAL}" stroke-width="1.8"/>')
    parts.append(text(ax, by + 58, "Valid TTL HIGH: 2.0 V to 5.0 V", size=12, weight="700", fill=TEAL))
    parts.append(text(ax, by + 76, "Open / floating TTL input defaults HIGH", size=10.5, fill=MUTED))
    parts.append(text(ax, by + 91, "(best practice: still tie unused pins)", size=10, fill=MUTED))

    parts.append(f'  <line x1="{bx+bw+2}" y1="{by+h_high+33}" x2="{ax-4}" y2="{by+h_high+33}" stroke="{AMBER}" stroke-width="1.8"/>')
    parts.append(text(ax, by + h_high + 28, "Forbidden Band: 0.8 V to 2.0 V", size=12, weight="700", fill=AMBER))
    parts.append(text(ax, by + h_high + 45, "Unpredictable output state — avoid!", size=10.5, fill=MUTED))

    parts.append(f'  <line x1="{bx+bw+2}" y1="{by+h_high+h_ind+27}" x2="{ax-4}" y2="{by+h_high+h_ind+27}" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(ax, by + h_high + h_ind + 22, "Valid TTL LOW: 0.0 V to 0.8 V", size=12, weight="700", fill=ACCENT))
    parts.append(text(ax, by + h_high + h_ind + 39, "Reliably interpreted as binary 0", size=10.5, fill=MUTED))

    # --- RIGHT PANEL: LOGIC PROBE + FACTS ---
    cards = [
        (124, "Logic Probe", "Handheld digital diagnostic tool that indicates HIGH, LOW, or PULSE states directly on IC pins.", TEAL),
        (216, "TTL Meaning", "Transistor-Transistor Logic — classic bipolar logic family powered by a regulated +5 V DC supply.", ACCENT),
        (308, "Floating Input Trap", "Disconnected TTL inputs naturally float HIGH (Logic 1), unlike CMOS which floats unpredictably.", RED),
    ]
    for cy, title, desc, col in cards:
        parts.append(f'  <rect x="628" y="{cy}" width="288" height="78" rx="7" fill="{BG}" stroke="{col}" stroke-width="1.5"/>')
        parts.append(text(642, cy + 23, title, size=12.5, weight="700", fill=col))
        # Wrap desc roughly at 40 chars
        words = desc.split()
        lines, cur = [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 40:
                lines.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        if cur:
            lines.append(cur)
        for i, ln in enumerate(lines):
            parts.append(text(642, cy + 43 + i * 15, ln, size=10.5, fill=INK))

    return svg_doc(
        W, H,
        "5 V TTL Logic Input Voltage Thresholds and Logic Probe",
        "Vertical TTL voltage band diagram showing LOW (0-0.8 V), indeterminate (0.8-2.0 V), and HIGH (2.0-5.0 V) plus logic probe summary.",
        "\n".join(parts),
        marker_prefix="e3k33",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
