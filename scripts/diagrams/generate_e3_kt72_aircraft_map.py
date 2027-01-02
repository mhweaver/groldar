"""Generate SVG diagram for Element 3 Key Topic 72: Aircraft Antenna & Frequency Map."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, CORE, CORE_STROKE, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt72" / "aircraft-frequency-and-antenna-map.svg"


def build() -> str:
    w, h = 920, 420
    parts = [
        text(24, 34, "Commercial Aircraft Avionics Frequency & Antenna Placement Map", size=17, weight="700"),
        text(24, 54, "Key aviation frequency bands and antenna types mapped across a typical airframe (3-72K1–3-72K6, 3-70K4, 3-73K5).", size=12, fill=MUTED),

        panel(24, 72, 872, 286, "Airframe Antenna Mounting Zones & Frequency Bands", "Each navigation or comms system pairs a specific band with its antenna geometry"),

        # Stylized twin-engine aircraft side profile
        # Fuselage
        f'  <path d="M 190 218 Q 200 192 260 192 L 640 192 L 690 206 L 640 226 L 260 226 Q 200 226 190 218 Z" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="2"/>',
        # Tail vertical stabilizer
        f'  <polygon points="595,192 660,126 696,126 664,196" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="2"/>',
        # Wing silhouette
        f'  <polygon points="390,214 480,214 460,236 370,236" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
        # Cockpit window
        f'  <path d="M 218 202 L 246 202 L 246 212 L 208 212 Z" fill="{ACCENT}" fill-opacity="0.7"/>',

        # Callout 1: Nose Radome (ILS Glideslope)
        f'  <circle cx="195" cy="212" r="4" fill="{ACCENT}"/>',
        f'  <line x1="191" y1="212" x2="176" y2="148" stroke="{ACCENT}" stroke-width="1.4"/>',
        f'  <rect x="44" y="122" width="194" height="44" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(141, 141, "ILS Glideslope (3-70K4)", size=10.2, weight="700", fill=ACCENT, anchor="middle"),
        text(141, 156, "329–335 MHz | Folded Dipole", size=9.4, fill=INK, anchor="middle", mono=True),

        # Callout 2: Upper Spine (VHF Comms Blade)
        f'  <line x1="360" y1="192" x2="360" y2="178" stroke="{TEAL}" stroke-width="3"/>',
        f'  <line x1="360" y1="178" x2="352" y2="152" stroke="{TEAL}" stroke-width="1.4"/>',
        f'  <rect x="256" y="122" width="196" height="44" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(354, 141, "VHF Comms Blade (3-72K3)", size=10.2, weight="700", fill=TEAL, anchor="middle"),
        text(354, 156, "118.000–136.975 MHz", size=9.4, fill=INK, anchor="middle", mono=True),

        # Callout 3: Aft Spine (ELT Whip)
        f'  <line x1="510" y1="192" x2="520" y2="170" stroke="{AMBER}" stroke-width="2.4"/>',
        f'  <line x1="516" y1="178" x2="520" y2="152" stroke="{AMBER}" stroke-width="1.4"/>',
        f'  <rect x="468" y="122" width="176" height="44" rx="5" fill="{BG}" stroke="{AMBER}" stroke-width="1.4"/>',
        text(556, 141, "ELT Whip (3-72K4)", size=10.2, weight="700", fill=AMBER, anchor="middle"),
        text(556, 156, "121.5 / 243 / 406 MHz", size=9.4, fill=INK, anchor="middle", mono=True),

        # Callout 4: Tail Fin (VOR / LOC V-Dipole)
        f'  <circle cx="678" cy="144" r="4" fill="{ACCENT}"/>',
        f'  <line x1="682" y1="144" x2="700" y2="144" stroke="{ACCENT}" stroke-width="1.4"/>',
        f'  <rect x="702" y="122" width="176" height="48" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(790, 141, "VOR / LOC V-Dipole", size=10.2, weight="700", fill=ACCENT, anchor="middle"),
        text(790, 156, "108–118 MHz | Horiz. Omni", size=9.2, fill=INK, anchor="middle", mono=True),

        # Callout 5: Forward Belly (ILS Marker Beacon)
        f'  <rect x="278" y="226" width="22" height="8" rx="3" fill="{AMBER}"/>',
        f'  <line x1="289" y1="234" x2="180" y2="278" stroke="{AMBER}" stroke-width="1.4"/>',
        f'  <rect x="44" y="278" width="248" height="48" rx="5" fill="{BG}" stroke="{AMBER}" stroke-width="1.4"/>',
        text(168, 297, "ILS Marker Beacon (3-72K2)", size=10.2, weight="700", fill=AMBER, anchor="middle"),
        text(168, 313, "75 MHz | Balanced Loop Canoe", size=9.4, fill=INK, anchor="middle", mono=True),

        # Callout 6: Mid Belly (Mode C Transponder)
        f'  <rect x="334" y="226" width="8" height="14" rx="2" fill="{TEAL}"/>',
        f'  <line x1="338" y1="240" x2="430" y2="278" stroke="{TEAL}" stroke-width="1.4"/>',
        f'  <rect x="314" y="278" width="268" height="48" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(448, 297, "Mode C Transponder (3-72K6)", size=10.2, weight="700", fill=TEAL, anchor="middle"),
        text(448, 313, "1030/1090 MHz | L-Band Monopole Blade", size=9.4, fill=INK, anchor="middle", mono=True),

        # Callout 7: Aft Belly (Radio Altimeter)
        f'  <rect x="546" y="226" width="24" height="7" rx="2" fill="{ACCENT}"/>',
        f'  <line x1="558" y1="233" x2="680" y2="278" stroke="{ACCENT}" stroke-width="1.4"/>',
        f'  <rect x="604" y="278" width="274" height="48" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(741, 297, "Radio Altimeter (3-72K5)", size=10.2, weight="700", fill=ACCENT, anchor="middle"),
        text(741, 313, "4250–4350 MHz (C-Band)", size=9.4, fill=INK, anchor="middle", mono=True),

        # Bottom corner badge: Mode S ground vs TCAS
        f'  <rect x="24" y="370" width="872" height="32" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(460, 391, "TCAS Air-to-Air Phased-Array / Ground Mode S SSR: 1030 MHz Interrogation (3-72K1)", size=11.0, weight="700", fill=ACCENT, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Commercial Aircraft Avionics Frequency and Antenna Placement Map",
        "Side profile of a commercial aircraft showing mounting zones and frequency bands for glideslope, VHF comms, ELT, VOR/LOC, marker beacon, transponder, and radio altimeter antennas.",
        "\n".join(parts),
        marker_prefix="e3k72",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
