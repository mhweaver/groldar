#!/usr/bin/env python3
"""Generate original technical SVG diagrams for Element 3, Key Topic 4: Resistance, Capacitance & Inductance.

Outputs:
  - assets/diagrams/e3-kt04/series-parallel-rlc.svg
  - assets/diagrams/e3-kt04/bypass-capacitor.svg
"""

from __future__ import annotations

import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import style as s  # noqa: E402


def _coil(x_start: float, y: float, loops: int = 4, loop_w: float = 18, loop_h: float = 18) -> str:
    d = [f"M {x_start} {y}"]
    x = x_start
    for _ in range(loops):
        d.append(f"C {x} {y - loop_h}, {x + loop_w} {y - loop_h}, {x + loop_w} {y}")
        x += loop_w
    return " ".join(d)


def build_series_parallel_svg() -> str:
    w, h = 760, 340
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "Combining Inductors in Series and Capacitors in Parallel",
            size=15,
            weight="700",
            fill=s.INK,
            anchor="middle",
        )
    )
    parts.append(
        s.text(
            w / 2,
            46,
            "Inductors in series add like resistors · Capacitors in parallel add like plate areas (3-4A1, 3-4A5)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Left panel: Inductors in Series
    parts.append(s.panel(20, 62, 352, 258, "Inductors in Series — Like Resistors", "No mutual magnetic coupling assumed"))

    # Schematic line with L1 & L2 coils between A and B
    cy = 166
    parts.append(f'  <line x1="60" y1="{cy}" x2="96" y2="{cy}" stroke="{s.INK}" stroke-width="2.2"/>')
    parts.append(f'  <path d="{_coil(96, cy, 4, 18, 22)}" fill="none" stroke="{s.ACCENT}" stroke-width="2.8" stroke-linecap="round"/>')
    parts.append(f'  <line x1="168" y1="{cy}" x2="216" y2="{cy}" stroke="{s.INK}" stroke-width="2.2"/>')
    parts.append(f'  <path d="{_coil(216, cy, 4, 18, 22)}" fill="none" stroke="{s.ACCENT}" stroke-width="2.8" stroke-linecap="round"/>')
    parts.append(f'  <line x1="288" y1="{cy}" x2="332" y2="{cy}" stroke="{s.INK}" stroke-width="2.2"/>')

    # Terminal dots A and B
    parts.append(f'  <circle cx="56" cy="{cy}" r="5" fill="{s.SURFACE}" stroke="{s.INK}" stroke-width="2"/>')
    parts.append(f'  <circle cx="336" cy="{cy}" r="5" fill="{s.SURFACE}" stroke="{s.INK}" stroke-width="2"/>')
    parts.append(s.text(56, cy + 20, "A", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
    parts.append(s.text(336, cy + 20, "B", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))

    parts.append(s.text(132, cy - 26, "L₁ = 10 µH", size=11.5, weight="700", fill=s.ACCENT, anchor="middle"))
    parts.append(s.text(252, cy - 26, "L₂ = 22 µH", size=11.5, weight="700", fill=s.ACCENT, anchor="middle"))

    # Formula & example card
    parts.append(f'  <rect x="44" y="206" width="304" height="94" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    parts.append(s.text(196, 232, "L_T = L₁ + L₂", size=16.5, weight="800", fill=s.ACCENT, anchor="middle", mono=True))
    parts.append(s.text(196, 256, "Example: 10 µH + 22 µH = 32 µH", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
    parts.append(s.text(196, 280, "More turns in series = larger total inductance", size=11.5, fill=s.MUTED, anchor="middle"))

    # Right panel: Capacitors in Parallel
    parts.append(s.panel(388, 62, 352, 258, "Capacitors in Parallel — Opposite of R", "Top plates tied together · Bottom plates tied together"))

    # Horizontal top/bottom bus rails
    top_y, bot_y = 128, 190
    parts.append(f'  <line x1="428" y1="{top_y}" x2="700" y2="{top_y}" stroke="{s.INK}" stroke-width="2.2"/>')
    parts.append(f'  <line x1="428" y1="{bot_y}" x2="700" y2="{bot_y}" stroke="{s.INK}" stroke-width="2.2"/>')

    caps = [(476, "C₁", "100 pF"), (564, "C₂", "100 pF"), (652, "C₃", "47 pF")]
    for cx, label, val in caps:
        parts.append(f'  <line x1="{cx}" y1="{top_y}" x2="{cx}" y2="153" stroke="{s.INK}" stroke-width="2"/>')
        parts.append(f'  <line x1="{cx}" y1="165" x2="{cx}" y2="{bot_y}" stroke="{s.INK}" stroke-width="2"/>')
        parts.append(f'  <line x1="{cx - 18}" y1="153" x2="{cx + 18}" y2="153" stroke="{s.TEAL}" stroke-width="3.2"/>')
        parts.append(f'  <line x1="{cx - 18}" y1="165" x2="{cx + 18}" y2="165" stroke="{s.TEAL}" stroke-width="3.2"/>')
        parts.append(f'  <circle cx="{cx}" cy="{top_y}" r="3.2" fill="{s.INK}"/>')
        parts.append(f'  <circle cx="{cx}" cy="{bot_y}" r="3.2" fill="{s.INK}"/>')
        parts.append(s.text(cx, top_y - 8, label, size=11.5, weight="700", fill=s.TEAL, anchor="middle"))
        parts.append(s.text(cx + 22, 163, val, size=10.5, fill=s.MUTED, mono=True))

    # Formula & example card
    parts.append(f'  <rect x="412" y="206" width="304" height="94" rx="7" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1.2"/>')
    parts.append(s.text(564, 232, "C_T = C₁ + C₂ + C₃", size=16.5, weight="800", fill=s.TEAL, anchor="middle", mono=True))
    parts.append(s.text(564, 256, "100 pF ∥ 100 pF ∥ 47 pF = 247 pF", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
    parts.append(s.text(564, 280, "More plate area in parallel = larger capacitance", size=11.5, fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Combining inductors in series and capacitors in parallel",
        "Left panel shows two inductors L1 and L2 in series summing to LT equals L1 plus L2. Right panel shows three capacitors C1, C2, and C3 in parallel summing to CT equals C1 plus C2 plus C3.",
        "\n".join(parts),
        marker_prefix="rlc",
    )


def build_bypass_capacitor_svg() -> str:
    w, h = 760, 340
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "Bypass Capacitor Shunting AC Signals to Ground",
            size=15,
            weight="700",
            fill=s.INK,
            anchor="middle",
        )
    )
    parts.append(
        s.text(
            w / 2,
            46,
            "Blocks steady DC (X_C = ∞) while giving AC/RF noise a low-impedance path to ground (3-4A4)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    parts.append(s.panel(20, 62, 720, 258, "DC Bias Rail / Emitter Node With Shunt Bypass Capacitor", "Separating AC ripple from steady DC"))

    # Main horizontal rail y=176
    ry = 176
    parts.append(f'  <line x1="68" y1="{ry}" x2="466" y2="{ry}" stroke="{s.INK}" stroke-width="2.4"/>')
    parts.append(f'  <line x1="556" y1="{ry}" x2="684" y2="{ry}" stroke="{s.INK}" stroke-width="2.4"/>')

    # Input label
    parts.append(s.text(68, ry - 44, "Input Node:", size=12, weight="700", fill=s.INK))
    parts.append(s.text(68, ry - 27, "DC + Unwanted AC", size=11.5, fill=s.MUTED))

    # Solid teal DC line running left -> right above wire
    parts.append(f'  <line x1="72" y1="{ry - 14}" x2="668" y2="{ry - 14}" stroke="{s.TEAL}" stroke-width="2.8" marker-end="url(#bp-arr-teal)"/>')
    parts.append(s.text(586, ry - 30, "DC Current (Blocked by C)", size=11.5, weight="700", fill=s.TEAL, anchor="middle"))
    parts.append(s.text(586, ry - 18 + 38, "X_C = ∞ at 0 Hz → stays on rail", size=11, fill=s.MUTED, anchor="middle"))

    # Wavy amber AC sine wave approaching node and diverting down through C_bypass to ground
    wave_pts = []
    for i in range(0, 60):
        x = 76 + i * 3.8
        y = ry + 18 + 8 * math.sin(i * 0.55)
        wave_pts.append(f"{x:.1f},{y:.1f}")
    # Bend downward at x=304
    for j in range(1, 22):
        y = ry + 18 + j * 4.2
        x = 304 + 7 * math.sin(j * 0.65)
        wave_pts.append(f"{x:.1f},{y:.1f}")
    parts.append(f'  <polyline points="{" ".join(wave_pts)}" fill="none" stroke="{s.AMBER}" stroke-width="2.4" marker-end="url(#bp-arr-amber)"/>')

    # Junction dot at x=336
    jx = 336
    parts.append(f'  <circle cx="{jx}" cy="{ry}" r="4.5" fill="{s.INK}"/>')

    # Vertical branch down through C_bypass to ground
    parts.append(f'  <line x1="{jx}" y1="{ry}" x2="{jx}" y2="220" stroke="{s.INK}" stroke-width="2.4"/>')
    parts.append(f'  <line x1="{jx - 22}" y1="220" x2="{jx + 22}" y2="220" stroke="{s.ACCENT}" stroke-width="3.6"/>')
    parts.append(f'  <line x1="{jx - 22}" y1="234" x2="{jx + 22}" y2="234" stroke="{s.ACCENT}" stroke-width="3.6"/>')
    parts.append(f'  <line x1="{jx}" y1="234" x2="{jx}" y2="274" stroke="{s.INK}" stroke-width="2.4"/>')

    # Ground symbol
    parts.append(f'  <line x1="{jx - 22}" y1="274" x2="{jx + 22}" y2="274" stroke="{s.INK}" stroke-width="2.6"/>')
    parts.append(f'  <line x1="{jx - 14}" y1="282" x2="{jx + 14}" y2="282" stroke="{s.INK}" stroke-width="2.2"/>')
    parts.append(f'  <line x1="{jx - 6}" y1="290" x2="{jx + 6}" y2="290" stroke="{s.INK}" stroke-width="1.8"/>')
    parts.append(s.text(jx, 308, "Ground", size=11.5, weight="700", fill=s.INK, anchor="middle"))

    # Annotations around C_bypass
    parts.append(s.text(jx + 32, 224, "C_bypass", size=12.5, weight="700", fill=s.ACCENT))
    parts.append(s.text(jx + 32, 240, "Low Impedance: X_C = 1 / (2πfC)", size=11, fill=s.MUTED, mono=True))
    parts.append(s.text(jx + 32, 256, "AC / RF shunted safely to ground", size=11.5, weight="700", fill=s.AMBER))
    parts.append(s.text(jx - 32, 228, "DC", size=11, weight="700", fill=s.TEAL, anchor="end"))
    parts.append(s.text(jx - 32, 242, "blocked", size=11, fill=s.TEAL, anchor="end"))

    # Series resistor R on right side of horizontal rail
    rx = 466
    res_d = f"M {rx} {ry} L {rx + 10} {ry - 12} L {rx + 24} {ry + 12} L {rx + 38} {ry - 12} L {rx + 52} {ry + 12} L {rx + 66} {ry - 12} L {rx + 80} {ry + 12} L {rx + 90} {ry}"
    parts.append(f'  <path d="{res_d}" fill="none" stroke="{s.INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    parts.append(s.text(rx + 45, ry + 32, "R (Bias / Load)", size=11.5, weight="700", fill=s.INK, anchor="middle"))
    parts.append(s.text(684, ry + 4, "DC out", size=11.5, weight="700", fill=s.TEAL, anchor="start"))

    return s.svg_doc(
        w,
        h,
        "Bypass capacitor shunting AC signals to ground while preserving DC bias",
        "Schematic of a circuit node carrying DC plus unwanted AC: DC passes horizontally through resistor R while AC diverts downward through C_bypass to ground because capacitive reactance is low for AC and infinite for DC.",
        "\n".join(parts),
        marker_prefix="bp",
    )


def main() -> int:
    out_dir = ROOT / "assets" / "diagrams" / "e3-kt04"
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        out_dir / "series-parallel-rlc.svg": build_series_parallel_svg(),
        out_dir / "bypass-capacitor.svg": build_bypass_capacitor_svg(),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"[OK] Wrote {path.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
