"""Generate SVG diagram for Element 3 Key Topic 89: NMEA 0183 vs NMEA 2000."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt89/nmea0183-vs-nmea2000.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 440
    parts = [
        text(28, 34, "Marine Data Networking: NMEA 0183 vs. NMEA 2000", size=17, weight="700"),
        text(28, 54, "Single-end Talker shield ground vs. bi-directional backbone topology (3-89N1–3-89N6)", size=11.5, fill=MUTED),
        # Top: NMEA 0183
        panel(24, 72, 812, 134, "NMEA 0183 Shield Grounding (3-89N2)", "Ground the cable shield ONLY at the Talker end — open/unterminated at Listener to prevent ground loops"),
        f'  <rect x="64" y="128" width="150" height="50" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(139, 150, "Talker (GPS)", size=12, weight="700", fill=ACCENT, anchor="middle"),
        text(139, 166, "TX + / −", size=10, fill=MUTED, anchor="middle"),
        f'  <rect x="646" y="128" width="150" height="50" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(721, 150, "Listener (VHF DSC)", size=12, weight="700", fill=TEAL, anchor="middle"),
        text(721, 166, "RX + / −", size=10, fill=MUTED, anchor="middle"),
        f'  <line x1="214" y1="145" x2="646" y2="145" stroke="{INK}" stroke-width="1.6"/>',
        f'  <line x1="214" y1="158" x2="646" y2="158" stroke="{INK}" stroke-width="1.6"/>',
        # Shield sleeve dashed
        f'  <rect x="252" y="138" width="356" height="28" rx="14" fill="none" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="6,4"/>',
        # Ground symbol at talker end only
        f'  <line x1="262" y1="166" x2="262" y2="182" stroke="{TEAL}" stroke-width="2"/>',
        f'  <line x1="250" y1="182" x2="274" y2="182" stroke="{TEAL}" stroke-width="2"/>',
        f'  <line x1="254" y1="187" x2="270" y2="187" stroke="{TEAL}" stroke-width="1.8"/>',
        f'  <line x1="258" y1="192" x2="266" y2="192" stroke="{TEAL}" stroke-width="1.5"/>',
        text(336, 190, "Grounded at Talker ONLY", size=10, weight="700", fill=TEAL),
        text(584, 190, "Open / Insulated", size=10, weight="700", fill=RED, anchor="middle"),

        # Bottom: NMEA 2000
        panel(24, 224, 812, 194, "NMEA 2000 Bi-Directional Multi-TX / Multi-RX Backbone (3-89N1, N3–N6)", "Controller Area Network (CAN) trunk terminated at both ends with 120 Ω resistors"),
        # Backbone line
        f'  <line x1="92" y1="298" x2="768" y2="298" stroke="{ACCENT}" stroke-width="4"/>',
        f'  <rect x="44" y="284" width="52" height="28" rx="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(70, 302, "120 Ω", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        f'  <rect x="764" y="284" width="52" height="28" rx="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(790, 302, "120 Ω", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        # 4 drops: Power Tee, GPS, Failed Sensor, MFD
        f'  <line x1="182" y1="298" x2="182" y2="322" stroke="{AMBER}" stroke-width="2.2"/>',
        f'  <rect x="122" y="322" width="120" height="44" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.6"/>',
        text(182, 341, "12 V Power Tee", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(182, 356, "End-Powered (N5)", size=9.5, fill=MUTED, anchor="middle"),
        f'  <line x1="352" y1="298" x2="352" y2="322" stroke="{TEAL}" stroke-width="2.2"/>',
        f'  <rect x="292" y="322" width="120" height="44" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(352, 341, "GPS Receiver", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(352, 356, "Active TX/RX", size=9.5, fill=MUTED, anchor="middle"),
        f'  <line x1="520" y1="298" x2="520" y2="322" stroke="{RED}" stroke-width="2.2" stroke-dasharray="4,3"/>',
        f'  <rect x="460" y="322" width="120" height="44" rx="6" fill="{SURFACE}" stroke="{RED}" stroke-width="1.8"/>',
        text(520, 341, "Failed Device ✗", size=11, weight="700", fill=RED, anchor="middle"),
        text(520, 356, "Others keep working!", size=9.5, fill=RED, anchor="middle"),
        f'  <line x1="686" y1="298" x2="686" y2="322" stroke="{TEAL}" stroke-width="2.2"/>',
        f'  <rect x="626" y="322" width="120" height="44" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(686, 341, "Chartplotter", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(686, 356, "Active TX/RX", size=9.5, fill=MUTED, anchor="middle"),
        # Bottom pills
        text(182, 398, "1 LEN = 50 mA (3-89N4)", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(436, 398, "Single Location = End-Powered (3-89N5)", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(686, 398, "Max End Drop = 1.5 V (3-89N6)", size=11, weight="700", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "NMEA 0183 vs NMEA 2000",
        "Comparison of NMEA 0183 single-end Talker shield grounding and NMEA 2000 terminated CAN backbone topology.",
        "\n".join(parts),
        marker_prefix="e3k89",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
