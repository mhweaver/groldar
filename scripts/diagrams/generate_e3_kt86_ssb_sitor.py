"""Generate SVG diagram for Element 3 Key Topic 86: Marine HF SSB & SITOR."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt86/marine-ssb-wiring-and-sitor-modes.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 440
    parts = [
        text(28, 34, "Marine HF SSB Wiring & SITOR Operating Modes", size=17, weight="700"),
        text(28, 54, "Dual battery fuses, GTO-15 insulated backstay feed, and ARQ / FEC / SFEC protocols (3-86N1–3-86N6)", size=11.5, fill=MUTED),
        panel(24, 72, 812, 168, "Marine HF SSB Boat Installation & Fault Clues (3-86N1–N3)", "Blown negative fuse forces sneak RF return & low TX voltage; lamps pulse with voice"),
        # 12V Battery
        f'  <rect x="44" y="132" width="102" height="62" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(95, 158, "12 V", size=13, weight="700", fill=ACCENT, anchor="middle"),
        text(95, 176, "Battery", size=11, fill=MUTED, anchor="middle"),
        # + and - lines with fuses
        f'  <line x1="146" y1="148" x2="294" y2="148" stroke="{RED}" stroke-width="2"/>',
        f'  <rect x="186" y="138" width="68" height="20" rx="4" fill="{SURFACE}" stroke="{RED}" stroke-width="1.4"/>',
        text(220, 152, "+ Fuse", size=10, weight="700", fill=RED, anchor="middle"),
        f'  <line x1="146" y1="180" x2="294" y2="180" stroke="{INK}" stroke-width="2" stroke-dasharray="5,3"/>',
        f'  <rect x="186" y="170" width="68" height="20" rx="4" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.6"/>',
        text(220, 184, "− Fuse ✗", size=10, weight="700", fill=AMBER, anchor="middle"),
        # Transceiver
        f'  <rect x="294" y="128" width="150" height="72" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(369, 152, "150 W HF SSB", size=12, weight="700", fill=INK, anchor="middle"),
        text(369, 169, "Transceiver", size=11, fill=MUTED, anchor="middle"),
        text(369, 187, "Lamps pulse w/ voice", size=9.8, weight="600", fill=AMBER, anchor="middle"),
        # Coax to ATU
        f'  <line x1="444" y1="164" x2="508" y2="164" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k86-arr-accent)"/>',
        text(476, 154, "50 Ω", size=9.5, fill=MUTED, anchor="middle"),
        # ATU
        f'  <rect x="514" y="132" width="110" height="62" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(569, 158, "Auto Tuner", size=12, weight="700", fill=TEAL, anchor="middle"),
        text(569, 175, "(ATU)", size=10.5, fill=MUTED, anchor="middle"),
        # GTO-15 to Backstay
        f'  <line x1="624" y1="164" x2="704" y2="164" stroke="{AMBER}" stroke-width="3" marker-end="url(#e3k86-arr-amber)"/>',
        text(664, 152, "GTO-15", size=10.5, weight="700", fill=AMBER, anchor="middle"),
        f'  <rect x="710" y="132" width="106" height="62" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(763, 158, "Insulated", size=11.5, weight="700", fill=INK, anchor="middle"),
        text(763, 175, "Backstay", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(220, 219, "Blown black (−) fuse → low TX voltage (3-86N1)", size=10, weight="600", fill=AMBER, anchor="middle"),
        text(664, 219, "HV feed to backstay (3-86N2)", size=10, weight="600", fill=TEAL, anchor="middle"),

        # Bottom panel: SITOR modes
        panel(24, 256, 812, 160, "SITOR / NBDP Operating Modes (3-86N4–N6)", "7-bit constant-ratio (4 zeros, 3 ones) marine narrow-band direct-printing telex"),
    ]
    modes = [
        ("ARQ (SITOR-A)", "3-86N4", ACCENT, "Two-Way (1 ↔ 1)", "Sends 3-character blocks", "Waits for ACK / repeat request"),
        ("FEC (SITOR-B)", "3-86N5", TEAL, "One-Way to ALL Stations", "No 2-way link needed to RX", "Used for NAVTEX & MSI broadcasts"),
        ("SFEC", "3-86N6", AMBER, "One-Way, SINGLE Station", "Selective addressed FEC", "Targeted broadcast w/o return link"),
    ]
    cx = 44
    cw = 244
    for title, qid, color, l1, l2, l3 in modes:
        parts.append(f'  <rect x="{cx}" y="310" width="{cw}" height="90" rx="7" fill="{SURFACE}" stroke="{color}" stroke-width="1.6"/>')
        parts.append(text(cx + 14, 332, title, size=12.5, weight="700", fill=color))
        parts.append(text(cx + cw - 14, 332, qid, size=10, weight="600", fill=MUTED, anchor="end", mono=True))
        parts.append(text(cx + 14, 353, l1, size=11, weight="600", fill=INK))
        parts.append(text(cx + 14, 370, l2, size=10.5, fill=MUTED))
        parts.append(text(cx + 14, 386, l3, size=10.5, fill=MUTED))
        cx += cw + 20

    return svg_doc(
        w, h,
        "Marine HF SSB Wiring and SITOR Modes",
        "Schematic of marine 12V HF SSB dual-fuse installation, GTO-15 insulated backstay feed, and ARQ/FEC/SFEC SITOR modes.",
        "\n".join(parts),
        marker_prefix="e3k86",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
