"""Generate SVG diagram for Element 3 Key Topic 83: Coding and Multiplexing."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt83" / "codecs-ascii-and-osi-layers.svg"


def build() -> str:
    w, h = 920, 440
    parts = [
        text(24, 34, "Digital Voice CODECs, ASCII Data & ISO 7-Layer OSI Stack", size=17, weight="700"),
        text(24, 54, "OSI Physical & Link layers, GSM RPE & P25 Phase 2 AMBE vocoders, and ASCII text exchange (3-83M1–3-83M6).", size=12, fill=MUTED),
    ]

    # Left panel: OSI 7-Layer Stack (3-83M4, M6)
    parts.append(panel(24, 72, 428, 346, "ISO 7-Layer OSI Stack (3-83M4, M6)", "Bottom two layers tested on Element 3"))
    layers = [
        ("7. Application", "", GRID, MUTED, "1"),
        ("6. Presentation", "", GRID, MUTED, "1"),
        ("5. Session", "", GRID, MUTED, "1"),
        ("4. Transport", "", GRID, MUTED, "1"),
        ("3. Network", "", GRID, MUTED, "1"),
        ("2. Link Layer (3-83M6)", "Frames & flow control", TEAL, TEAL, "2"),
        ("1. Physical Layer (3-83M4)", "TX bits & handshaking", ACCENT, ACCENT, "2"),
    ]
    ly = 128
    for name, note, stroke, fill_txt, sw in layers:
        is_hi = sw == "2"
        bg_fill = BG if is_hi else SURFACE
        parts.append(f'  <rect x="44" y="{ly}" width="388" height="34" rx="5" fill="{bg_fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        parts.append(text(58, ly + 22, name, size=11, weight="700" if is_hi else "400", fill=fill_txt))
        if note:
            parts.append(text(418, ly + 22, note, size=10.5, weight="700", fill=fill_txt, anchor="end"))
        ly += 40

    # Right panel: CODECs & ASCII (3-83M1, M2, M3, M5)
    parts.append(panel(468, 72, 428, 346, "Digital Voice CODECs & ASCII (3-83M1–M3, M5)", "Coder/Decoder converts analog voice to digital stream"))
    # Flow diagram
    parts.append(f'  <rect x="492" y="132" width="102" height="54" rx="5" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(text(543, 156, "Analog", size=11, weight="700", fill=INK, anchor="middle"))
    parts.append(text(543, 172, "Voice", size=10, fill=MUTED, anchor="middle"))
    parts.append(f'  <line x1="594" y1="159" x2="624" y2="159" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k83-arr-accent)"/>')
    parts.append(f'  <rect x="628" y="132" width="118" height="54" rx="5" fill="{BG}" stroke="{ACCENT}" stroke-width="2"/>')
    parts.append(text(687, 156, "CODEC IC", size=11.5, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(687, 172, "Coder / Decoder", size=9.5, fill=MUTED, anchor="middle"))
    parts.append(f'  <line x1="746" y1="159" x2="776" y2="159" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k83-arr-teal)"/>')
    parts.append(f'  <rect x="780" y="132" width="92" height="54" rx="5" fill="{BG}" stroke="{TEAL}" stroke-width="1.4"/>')
    parts.append(text(826, 156, "Digital", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(826, 172, "RF Link", size=10, fill=MUTED, anchor="middle"))
    parts.append(text(682, 206, "Enables digital format for encrypted transmission (3-83M1)", size=10, fill=MUTED, anchor="middle"))

    # Standard badges
    parts.append(f'  <rect x="492" y="226" width="182" height="72" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.6"/>')
    parts.append(text(583, 254, "GSM Cellular", size=11, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(583, 274, "RPE CODEC", size=12, weight="700", fill=INK, anchor="middle"))
    parts.append(text(583, 289, "Regular-Pulse Excited", size=9.5, fill=MUTED, anchor="middle"))

    parts.append(f'  <rect x="690" y="226" width="182" height="72" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.6"/>')
    parts.append(text(781, 254, "P25 Phase 2", size=11, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(781, 274, "AMBE CODEC", size=12, weight="700", fill=INK, anchor="middle"))
    parts.append(text(781, 289, "2-slot TDMA digital voice", size=9.5, fill=MUTED, anchor="middle"))

    parts.append(f'  <rect x="492" y="318" width="380" height="76" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.6"/>')
    parts.append(text(682, 348, "ASCII Data Exchange Code (3-83M3)", size=12, weight="700", fill=ACCENT, anchor="middle"))
    parts.append(text(682, 368, "Standard code used for computer-to-computer", size=10.5, fill=INK, anchor="middle"))
    parts.append(text(682, 383, "text & data exchange across digital links", size=10, fill=MUTED, anchor="middle"))

    return svg_doc(
        w, h,
        "Digital Voice CODECs, ASCII Data and ISO 7-Layer OSI Stack",
        "Diagram showing the ISO 7-layer OSI model highlighting Physical and Link layers alongside digital voice CODECs (GSM RPE, P25 Phase 2 AMBE) and ASCII text exchange.",
        "\n".join(parts),
        marker_prefix="e3k83",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
