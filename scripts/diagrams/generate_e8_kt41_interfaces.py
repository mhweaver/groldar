"""Generate SVG diagram for Element 8 Key Topic 41: Antenna to Display Interface."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt41/synchro-resolver-and-optical-encoder.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 410
    parts = [
        text(28, 34, "Antenna-to-Display Bearing Interfaces", size=17, weight="700"),
        text(28, 54, "All three send antenna direction to the display (8-41E6): 3-phase synchro, 2-phase 90° resolver, and optical encoder", size=10.5, fill=MUTED),

        # Panel 1: 3-Phase Synchro
        panel(24, 72, 274, 314, "1. 3-Phase Synchro", "8-41E1, E2, E5 — Classic system"),
        f'  <circle cx="161" cy="196" r="56" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2.2"/>',
        f'  <circle cx="161" cy="196" r="24" fill="{ACCENT}" fill-opacity="0.16" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(161, 200, "Rotor", size=9.2, weight="700", fill=ACCENT, anchor="middle"),
        # 3 stator nodes at 120 deg
        f'  <circle cx="161" cy="140" r="6" fill="{TEAL}"/>',
        f'  <circle cx="112" cy="224" r="6" fill="{TEAL}"/>',
        f'  <circle cx="210" cy="224" r="6" fill="{TEAL}"/>',
        text(161, 130, "S1 (0°)", size=9, weight="700", fill=TEAL, anchor="middle"),
        text(92, 236, "S2 (120°)", size=8.6, weight="700", fill=TEAL, anchor="end"),
        text(230, 236, "S3 (240°)", size=8.6, weight="700", fill=TEAL, anchor="start"),
        # Callout boxes
        f'  <rect x="40" y="274" width="242" height="40" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.2"/>',
        text(161, 291, "Angular info carried on", size=9.2, weight="700", fill=TEAL, anchor="middle"),
        text(161, 305, "STATOR lines (8-41E1, E2)", size=9.2, weight="700", fill=INK, anchor="middle"),
        f'  <rect x="40" y="324" width="242" height="44" rx="6" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.2"/>',
        text(161, 342, "Pool Wording (8-41E5)*:", size=9, weight="700", fill=AMBER, anchor="middle"),
        text(161, 357, "2 Rotor & 3 Stator (*see note)", size=8.8, weight="600", fill=INK, anchor="middle"),

        # Panel 2: 2-Phase Resolver
        panel(313, 72, 274, 314, "2. 2-Phase Resolver", "8-41E3, E4 — Modern RADAR standard"),
        f'  <circle cx="450" cy="196" r="56" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2.2"/>',
        # Perpendicular stator axes
        f'  <line x1="450" y1="140" x2="450" y2="252" stroke="{GRID}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        f'  <line x1="394" y1="196" x2="506" y2="196" stroke="{GRID}" stroke-width="1.4" stroke-dasharray="4,3"/>',
        f'  <circle cx="450" cy="196" r="24" fill="{TEAL}" fill-opacity="0.16" stroke="{TEAL}" stroke-width="1.6"/>',
        text(450, 200, "1 Rotor", size=9, weight="700", fill=TEAL, anchor="middle"),
        # 2 stators 90 deg apart
        f'  <circle cx="450" cy="140" r="6" fill="{ACCENT}"/>',
        f'  <circle cx="506" cy="196" r="6" fill="{ACCENT}"/>',
        text(450, 129, "Stator 1: sin θ (Y)", size=9, weight="700", fill=ACCENT, anchor="middle"),
        text(516, 200, "cos θ", size=9, weight="700", fill=ACCENT),
        text(516, 212, "(X)", size=8.6, fill=MUTED),
        text(486, 166, "90°", size=9.2, weight="700", fill=AMBER),
        f'  <rect x="329" y="274" width="242" height="40" rx="6" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-width="1.2"/>',
        text(450, 291, "Most common in MODERN", size=9.2, weight="700", fill=TEAL, anchor="middle"),
        text(450, 305, "RADARs (8-41E3)", size=9.2, weight="700", fill=INK, anchor="middle"),
        f'  <rect x="329" y="324" width="242" height="44" rx="6" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.2"/>',
        text(450, 342, "Basic Resolver (8-41E4):", size=9, weight="700", fill=ACCENT, anchor="middle"),
        text(450, 357, "1 Rotor + 2 Stators 90° apart", size=9.2, weight="600", fill=INK, anchor="middle"),

        # Panel 3: Optical Encoder
        panel(602, 72, 274, 314, "3. Optical Encoder", "8-41E6 — Digital pulse wheel"),
        f'  <circle cx="739" cy="196" r="56" fill="{CORE}" fill-opacity="0.35" stroke="{CORE_STROKE}" stroke-width="2"/>',
        f'  <circle cx="739" cy="196" r="16" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.5"/>',
        # Slotted teeth around wheel
        *[
            f'  <line x1="{739}" y1="{196}" x2="{739}" y2="{196}" stroke="{INK}"/>'
            for _ in ()
        ],
        f'  <circle cx="739" cy="196" r="40" fill="none" stroke="{INK}" stroke-width="10" stroke-dasharray="6,6"/>',
        # Sensor block
        f'  <rect x="780" y="182" width="46" height="28" rx="4" fill="{AMBER}" fill-opacity="0.18" stroke="{AMBER}" stroke-width="1.5"/>',
        text(803, 199, "LED", size=9, weight="700", fill=AMBER, anchor="middle"),
        text(739, 129, "Slotted Code Wheel", size=9, weight="700", fill=INK, anchor="middle"),
        # Digital output pulses
        f'  <polyline points="664,296 676,296 676,280 688,280 688,296 700,296 700,280 712,280 712,296 724,296 724,280 736,280 736,296 748,296" fill="none" stroke="{ACCENT}" stroke-width="2"/>',
        text(786, 293, "ACP / ARP", size=9.2, weight="700", fill=ACCENT, mono=True),
        f'  <rect x="618" y="324" width="242" height="44" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.2"/>',
        text(739, 342, "All 3 valid (8-41E6):", size=9, weight="700", fill=TEAL, anchor="middle"),
        text(739, 357, "Synchro, Resolver, or Optical", size=9.2, weight="600", fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Antenna-to-Display Bearing Interfaces",
        "Three-column comparison of a 3-phase synchro, a 2-phase 90-degree resolver, and an optical encoder for sending radar antenna direction to the display.",
        "\n".join(parts),
        marker_prefix="e8e41",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
