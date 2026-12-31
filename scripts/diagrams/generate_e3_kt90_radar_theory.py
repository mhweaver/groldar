"""Generate SVG diagram for Element 3 Key Topic 90: Marine RADAR Timing & RADAR Mile."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt90/radar-timing-and-radar-mile.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 410
    parts = [
        text(28, 34, "Marine SHF Pulse RADAR Timing & The RADAR Mile", size=17, weight="700"),
        text(28, 54, "12.346 µs round-trip mile, 0.05–1.0 µs pulse width, and 500–2,000 pps magnetron PRR (3-90O1–3-90O6)", size=11.5, fill=MUTED),
        panel(24, 72, 812, 188, "Pulse Train Timing Diagram", "PRR is the magnetron pulse rate (3-90O5); listening interval measures echo delay"),
        # Baseline
        f'  <line x1="60" y1="210" x2="800" y2="210" stroke="{INK}" stroke-width="1.6"/>',
        # Pulse 1
        f'  <path d="M 88 210 L 88 134 L 116 134 L 116 210" fill="{ACCENT}" fill-opacity="0.18" stroke="{ACCENT}" stroke-width="2.2"/>',
        # Echo blip at 62 us
        f'  <path d="M 358 210 L 358 176 L 374 176 L 374 210" fill="{TEAL}" fill-opacity="0.22" stroke="{TEAL}" stroke-width="2"/>',
        # Pulse 2
        f'  <path d="M 710 210 L 710 134 L 738 134 L 738 210" fill="{ACCENT}" fill-opacity="0.18" stroke="{ACCENT}" stroke-width="2.2"/>',
        # Pulse width bracket
        f'  <path d="M 88 220 L 88 228 L 116 228 L 116 220" fill="none" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(102, 244, "PW: 0.05–1.0 µs (3-90O3)", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        # PRR bracket
        f'  <line x1="102" y1="122" x2="724" y2="122" stroke="{AMBER}" stroke-width="1.6" marker-start="url(#e3k90-arr-amber)" marker-end="url(#e3k90-arr-amber)"/>',
        text(413, 114, "PRI = 1 / PRR   •   Normal PRR = 500–2,000 pps (3-90O1, O5)", size=11, weight="700", fill=AMBER, anchor="middle"),
        # Echo delay bracket
        f'  <line x1="102" y1="162" x2="366" y2="162" stroke="{TEAL}" stroke-width="1.6" marker-start="url(#e3k90-arr-teal)" marker-end="url(#e3k90-arr-teal)"/>',
        text(234, 155, "62 µs Echo Delay", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(366, 244, "62 ÷ 12.346 ≈ 5 NM (3-90O6)", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        text(724, 244, "Next TX Pulse", size=10.5, fill=MUTED, anchor="middle"),

        # Bottom strip: SHF + round trip
        panel(24, 276, 396, 110, "Shipboard RADAR Frequency Band (3-90O4)", "SHF — Super High Frequency (3–30 GHz)"),
        text(222, 342, "S-Band (~3 GHz)  •  X-Band (~9.4 GHz)", size=12.5, weight="700", fill=ACCENT, anchor="middle"),
        text(222, 364, "SHF provides compact dish/array & narrow beam", size=10.5, fill=MUTED, anchor="middle"),

        panel(440, 276, 396, 110, "The RADAR Mile (3-90O2)", "Round-trip travel time for 1 nautical mile"),
        f'  <line x1="478" y1="338" x2="796" y2="338" stroke="{RED}" stroke-width="1.8" marker-end="url(#e3k90-arr-red)"/>',
        f'  <line x1="796" y1="350" x2="478" y2="350" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e3k90-arr-teal)"/>',
        text(638, 330, "Out: 6.17 µs   +   Back: 6.17 µs", size=10.5, weight="600", fill=INK, anchor="middle"),
        text(638, 370, "Total = 12.346 µs per Nautical Mile", size=11.5, weight="700", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Marine SHF Pulse RADAR Timing",
        "Radar pulse train showing pulse width (0.05-1.0 µs), PRR (500-2,000 pps), 62 µs echo delay (~5 NM), SHF band, and 12.346 µs radar mile.",
        "\n".join(parts),
        marker_prefix="e3k90",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
