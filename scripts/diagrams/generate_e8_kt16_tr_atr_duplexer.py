"""Generate SVG diagram for Element 8 Key Topic 16: TR/ATR Duplexer & Keep-Alive Voltage."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt16/tr-atr-and-keep-alive.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 440
    parts = [
        text(28, 34, "Waveguide Branch Duplexer: TR / ATR & Keep-Alive Voltage", size=17, weight="700"),
        text(28, 54, "Transmit mode (both tubes fire), receive mode (ATR blocks magnetron), and TR DC keep-alive bias (8-16B1–8-16B6)", size=11.1, fill=MUTED),

        # Top-Left: TRANSMIT Mode
        panel(24, 72, 540, 166, "1. TRANSMIT Mode — High-Power Pulse (8-16B2, 8-16B3)", "BOTH TR and ATR tubes are energized (ionized / fired) while radiating"),
        # Waveguide bar
        f'  <rect x="130" y="136" width="320" height="32" rx="4" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.8"/>',
        f'  <line x1="140" y1="152" x2="438" y2="152" stroke="{RED}" stroke-width="2.6" marker-end="url(#e8k16-arr-red)"/>',
        # End blocks
        f'  <rect x="40" y="128" width="90" height="48" rx="6" fill="{SURFACE}" stroke="{RED}" stroke-width="1.7"/>',
        text(85, 149, "Magnetron", size=10.2, weight="700", fill=RED, anchor="middle"),
        text(85, 163, "25 kW TX", size=9.0, fill=MUTED, anchor="middle"),

        f'  <rect x="450" y="128" width="94" height="48" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.7"/>',
        text(497, 149, "Antenna", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(497, 163, "Radiating", size=9.0, fill=MUTED, anchor="middle"),

        # ATR branch
        f'  <rect x="180" y="168" width="92" height="48" rx="6" fill="{RED}" fill-opacity="0.16" stroke="{RED}" stroke-width="1.6"/>',
        text(226, 189, "ATR FIRED", size=9.8, weight="700", fill=RED, anchor="middle"),
        text(226, 203, "Transparent to TX", size=8.6, fill=INK, anchor="middle"),

        # TR branch
        f'  <rect x="314" y="168" width="110" height="48" rx="6" fill="{RED}" fill-opacity="0.16" stroke="{RED}" stroke-width="1.6"/>',
        text(369, 186, "TR FIRED", size=9.8, weight="700", fill=RED, anchor="middle"),
        text(369, 199, "Shorts RX branch", size=8.4, fill=INK, anchor="middle"),
        text(369, 210, "(Protects & mutes)", size=8.2, fill=MUTED, anchor="middle"),

        # Bottom-Left: RECEIVE Mode
        panel(24, 250, 540, 166, "2. RECEIVE Mode — Faint Returning Echo (8-16B1, 8-16B4)", "Both tubes de-ionize; ATR blocks the silent magnetron branch"),
        # Waveguide bar
        f'  <rect x="130" y="314" width="320" height="32" rx="4" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.8"/>',
        f'  <line x1="440" y1="330" x2="369" y2="330" stroke="{TEAL}" stroke-width="2.4"/>',
        f'  <line x1="369" y1="330" x2="369" y2="352" stroke="{TEAL}" stroke-width="2.4" marker-end="url(#e8k16-arr-teal)"/>',

        # Magnetron blocked X
        f'  <rect x="40" y="306" width="90" height="48" rx="6" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.5"/>',
        text(85, 327, "Magnetron", size=10.2, weight="700", fill=MUTED, anchor="middle"),
        text(85, 341, "Silent (OFF)", size=9.0, fill=MUTED, anchor="middle"),
        text(160, 336, "✕", size=18, weight="700", fill=RED, anchor="middle"),

        f'  <rect x="450" y="306" width="94" height="48" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.7"/>',
        text(497, 327, "Antenna", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        text(497, 341, "Weak Echo In", size=9.0, fill=MUTED, anchor="middle"),

        # ATR branch open (blocks magnetron)
        f'  <rect x="172" y="346" width="114" height="50" rx="6" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.6"/>',
        text(229, 365, "ATR OPEN (De-ion)", size=9.3, weight="700", fill=AMBER, anchor="middle"),
        text(229, 378, "Blocks RX echo from", size=8.4, fill=INK, anchor="middle"),
        text(229, 389, "entering magnetron", size=8.4, fill=INK, anchor="middle"),

        # TR branch open (passes echo to mixer)
        f'  <rect x="314" y="346" width="110" height="50" rx="6" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="1.6"/>',
        text(369, 365, "TR OPEN (De-ion)", size=9.3, weight="700", fill=TEAL, anchor="middle"),
        text(369, 378, "Echo passes safely", size=8.4, fill=INK, anchor="middle"),
        text(369, 389, "to Receiver Mixer", size=8.4, weight="600", fill=TEAL, anchor="middle"),

        # Right Panel: Keep-Alive Voltage
        panel(580, 72, 276, 344, "DC Keep-Alive Voltage", "8-16B5, 8-16B6 • TR Tube ONLY"),

        # Stylized TR cavity with ignitor probe
        f'  <rect x="640" y="138" width="156" height="92" rx="10" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        text(718, 160, "TR Tube Gas Cavity", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        # Spark gap cones
        f'  <polygon points="694,196 712,184 712,208" fill="{CORE_STROKE}"/>',
        f'  <polygon points="742,196 724,184 724,208" fill="{CORE_STROKE}"/>',
        # Faint partial ionization glow
        f'  <circle cx="718" cy="196" r="14" fill="{AMBER}" fill-opacity="0.28"/>',
        text(718, 222, "Partially Ionized Gas", size=9.0, weight="700", fill=AMBER, anchor="middle"),

        # DC keep-alive source feeding ONLY TR tube
        f'  <line x1="718" y1="230" x2="718" y2="254" stroke="{AMBER}" stroke-width="2"/>',
        f'  <rect x="616" y="254" width="204" height="50" rx="6" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.6"/>',
        text(718, 274, "−700 to −1,000 V DC", size=10.5, weight="700", fill=AMBER, anchor="middle"),
        text(718, 291, "Keep-Alive Supply (TR ONLY!)", size=9.2, fill=INK, anchor="middle"),

        # Exam rules box
        f'  <rect x="600" y="318" width="236" height="82" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.3"/>',
        text(718, 338, "Why Partially Ionize?", size=10.2, weight="700", fill=TEAL, anchor="middle"),
        text(718, 356, "• Makes TR tube more sensitive", size=9.2, fill=INK, anchor="middle"),
        text(718, 372, "• Faster firing blocks leakage spike", size=9.2, fill=INK, anchor="middle"),
        text(718, 388, "• Does NOT short weak RX echoes", size=9.2, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Waveguide Branch Duplexer TR ATR and Keep-Alive Voltage",
        "Dual-mode diagram showing transmit mode where both TR and ATR tubes fire, receive mode where ATR blocks the magnetron and TR passes weak echoes to the mixer, and the DC keep-alive voltage applied only to the TR tube.",
        "\n".join(parts),
        marker_prefix="e8k16",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
