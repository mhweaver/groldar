#!/usr/bin/env python3
"""Generate original technical SVG diagrams for Element 3, Key Topic 8: Conduction.

Outputs:
  - assets/diagrams/e3-kt08/wire-area-and-conductivity.svg
  - assets/diagrams/e3-kt08/max-power-transfer.svg
"""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import style as s  # noqa: E402


def build_wire_area_conductivity_svg() -> str:
    w, h = 760, 340
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "Conductor Cross-Sectional Area vs. Resistance & Metal Conductivity",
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
            "Halving area doubles resistance (R = ρL/A) · Descending conductivity ranking (3-8A3, 3-8A4)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Left panel: Cross-Sectional Area vs. Resistance
    parts.append(s.panel(20, 62, 352, 258, "Cross-Sectional Area vs. Resistance", "Equal length (L) · Same copper resistivity (ρ)"))

    # Length bracket at top
    parts.append(f'  <line x1="68" y1="126" x2="226" y2="126" stroke="{s.MUTED}" stroke-width="1.3"/>')
    parts.append(f'  <line x1="68" y1="121" x2="68" y2="131" stroke="{s.MUTED}" stroke-width="1.3"/>')
    parts.append(f'  <line x1="226" y1="121" x2="226" y2="131" stroke="{s.MUTED}" stroke-width="1.3"/>')
    parts.append(s.text(147, 121, "Equal Length (L)", size=10.5, weight="600", fill=s.MUTED, anchor="middle"))

    # Top cylinder: Area = A -> R
    parts.append(f'  <rect x="68" y="138" width="158" height="44" rx="4" fill="{s.AMBER}" opacity="0.22" stroke="{s.AMBER}" stroke-width="1.8"/>')
    parts.append(f'  <ellipse cx="68" cy="160" rx="11" ry="22" fill="{s.AMBER}" opacity="0.38" stroke="{s.AMBER}" stroke-width="1.8"/>')
    parts.append(f'  <ellipse cx="226" cy="160" rx="11" ry="22" fill="{s.AMBER}" opacity="0.28" stroke="{s.AMBER}" stroke-width="1.8"/>')
    parts.append(s.text(147, 164, "Area = A", size=12, weight="700", fill=s.INK, anchor="middle", mono=True))
    parts.append(s.text(250, 157, "Resistance", size=11, fill=s.MUTED))
    parts.append(s.text(250, 173, "= R", size=13, weight="800", fill=s.TEAL, mono=True))

    # Bottom cylinder: Area = A/2 -> 2R
    parts.append(f'  <rect x="68" y="216" width="158" height="22" rx="3" fill="{s.AMBER}" opacity="0.22" stroke="{s.RED}" stroke-width="1.8"/>')
    parts.append(f'  <ellipse cx="68" cy="227" rx="8" ry="11" fill="{s.AMBER}" opacity="0.38" stroke="{s.RED}" stroke-width="1.8"/>')
    parts.append(f'  <ellipse cx="226" cy="227" rx="8" ry="11" fill="{s.AMBER}" opacity="0.28" stroke="{s.RED}" stroke-width="1.8"/>')
    parts.append(s.text(147, 231, "Area = A / 2", size=11.2, weight="700", fill=s.INK, anchor="middle", mono=True))
    parts.append(s.text(250, 223, "Resistance", size=11, fill=s.MUTED))
    parts.append(s.text(250, 239, '= 2R ("Doubled")', size=12, weight="800", fill=s.RED, mono=True))

    # Formula badge
    parts.append(f'  <rect x="44" y="262" width="304" height="40" rx="6" fill="{s.BG}" stroke="{s.GRID}" stroke-width="1"/>')
    parts.append(s.text(196, 286, "R = ρ · L / A   (half area → 2× R)", size=12.5, weight="700", fill=s.INK, anchor="middle", mono=True))

    # Right panel: Descending Conductivity Bar Chart
    parts.append(s.panel(388, 62, 352, 258, "Descending Conductivity (Best → Worst)", "Relative conductivity (% IACS, copper = 100%)"))

    metals = [
        ("Silver", 106, s.TEAL, "Best Conductor"),
        ("Copper", 100, s.ACCENT, ""),
        ("Aluminum", 61, s.ACCENT, ""),
        ("Iron", 17, s.AMBER, ""),
        ("Lead", 8, s.RED, "Poorest in Group"),
    ]
    bx = 478
    max_bw = 186
    for i, (name, pct, color, note) in enumerate(metals):
        by = 124 + i * 36
        bw = max(12.0, (pct / 106.0) * max_bw)
        parts.append(s.text(bx - 10, by + 16, name, size=11.8, weight="700", fill=s.INK, anchor="end"))
        parts.append(f'  <rect x="{bx}" y="{by + 3}" width="{bw:.1f}" height="18" rx="3" fill="{color}"/>')
        parts.append(s.text(bx + bw + 8, by + 16, f"{pct}%", size=11, weight="700", fill=color, mono=True))
        if note:
            parts.append(s.text(bx + bw + 44, by + 16, note, size=9.8, fill=s.MUTED))

    parts.append(s.text(564, 306, "Order: Silver > Copper > Aluminum > Iron > Lead", size=10.8, weight="600", fill=s.MUTED, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Conductor cross-sectional area versus resistance and metal conductivity ranking",
        "Left panel compares two equal-length copper wires showing that halving cross-sectional area from A to A over 2 doubles resistance from R to 2R. Right panel ranks silver 106 percent, copper 100 percent, aluminum 61 percent, iron 17 percent, and lead 8 percent IACS.",
        "\n".join(parts),
        marker_prefix="wc",
    )


def build_max_power_transfer_svg() -> str:
    w, h = 760, 350
    parts: list[str] = []

    parts.append(
        s.text(
            w / 2,
            26,
            "Maximum Power Transfer Curve (Load Impedance vs. Source Impedance)",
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
            "Load power peaks sharply when Z_L equals fixed internal source impedance Z_S (3-8A6)",
            size=11.5,
            fill=s.MUTED,
            anchor="middle",
        )
    )

    # Left panel (~35% width): Thévenin Equivalent Circuit
    parts.append(s.panel(20, 62, 248, 268, "Source & Load Model", "Thévenin equivalent (Z_S = 50 Ω)"))

    # Circuit loop
    parts.append(f'  <polyline points="68,194 68,144 102,144" fill="none" stroke="{s.INK}" stroke-width="2.2"/>')
    # Source circle E
    parts.append(f'  <circle cx="68" cy="214" r="20" fill="{s.BG}" stroke="{s.ACCENT}" stroke-width="2"/>')
    parts.append(s.text(68, 210, "+", size=12, weight="800", fill=s.RED, anchor="middle", mono=True))
    parts.append(s.text(68, 224, "E", size=12, weight="800", fill=s.ACCENT, anchor="middle", mono=True))
    parts.append(f'  <polyline points="68,234 68,274 214,274 214,244" fill="none" stroke="{s.INK}" stroke-width="2.2"/>')

    # Z_S zigzag resistor on top
    zx = 102
    zs_d = f"M {zx} 144 L {zx + 8} 135 L {zx + 18} 153 L {zx + 28} 135 L {zx + 38} 153 L {zx + 48} 135 L {zx + 58} 153 L {zx + 66} 144"
    parts.append(f'  <path d="{zs_d}" fill="none" stroke="{s.INK}" stroke-width="2.2" stroke-linejoin="round"/>')
    parts.append(s.text(zx + 33, 128, "Z_S = 50 Ω", size=11, weight="700", fill=s.INK, anchor="middle", mono=True))
    parts.append(f'  <polyline points="{zx + 66},144 214,144 214,178" fill="none" stroke="{s.INK}" stroke-width="2.2"/>')

    # Variable load Z_L resistor box on right
    parts.append(f'  <rect x="202" y="178" width="24" height="66" rx="3" fill="{s.BG}" stroke="{s.TEAL}" stroke-width="2"/>')
    # Variable diagonal arrow across Z_L
    parts.append(f'  <line x1="192" y1="234" x2="238" y2="188" stroke="{s.TEAL}" stroke-width="2" marker-end="url(#mp-arr-teal)"/>')
    parts.append(s.text(188, 214, "Z_L", size=12, weight="700", fill=s.TEAL, anchor="end", mono=True))
    parts.append(s.text(144, 304, "Fixed internal Z_S · Variable load Z_L", size=10.5, fill=s.MUTED, anchor="middle"))
    parts.append(s.text(144, 318, "Matched: P_max at Z_L = Z_S", size=10.5, weight="700", fill=s.TEAL, anchor="middle"))

    # Right panel (~65% width): Power vs. Load Resistance Curve
    parts.append(s.panel(284, 62, 456, 268, "Load Power (P_L) vs. Load Resistance (R_L)", "Normalized to peak power = 100% at R_L = Z_S = 50 Ω"))

    x0, x1 = 338, 706
    y_bot, y_top = 278, 134
    plot_w = x1 - x0
    plot_h = y_bot - y_top
    z_s = 50.0
    r_max = 250.0

    # Axes
    parts.append(f'  <line x1="{x0}" y1="{y_bot}" x2="{x1 + 8}" y2="{y_bot}" stroke="{s.INK}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="{x0}" y1="{y_bot}" x2="{x0}" y2="{y_top - 10}" stroke="{s.INK}" stroke-width="1.6"/>')

    # Grid ticks on X axis
    for r_val in (0, 50, 100, 150, 200, 250):
        tx = x0 + (r_val / r_max) * plot_w
        parts.append(f'  <line x1="{tx:.1f}" y1="{y_bot}" x2="{tx:.1f}" y2="{y_bot + 5}" stroke="{s.INK}" stroke-width="1.2"/>')
        parts.append(s.text(tx, y_bot + 18, f"{r_val} Ω", size=10.2, weight="700" if r_val == 50 else "400", fill=s.TEAL if r_val == 50 else s.MUTED, anchor="middle", mono=True))

    # Y-axis labels
    parts.append(s.text(x0 - 8, y_top + 4, "100%", size=10, weight="700", fill=s.ACCENT, anchor="end", mono=True))
    parts.append(s.text(x0 - 8, y_bot + 4, "0", size=10, fill=s.MUTED, anchor="end", mono=True))
    parts.append(s.text(x0 - 12, (y_top + y_bot) / 2, "P_L", size=11, weight="700", fill=s.INK, anchor="end", mono=True))

    # Smooth curve P_norm = 4 * R_L * Z_S / (Z_S + R_L)^2
    pts = []
    for i in range(0, 126):
        rl = (i / 125.0) * r_max
        p_norm = (4.0 * rl * z_s) / ((z_s + rl) ** 2)
        px = x0 + (rl / r_max) * plot_w
        py = y_bot - p_norm * plot_h
        pts.append(f"{px:.1f},{py:.1f}")
    parts.append(f'  <polyline points="{" ".join(pts)}" fill="none" stroke="{s.ACCENT}" stroke-width="3.2" stroke-linejoin="round"/>')

    # Peak marker & drop line at R_L = 50 Ω
    x_peak = x0 + (50.0 / r_max) * plot_w
    parts.append(f'  <line x1="{x_peak:.1f}" y1="{y_top}" x2="{x_peak:.1f}" y2="{y_bot}" stroke="{s.TEAL}" stroke-width="1.8" stroke-dasharray="5 4"/>')
    parts.append(f'  <circle cx="{x_peak:.1f}" cy="{y_top}" r="6" fill="{s.ACCENT}" stroke="{s.SURFACE}" stroke-width="2"/>')
    parts.append(s.text(x_peak + 12, y_top + 4, "Peak Power at Z_L = Z_S (50 Ω)", size=11.5, weight="700", fill=s.ACCENT))

    # Region labels
    parts.append(s.text(x0 + 18, y_bot - 12, "Too Low", size=9.8, weight="600", fill=s.RED))
    parts.append(s.text(x0 + 18, y_bot - 2, "(Shorted)", size=9.5, fill=s.MUTED))
    parts.append(s.text(x1 - 12, y_bot - 102, "Too High (Open)", size=10, weight="600", fill=s.MUTED, anchor="end"))

    # Bottom matched label
    parts.append(s.text((x0 + x1) / 2, 316, "Matched Condition: Z_Load = Z_Source (Maximum Power Transfer)", size=11, weight="700", fill=s.TEAL, anchor="middle"))

    return s.svg_doc(
        w,
        h,
        "Maximum power transfer curve comparing load impedance to source impedance",
        "Left panel shows a Thevenin equivalent source E with fixed 50 ohm internal impedance Z_S feeding variable load Z_L. Right panel plots normalized load power from 0 to 250 ohms, peaking sharply at 100 percent when load impedance equals source impedance at 50 ohms.",
        "\n".join(parts),
        marker_prefix="mp",
    )


def main() -> int:
    out_dir = ROOT / "assets" / "diagrams" / "e3-kt08"
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        out_dir / "wire-area-and-conductivity.svg": build_wire_area_conductivity_svg(),
        out_dir / "max-power-transfer.svg": build_max_power_transfer_svg(),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"[OK] Wrote {path.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
