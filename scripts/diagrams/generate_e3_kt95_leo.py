"""Generate SVG diagram for Element 3 Key Topic 95: LEO Satellites (Iridium & COSPAS-SARSAT)."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt95/leo-iridium-and-cospas-sarsat.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 410
    parts = [
        text(28, 34, "Low Earth Orbit (LEO) Satellite Systems", size=17, weight="700"),
        text(28, 54, "Iridium constellation specs vs. COSPAS-SARSAT 406 MHz Doppler locating (3-95P1–3-95P6)", size=11.5, fill=MUTED),
        # Left: Iridium
        panel(24, 72, 396, 314, "Iridium LEO Constellation (3-95P1–P4)", "Global pole-to-pole L-band voice & data"),
        # Satellite icon
        f'  <rect x="190" y="138" width="64" height="24" rx="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        f'  <rect x="150" y="143" width="36" height="14" rx="2" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.2"/>',
        f'  <rect x="258" y="143" width="36" height="14" rx="2" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.2"/>',
        text(222, 154, "IRIDIUM", size=9.5, weight="700", fill=ACCENT, anchor="middle"),
        # Spot beam fan
        f'  <polygon points="222,162 110,276 334,276" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        # Earth curve
        f'  <path d="M 60 288 Q 222 254 384 288" fill="none" stroke="{ACCENT}" stroke-width="2.5"/>',
        text(222, 238, "48 Spot Beams (3-95P3)", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(222, 316, "Altitude: 485 miles (3-95P1)", size=11.5, weight="700", fill=INK, anchor="middle"),
        text(222, 338, "Band: 1616–1626 MHz L-Band (3-95P2)", size=11, fill=ACCENT, anchor="middle", mono=True),
        text(222, 360, "Digital Voice & Data @ 2.4 kbps (3-95P4)", size=11, fill=MUTED, anchor="middle"),

        # Right: COSPAS-SARSAT
        panel(440, 72, 396, 314, "COSPAS-SARSAT 406 MHz Doppler (3-95P5, P6)", "Determines EPIRB position via Doppler frequency shift"),
        # Orbit path
        f'  <path d="M 476 170 Q 638 122 800 170" fill="none" stroke="{ACCENT}" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#e3k95-arr-accent)"/>',
        f'  <circle cx="516" cy="158" r="7" fill="{TEAL}"/>',
        text(516, 144, "t₁: Higher f", size=9.8, weight="700", fill=TEAL, anchor="middle"),
        f'  <circle cx="638" cy="146" r="7" fill="{ACCENT}"/>',
        text(638, 132, "t₂: 406 MHz", size=9.8, weight="700", fill=ACCENT, anchor="middle"),
        f'  <circle cx="760" cy="158" r="7" fill="{AMBER}"/>',
        text(760, 144, "t₃: Lower f", size=9.8, weight="700", fill=AMBER, anchor="middle"),
        # Signal rays from EPIRB
        f'  <line x1="638" y1="274" x2="520" y2="166" stroke="{TEAL}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        f'  <line x1="638" y1="274" x2="638" y2="155" stroke="{ACCENT}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        f'  <line x1="638" y1="274" x2="756" y2="166" stroke="{AMBER}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        # EPIRB box
        f'  <rect x="582" y="274" width="112" height="44" rx="6" fill="{SURFACE}" stroke="{RED}" stroke-width="1.8"/>',
        text(638, 294, "406 MHz EPIRB", size=11, weight="700", fill=RED, anchor="middle"),
        text(638, 309, "Distress Burst", size=9.8, fill=MUTED, anchor="middle"),
        text(638, 344, "Monitors 406 MHz EPIRBs (3-95P5)", size=11, weight="700", fill=INK, anchor="middle"),
        text(638, 364, "Position from Doppler shift across orbit (3-95P6)", size=10.5, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "LEO Satellite Systems: Iridium and COSPAS-SARSAT",
        "Comparison of Iridium LEO specs (485 mi, 1616-1626 MHz, 48 spot beams, 2.4 kbps) and COSPAS-SARSAT 406 MHz Doppler shift locating.",
        "\n".join(parts),
        marker_prefix="e3k95",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
