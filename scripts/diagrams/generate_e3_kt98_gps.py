"""Generate SVG diagram for Element 3 Key Topic 98: GPS Constellation & DGPS."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt98/gps-constellation-and-dgps.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 420
    parts = [
        text(28, 34, "GPS Medium Earth Orbit Architecture & DGPS", size=17, weight="700"),
        text(28, 54, "24 satellites, 6 planes @ 55°, 12,554 mi, L1/L2 frequencies, 4-sat fix, and DGPS (3-98P1–3-98P6)", size=11.5, fill=MUTED),
        # Left: Space Segment
        panel(24, 72, 396, 322, "GPS Space Segment (3-98P1–P4)", "Medium Earth Orbit (MEO) constellation"),
        # 6 inclined ellipses around Earth
        f'  <ellipse cx="222" cy="212" rx="112" ry="38" fill="none" stroke="{ACCENT}" stroke-width="1.3" transform="rotate(-55 222 212)"/>',
        f'  <ellipse cx="222" cy="212" rx="112" ry="38" fill="none" stroke="{TEAL}" stroke-width="1.3" transform="rotate(-20 222 212)"/>',
        f'  <ellipse cx="222" cy="212" rx="112" ry="38" fill="none" stroke="{AMBER}" stroke-width="1.3" transform="rotate(20 222 212)"/>',
        f'  <ellipse cx="222" cy="212" rx="112" ry="38" fill="none" stroke="{ACCENT}" stroke-width="1.3" transform="rotate(55 222 212)"/>',
        f'  <circle cx="222" cy="212" r="34" fill="{ACCENT}" fill-opacity="0.16" stroke="{ACCENT}" stroke-width="2"/>',
        text(222, 216, "Earth", size=11, weight="700", fill=ACCENT, anchor="middle"),
        # Satellite dots
        f'  <circle cx="158" cy="120" r="5" fill="{RED}"/>',
        f'  <circle cx="286" cy="120" r="5" fill="{RED}"/>',
        f'  <circle cx="114" cy="212" r="5" fill="{TEAL}"/>',
        f'  <circle cx="330" cy="212" r="5" fill="{TEAL}"/>',
        f'  <circle cx="166" cy="300" r="5" fill="{AMBER}"/>',
        f'  <circle cx="278" cy="300" r="5" fill="{AMBER}"/>',
        text(222, 336, "24 Satellites  •  6 Planes @ 55° (3-98P3, P4)", size=11, weight="700", fill=INK, anchor="middle"),
        text(222, 356, "Altitude: 12,554 miles MEO (3-98P1)", size=10.8, fill=MUTED, anchor="middle"),
        text(222, 376, "L1 = 1575.4 MHz  |  L2 = 1227.6 MHz (3-98P2)", size=10.5, weight="700", fill=ACCENT, anchor="middle", mono=True),

        # Right: 4-sat fix + DGPS
        panel(440, 72, 396, 322, "4-Satellite Fix & DGPS Corrections (3-98P5, P6)", "4 satellites solve Lat, Lon, Alt + exact receiver time"),
        # 4 satellites
        f'  <rect x="468" y="128" width="44" height="20" rx="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(490, 142, "SV 1", size=9.5, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="536" y="120" width="44" height="20" rx="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(558, 134, "SV 2", size=9.5, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="614" y="120" width="44" height="20" rx="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(636, 134, "SV 3", size=9.5, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="684" y="128" width="44" height="20" rx="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(706, 142, "SV 4", size=9.5, weight="700", fill=ACCENT, anchor="middle"),
        # Range lines to ship
        f'  <line x1="490" y1="148" x2="578" y2="270" stroke="{ACCENT}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        f'  <line x1="558" y1="140" x2="578" y2="270" stroke="{ACCENT}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        f'  <line x1="636" y1="140" x2="578" y2="270" stroke="{ACCENT}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        f'  <line x1="706" y1="148" x2="578" y2="270" stroke="{ACCENT}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        # Ship box
        f'  <rect x="518" y="270" width="120" height="44" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.8"/>',
        text(578, 290, "Vessel GPS", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(578, 305, "4 Sat Fix (P5)", size=9.8, fill=MUTED, anchor="middle"),
        # DGPS tower
        f'  <rect x="708" y="246" width="106" height="68" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(761, 269, "DGPS Ref.", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(761, 285, "Surveyed Site", size=9.8, fill=MUTED, anchor="middle"),
        text(761, 301, "Error Corr.", size=9.8, weight="600", fill=AMBER, anchor="middle"),
        f'  <line x1="708" y1="292" x2="642" y2="292" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k98-arr-amber)"/>',
        text(638, 344, "4 Satellites = Complete Position & Time (3-98P5)", size=10.8, weight="700", fill=INK, anchor="middle"),
        text(638, 366, "DGPS adds local correction factors for accuracy (3-98P6)", size=10.5, fill=AMBER, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "GPS Medium Earth Orbit Architecture and DGPS",
        "Diagram of GPS constellation (24 satellites, 6 planes at 55 degrees, 12,554 mi, L1/L2 frequencies), 4-satellite fix, and DGPS reference corrections.",
        "\n".join(parts),
        marker_prefix="e3k98",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
