"""Generate SVG diagram for Element 3 Key Topic 70: ILS Localizer, Glideslope & Markers."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt70" / "ils-localizer-glideslope-markers.svg"


def build() -> str:
    w, h = 920, 420
    parts = [
        text(24, 34, "Instrument Landing System (ILS): Localizer, Glideslope & Markers", size=17, weight="700"),
        text(24, 54, "90/150 Hz localizer centerline, UHF glideslope folded dipole, and 75 MHz marker beacons (3-70K1–3-70K6).", size=12, fill=MUTED),

        # Top half: Localizer top-down view
        panel(24, 72, 872, 152, "1. Top-Down Localizer View — 108.10–111.95 MHz (3-70K1, K3, K5, K6)", "Equal 90 Hz and 150 Hz modulation defines the runway centerline (left/right deviation)"),
        # Runway
        f'  <rect x="650" y="138" width="160" height="32" rx="2" fill="{GRID}" stroke="{INK}" stroke-width="1.4"/>',
        f'  <line x1="658" y1="154" x2="802" y2="154" stroke="{SURFACE}" stroke-width="2" stroke-dasharray="10,7"/>',
        text(730, 188, "Runway", size=10.5, weight="700", fill=INK, anchor="middle"),
        # Localizer array
        f'  <line x1="824" y1="132" x2="824" y2="176" stroke="{ACCENT}" stroke-width="3.5"/>',
        text(854, 150, "LOC", size=10, weight="700", fill=ACCENT, anchor="middle"),
        text(854, 163, "Array", size=9.5, fill=MUTED, anchor="middle"),
        # Overlapping teardrop lobes
        f'  <ellipse cx="420" cy="134" rx="220" ry="26" fill="{ACCENT}" fill-opacity="0.16" stroke="{ACCENT}" stroke-width="1.8"/>',
        f'  <ellipse cx="420" cy="174" rx="220" ry="26" fill="{TEAL}" fill-opacity="0.16" stroke="{TEAL}" stroke-width="1.8"/>',
        # Centerline
        f'  <line x1="120" y1="154" x2="650" y2="154" stroke="{AMBER}" stroke-width="2" stroke-dasharray="8,5"/>',
        text(330, 132, "90 Hz AM Lobe (Left of Course)", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(330, 182, "150 Hz AM Lobe (Right of Course)", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(165, 148, "90 Hz = 150 Hz", size=9.8, weight="700", fill=AMBER, anchor="middle"),
        text(165, 169, "On Centerline", size=9.4, fill=MUTED, anchor="middle"),

        # Bottom half: Glideslope & Markers
        panel(24, 240, 872, 160, "2. Side Approach Profile — Glideslope & 75 MHz Marker Beacons (3-70K2, K4)", "Aircraft uses a folded dipole antenna for UHF glideslope (329.15–335.00 MHz)"),
        # Ground line
        f'  <line x1="56" y1="366" x2="864" y2="366" stroke="{INK}" stroke-width="2"/>',
        # 3-degree glideslope line
        f'  <line x1="120" y1="296" x2="720" y2="366" stroke="{ACCENT}" stroke-width="2.5" marker-end="url(#e3k70-arr-accent)"/>',
        text(380, 314, "3° Glideslope Beam (329.15–335.00 MHz | Folded Dipole)", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        # Runway marker
        f'  <rect x="700" y="362" width="120" height="8" fill="{INK}"/>',
        text(760, 386, "Touchdown Zone", size=9.8, fill=MUTED, anchor="middle"),

        # Three 75 MHz marker beacon fan beams
        # Outer Marker
        f'  <polygon points="180,366 154,288 206,288" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(180, 383, "Outer (Blue)", size=9.8, weight="700", fill=ACCENT, anchor="middle"),
        text(180, 395, "75 MHz / 400 Hz", size=9.2, fill=MUTED, anchor="middle", mono=True),
        # Middle Marker
        f'  <polygon points="390,366 364,296 416,296" fill="{AMBER}" fill-opacity="0.16" stroke="{AMBER}" stroke-width="1.3"/>',
        text(390, 383, "Middle (Amber)", size=9.8, weight="700", fill=AMBER, anchor="middle"),
        text(390, 395, "75 MHz / 1300 Hz", size=9.2, fill=MUTED, anchor="middle", mono=True),
        # Inner Marker
        f'  <polygon points="600,366 574,312 626,312" fill="{TEAL}" fill-opacity="0.16" stroke="{TEAL}" stroke-width="1.3"/>',
        text(600, 383, "Inner (White)", size=9.8, weight="700", fill=TEAL, anchor="middle"),
        text(600, 395, "75 MHz / 3000 Hz", size=9.2, fill=MUTED, anchor="middle", mono=True),
    ]
    return svg_doc(
        w, h,
        "Instrument Landing System Localizer, Glideslope and Marker Beacons",
        "Top-down view of the 90/150 Hz ILS localizer lobes and side profile of the UHF glideslope beam and three 75 MHz marker beacons.",
        "\n".join(parts),
        marker_prefix="e3k70",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
