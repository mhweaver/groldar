"""Generate SVG diagram for Element 3 Key Topic 94: TWT, Magnetron Care, ARPA & Safety."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt94/twt-arpa-and-radar-safety.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 440
    parts = [
        text(28, 34, "RADAR Equipment: TWT, Magnetron Care, ARPA & Safety", size=17, weight="700"),
        text(28, 54, "TWT beam focusing, magnetron handling, 5.0 mW/cm² limit, and ARPA sensor inputs (3-94O1–3-94O6)", size=11.5, fill=MUTED),
        # TL: TWT
        panel(24, 72, 396, 168, "TWT Magnetic Beam Focusing (3-94O1)", "Permanent magnets squeeze the electron beam straight"),
        f'  <rect x="64" y="134" width="316" height="58" rx="8" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        f'  <line x1="88" y1="163" x2="356" y2="163" stroke="{RED}" stroke-width="3" marker-end="url(#e3k94-arr-red)"/>',
        text(222, 149, "N → S  Axial Permanent Magnet Field", size=10, weight="700", fill=ACCENT, anchor="middle"),
        text(222, 182, "Prevents electron beam from spreading", size=10.5, weight="600", fill=INK, anchor="middle"),
        text(222, 222, "RF helix amplifies weak microwave signal along tube", size=10, fill=MUTED, anchor="middle"),

        # TR: Magnetron care
        panel(440, 72, 396, 168, "Magnetron Magnet Care (3-94O4)", "Protect the permanent magnet from demagnetizing"),
        text(466, 142, "✗  No steel / metal tools near magnet", size=11.5, weight="700", fill=RED),
        text(466, 165, "✗  No excessive heat (Curie loss)", size=11.5, weight="700", fill=RED),
        text(466, 188, "✗  No mechanical shocks or blows", size=11.5, weight="700", fill=RED),
        text(466, 218, "Note: TR tuning protects the receiver (not magnet).", size=10, fill=MUTED),

        # BL: RADAR Safety
        panel(24, 256, 396, 160, "RADAR Testing & Microwave Safety (3-94O2, O5)", "Verify clear deck before energizing the transmitter"),
        f'  <rect x="44" y="310" width="218" height="72" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.6"/>',
        text(153, 333, "1st Step Before Testing:", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(153, 351, "Assure NO personnel are", size=11, fill=INK, anchor="middle"),
        text(153, 367, "in front of the antenna!", size=11, weight="700", fill=RED, anchor="middle"),
        f'  <rect x="278" y="310" width="122" height="72" rx="6" fill="{SURFACE}" stroke="{RED}" stroke-width="1.8"/>',
        text(339, 338, "5.0", size=18, weight="700", fill=RED, anchor="middle"),
        text(339, 357, "mW/cm²", size=11, weight="700", fill=RED, anchor="middle"),
        text(339, 373, "U.S. Limit", size=9.8, fill=MUTED, anchor="middle"),

        # BR: ARPA
        panel(440, 256, 396, 160, "ARPA Collision Avoidance (3-94O3, O6)", "Automatic RADAR Plotting Aid sensor inputs"),
        text(466, 326, "✓  Gyrocompass (heading)", size=11.5, weight="700", fill=TEAL),
        text(466, 348, "✓  Speed log / indicator", size=11.5, weight="700", fill=TEAL),
        text(466, 370, "✓  Nav position receiver (GPS)", size=11.5, weight="700", fill=TEAL),
        f'  <rect x="462" y="380" width="352" height="24" rx="4" fill="{SURFACE}" stroke="{RED}" stroke-width="1.4"/>',
        text(638, 396, "✗  Anemometer (wind gauge) is NOT an ARPA input", size=10.5, weight="700", fill=RED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "RADAR Equipment, ARPA and Safety",
        "2x2 overview of TWT magnetic beam focusing, magnetron care, 5.0 mW/cm² microwave safety limit, and ARPA sensor inputs.",
        "\n".join(parts),
        marker_prefix="e3k94",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
