"""Generate SVG diagram for Element 3 Key Topic 68: Aviation DME."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt68" / "dme-slant-range-and-delay.svg"


def build() -> str:
    w, h = 920, 390
    parts = [
        text(24, 34, "Aviation DME: Slant Range Geometry & 50 µs Reply Delay", size=17, weight="700"),
        text(24, 54, "Round-trip RF pulse timing on 962–1213 MHz measures hypotenuse distance to the paired VORTAC/DME station (3-68K1–3-68K6).", size=12, fill=MUTED),

        # Left panel: Slant Range Right Triangle
        panel(24, 72, 428, 294, "1. Slant Range Right Triangle (3-68K2, K4, K5)", "DME measures direct line-of-sight distance (hypotenuse)"),
        # Ground line
        f'  <line x1="60" y1="304" x2="412" y2="304" stroke="{INK}" stroke-width="2"/>',
        # Vertical altitude dashed line
        f'  <line x1="112" y1="158" x2="112" y2="304" stroke="{MUTED}" stroke-width="1.6" stroke-dasharray="5,4"/>',
        # Right angle box
        f'  <rect x="112" y="292" width="12" height="12" fill="none" stroke="{MUTED}" stroke-width="1.2"/>',
        # Slant range hypotenuse
        f'  <line x1="112" y1="158" x2="368" y2="304" stroke="{ACCENT}" stroke-width="3" marker-start="url(#e3k68-arr-accent)" marker-end="url(#e3k68-arr-accent)"/>',
        # Aircraft icon (simplified)
        f'  <polygon points="88,154 128,154 140,146 132,146 116,154 100,142 94,142 104,154" fill="{ACCENT}"/>',
        text(112, 134, "Aircraft", size=11, weight="700", fill=ACCENT, anchor="middle"),
        # Ground station icon
        f'  <polygon points="368,268 354,304 382,304" fill="{BG}" stroke="{TEAL}" stroke-width="2"/>',
        text(368, 322, "VORTAC / DME", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        # Labels
        text(96, 236, "Altitude (h)", size=10.5, fill=MUTED, anchor="end"),
        text(240, 322, "Ground Distance", size=10.5, fill=MUTED, anchor="middle"),
        text(258, 214, "Slant Range", size=12, weight="700", fill=ACCENT, anchor="middle"),
        text(258, 230, "(Round-Trip RF Time)", size=9.8, fill=INK, anchor="middle"),
        text(238, 350, "Directly overhead: DME reads altitude in nautical miles.", size=10.2, weight="600", fill=AMBER, anchor="middle"),

        # Right panel: Timing & Channel Pairing
        panel(468, 72, 428, 294, "2. Pulse Timing & Pairing (3-68K1, K3, K6)", "Built-in 50 µs delay lets airborne receiver measure close range"),

        f'  <rect x="492" y="132" width="380" height="44" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(682, 151, "1. Aircraft TX Interrogation Pulse Pair", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(682, 167, "TX: 1025–1150 MHz | Band: 962–1213 MHz (3-68K1)", size=9.6, fill=MUTED, anchor="middle", mono=True),

        f'  <line x1="682" y1="176" x2="682" y2="196" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k68-arr-amber)"/>',

        f'  <rect x="492" y="200" width="380" height="48" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(682, 220, "2. Ground Station Built-In 50 µs Reply Delay", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(682, 238, "Allows operation at very close range (3-68K3)", size=10, fill=INK, anchor="middle"),

        f'  <line x1="682" y1="248" x2="682" y2="268" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k68-arr-teal)"/>',

        f'  <rect x="492" y="272" width="380" height="44" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(682, 291, "3. Ground Reply → Airborne DME Receiver", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(682, 307, "Subtracts 50 µs, converts net time → NM", size=10, fill=MUTED, anchor="middle"),

        f'  <rect x="492" y="328" width="380" height="26" rx="5" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.3"/>',
        text(682, 345, "Auto-tunes with paired VOR / LOC channel (3-68K6)", size=10.2, weight="700", fill=ACCENT, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Aviation DME Slant Range Geometry and 50 Microsecond Reply Delay",
        "Diagram showing slant range right triangle geometry and the DME 962-1213 MHz interrogation/reply sequence with a 50 microsecond built-in delay.",
        "\n".join(parts),
        marker_prefix="e3k68",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
