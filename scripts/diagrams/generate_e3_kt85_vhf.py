"""Generate SVG diagram for Element 3 Key Topic 85: Marine VHF Band Standards."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e3-kt85/marine-vhf-channels-and-modes.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 860, 440
    parts = [
        text(28, 34, "Marine VHF Band Standards (156–162 MHz)", size=17, weight="700"),
        text(28, 54, "25 kHz spacing, ±5 kHz deviation, Ch. 16 & Ch. 70, USA-INT switch, and GPS check (3-85N1–3-85N6)", size=11.5, fill=MUTED),
        # Top panel: channel grid
        panel(24, 72, 812, 162, "VHF Marine RF Grid — Wideband FM Voice & DSC", "Fixed 25 kHz channel spacing (3-85N1)  •  Max FM deviation ±5 kHz (3-85N4)"),
    ]
    channels = [
        ("Ch. 68", "156.425", "Working", GRID, MUTED, SURFACE),
        ("Ch. 09", "156.450", "Calling", GRID, MUTED, SURFACE),
        ("Ch. 70", "156.525", "DSC Only", TEAL, TEAL, SURFACE),
        ("Ch. 16", "156.800", "Distress", RED, RED, SURFACE),
        ("Ch. 22A", "157.100", "USCG", ACCENT, ACCENT, SURFACE),
        ("Ch. 72", "156.625", "Ship-Ship", GRID, MUTED, SURFACE),
    ]
    bx = 44
    bw = 114
    gap = 18
    for ch, freq, role, stroke, fg, fill in channels:
        sw = "2" if stroke in (RED, TEAL, ACCENT) else "1.2"
        parts.append(f'  <rect x="{bx}" y="128" width="{bw}" height="68" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        parts.append(text(bx + bw / 2, 150, ch, size=13, weight="700", fill=fg if stroke != GRID else INK, anchor="middle"))
        parts.append(text(bx + bw / 2, 168, f"{freq} MHz", size=10.5, fill=MUTED, anchor="middle", mono=True))
        parts.append(text(bx + bw / 2, 185, role, size=10.5, weight="600", fill=fg, anchor="middle"))
        bx += bw + gap
    # Spacing callout bracket between Ch.68 and Ch.09
    parts.append(f'  <path d="M 101 202 L 101 212 L 233 212 L 233 202" fill="none" stroke="{ACCENT}" stroke-width="1.4"/>')
    parts.append(text(167, 224, "25 kHz spacing (3-85N1)", size=10.5, weight="600", fill=ACCENT, anchor="middle"))
    parts.append(text(430, 224, "Ch. 70: DSC & Ack — NO VOICE (3-85N3)   |   Ch. 16: Voice Distress & Calling (3-85N2)", size=10.5, weight="600", fill=INK, anchor="middle"))

    # Bottom-left: USA-INT
    parts.append(panel(24, 250, 396, 166, "USA / INT Channel-Bank Switch (3-85N5)", "Changes some duplex channels into simplex"))
    parts.append(f'  <rect x="44" y="306" width="154" height="62" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.5"/>')
    parts.append(text(121, 326, "INT Mode (Duplex)", size=11.5, weight="700", fill=AMBER, anchor="middle"))
    parts.append(text(121, 344, "TX: 157.1 MHz", size=10.5, fill=INK, anchor="middle", mono=True))
    parts.append(text(121, 359, "RX: 161.7 MHz", size=10.5, fill=INK, anchor="middle", mono=True))
    parts.append(f'  <line x1="202" y1="337" x2="238" y2="337" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k85-arr-accent)"/>')
    parts.append(f'  <rect x="244" y="306" width="156" height="62" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.5"/>')
    parts.append(text(322, 326, 'USA Mode ("A" Simplex)', size=11.5, weight="700", fill=TEAL, anchor="middle"))
    parts.append(text(322, 344, "TX: 157.1 MHz", size=10.5, fill=INK, anchor="middle", mono=True))
    parts.append(text(322, 359, "RX: 157.1 MHz", size=10.5, fill=INK, anchor="middle", mono=True))
    parts.append(text(222, 394, "Example: Ch. 22 duplex → Ch. 22A simplex", size=10.5, fill=MUTED, anchor="middle"))

    # Bottom-right: GPS Verification
    parts.append(panel(440, 250, 396, 166, "DSC GPS Sentence Verification (3-85N6)", "Confirm live NMEA data right on the VHF screen"))
    parts.append(f'  <rect x="466" y="306" width="344" height="64" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>')
    parts.append(text(484, 328, "CH 16   INT/USA   25W   DSC READY", size=10, weight="700", fill=ACCENT, mono=True))
    parts.append(text(484, 346, "LAT 32°38.4'N   LON 117°05.1'W", size=11.5, weight="700", fill=INK, mono=True))
    parts.append(text(484, 362, "SOG  8.4 KT     UTC 14:22", size=10.5, fill=TEAL, mono=True))
    parts.append(text(638, 394, "Never hold red DISTRESS button to test GPS!", size=10.5, weight="600", fill=RED, anchor="middle"))

    return svg_doc(
        w, h,
        "Marine VHF Band Standards",
        "Diagram showing 25 kHz spacing, ±5 kHz deviation, Ch. 16 voice distress, Ch. 70 DSC, USA-INT duplex to simplex switching, and GPS display check.",
        "\n".join(parts),
        marker_prefix="e3k85",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
