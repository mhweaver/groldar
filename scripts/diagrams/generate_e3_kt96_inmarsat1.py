"""Generate SVG diagram for Element 3 Key Topic 96: INMARSAT GEO Ocean Regions."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt96/inmarsat-geo-ocean-regions.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 420
    parts = [
        text(28, 34, "INMARSAT Geostationary Constellation (22,177 mi)", size=17, weight="700"),
        text(28, 54, "Four classic ocean region longitudes, ~70°N–70°S coverage, antennas, and blockage (3-96P1–3-96P6)", size=11.5, fill=MUTED),
        # Top: Equatorial ring
        panel(24, 72, 812, 174, "Equatorial Geostationary Ring @ 22,177 Miles (3-96P1, P2, P5)", "Covers nearly all navigable waters (~70° N to ~70° S) — excludes extreme polar caps"),
        # Coverage band
        f'  <rect x="44" y="132" width="772" height="72" rx="6" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.2"/>',
        f'  <line x1="44" y1="168" x2="816" y2="168" stroke="{ACCENT}" stroke-width="1.5" stroke-dasharray="5,4"/>',
        text(62, 146, "70° N", size=9.5, weight="700", fill=MUTED),
        text(62, 198, "70° S", size=9.5, weight="700", fill=MUTED),
        text(798, 163, "0° Eq.", size=9.5, fill=MUTED, anchor="end"),
    ]
    sats = [
        (172, "AOR-W", "54° W", TEAL),
        (338, "AOR-E", "15.5° W", ACCENT),
        (524, "IOR", "64.5° E", AMBER),
        (706, "POR", "178° E", RED),
    ]
    for sx, name, lon, col in sats:
        parts.append(f'  <circle cx="{sx}" cy="168" r="22" fill="{SURFACE}" stroke="{col}" stroke-width="2"/>')
        parts.append(text(sx, 165, name, size=10.5, weight="700", fill=col, anchor="middle"))
        parts.append(text(sx, 179, lon, size=9.5, fill=INK, anchor="middle", mono=True))
    parts.append(text(430, 228, "Classic four INMARSAT satellite longitudes (3-96P5)  •  Altitude = 22,177 mi (3-96P1)", size=10.5, weight="600", fill=INK, anchor="middle"))

    # Bottom 3 cards
    cards = [
        ("INMARSAT-C Antenna", "3-96P3", TEAL, "Omnidirectional Dome", "Small masthead unit — no", "mechanical stabilization needed"),
        ("INMARSAT-B Voice", "3-96P4", ACCENT, "Digitized via CODECs", "Stabilized parabolic dish", "for high-efficiency digital voice"),
        ("Link Blockage", "3-96P6", RED, "ALL OF THESE Block:", "Ship mast shadow, below-", "horizon, or beyond radius"),
    ]
    cx = 24
    cw = 258
    for title, qid, col, l1, l2, l3 in cards:
        parts.append(f'  <rect x="{cx}" y="264" width="{cw}" height="132" rx="8" fill="{SURFACE}" stroke="{col}" stroke-width="1.6"/>')
        parts.append(text(cx + 16, 290, title, size=12.5, weight="700", fill=col))
        parts.append(text(cx + cw - 16, 290, qid, size=10, weight="600", fill=MUTED, anchor="end", mono=True))
        parts.append(text(cx + 16, 322, l1, size=12, weight="700", fill=INK))
        parts.append(text(cx + 16, 344, l2, size=10.8, fill=MUTED))
        parts.append(text(cx + 16, 362, l3, size=10.8, fill=MUTED))
        cx += cw + 19

    return svg_doc(
        w, h,
        "INMARSAT Geostationary Constellation",
        "Equatorial ring showing AOR-W (54W), AOR-E (15.5W), IOR (64.5E), and POR (178E) at 22,177 miles with 70N-70S coverage and terminal cards.",
        "\n".join(parts),
        marker_prefix="e3k96",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
