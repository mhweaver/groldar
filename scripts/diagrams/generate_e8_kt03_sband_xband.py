"""Generate SVG diagram for Element 8 Key Topic 3: S-Band vs. X-Band RADAR."""

from math import pi, sin
from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt03/sband-vs-xband-radar.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def sine_path(x0: float, x1: float, y0: float, amp: float, cycles: float) -> str:
    pts = []
    steps = 120
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * (x1 - x0)
        y = y0 - amp * sin(2 * pi * cycles * t)
        pts.append(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}")
    return " ".join(pts)


def build() -> str:
    w, h = 880, 420
    parts = [
        text(28, 34, "Marine SHF RADAR Bands: S-Band vs. X-Band", size=17, weight="700"),
        text(28, 54, "SHF band (3–30 GHz), wavelength λ(cm) = 30 / f(GHz), and weather penetration vs. resolution (8-3A1–8-3A6)", size=11.5, fill=MUTED),

        # Top spectrum ruler
        panel(24, 72, 832, 84, "SHF Spectrum (3–30 GHz) — 8-3A1", "Shipboard marine radars operate in S-Band and X-Band"),
        f'  <rect x="64" y="122" width="752" height="16" rx="4" fill="{GRID}"/>',
        f'  <rect x="64" y="118" width="192.5" height="24" rx="5" fill="{TEAL}" fill-opacity="0.24" stroke="{TEAL}" stroke-width="1.6"/>',
        text(160.2, 134, "S-Band: 2–4 GHz (8-3A3)", size=10.2, weight="700", fill=TEAL, anchor="middle"),
        f'  <line x1="176.6" y1="115" x2="176.6" y2="144" stroke="{INK}" stroke-width="1.4" stroke-dasharray="3,2"/>',
        f'  <rect x="449" y="118" width="112.6" height="24" rx="5" fill="{ACCENT}" fill-opacity="0.24" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(505.3, 134, "X-Band (8-3A6)", size=10.0, weight="700", fill=ACCENT, anchor="middle"),
        text(64, 151, "2 GHz", size=9.5, fill=MUTED),
        text(176.6, 151, "3 GHz (SHF start)", size=9.5, fill=MUTED, anchor="middle"),
        text(256.5, 151, "4 GHz", size=9.5, fill=MUTED, anchor="start"),
        text(505.3, 151, "8–12 GHz", size=9.5, fill=MUTED, anchor="middle"),
        text(816, 151, "30 GHz", size=9.5, fill=MUTED, anchor="end"),

        # S-band card
        panel(24, 172, 404, 156, "S-Band (2–4 GHz  •  ~10 cm @ 3 GHz)", "Longer wavelength passes cleanly through rain (8-3A4, 8-3A5)"),
        f'  <rect x="200" y="220" width="90" height="58" rx="18" fill="{GRID}" fill-opacity="0.55" stroke="{MUTED}" stroke-dasharray="4,3"/>',
        text(245, 253, "Rain", size=10.5, weight="600", fill=MUTED, anchor="middle"),
        f'  <path d="{sine_path(46, 402, 249, 18, 4.0)}" fill="none" stroke="{TEAL}" stroke-width="2.5"/>',
        text(226, 300, "Major Advantage: Less Affected by Weather (8-3A5)", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(226, 316, "λ = 30 / 3 GHz = 10 cm", size=10, fill=MUTED, anchor="middle", mono=True),

        # X-band card
        panel(452, 172, 404, 156, "X-Band (8–12 GHz  •  ~3 cm @ 9.4 GHz)", "Sharper bearing resolution; triggers 9 GHz SART (8-3A6)"),
        f'  <rect x="628" y="220" width="90" height="58" rx="18" fill="{GRID}" fill-opacity="0.55" stroke="{MUTED}" stroke-dasharray="4,3"/>',
        text(673, 253, "Rain", size=10.5, weight="600", fill=MUTED, anchor="middle"),
        f'  <path d="{sine_path(474, 830, 249, 16, 11.5)}" fill="none" stroke="{ACCENT}" stroke-width="2.2"/>',
        text(654, 300, "Better Target Resolution & Small-Target Detail", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(654, 316, "More rain clutter • λ ≈ 3 cm @ 9.4 GHz", size=10, fill=MUTED, anchor="middle", mono=True),

        # Bottom banner
        panel(24, 344, 832, 56, "", ""),
        text(440, 370, "Why Microwave Frequencies?  →  Stronger Target Echoes (8-3A2)", size=13, weight="700", fill=AMBER, anchor="middle"),
        text(440, 389, "Shortcut:  λ(cm) = 30 ÷ f(GHz)   •   Higher frequency = shorter λ = smaller antenna for same beamwidth", size=10.5, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Marine SHF RADAR Bands: S-Band vs. X-Band",
        "Spectrum chart comparing S-Band (2-4 GHz, 10 cm, weather penetration) and X-Band (8-12 GHz, ~3 cm, high resolution) in the SHF band.",
        "\n".join(parts),
        marker_prefix="e8k03",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
