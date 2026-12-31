"""Generate SVG diagram for Element 8 Key Topic 11: Shipboard RADAR Transmitter Chain."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt11/radar-tx-chain.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def box(x: float, y: float, w: float, h: float, title: str, sub1: str, sub2: str = "", stroke: str = ACCENT) -> str:
    if sub2:
        return "\n".join([
            f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{SURFACE}" stroke="{stroke}" stroke-width="1.9"/>',
            text(x + w / 2, y + 20, title, size=12, weight="700", fill=INK, anchor="middle"),
            text(x + w / 2, y + 36, sub1, size=9.6, fill=MUTED, anchor="middle"),
            text(x + w / 2, y + 50, sub2, size=9.2, weight="600", fill=stroke, anchor="middle"),
        ])
    return "\n".join([
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{SURFACE}" stroke="{stroke}" stroke-width="1.9"/>',
        text(x + w / 2, y + h / 2 - 4, title, size=12, weight="700", fill=INK, anchor="middle"),
        text(x + w / 2, y + h / 2 + 13, sub1, size=9.6, fill=MUTED, anchor="middle"),
    ])


def build() -> str:
    w, h = 880, 440
    parts = [
        text(28, 34, "Shipboard RADAR Transmitter Chain", size=17, weight="700"),
        text(28, 54, "Synchronizer, PFN, Modulator, Magnetron, split LV/HV DC supplies, and receiver klystron exclusion (8-11B1–8-11B6)", size=11.3, fill=MUTED),

        panel(24, 72, 832, 200, "Main Transmitter Signal Chain", "Each block performs one distinct role — keep Synchronizer, PFN, Modulator, and Magnetron straight"),

        # Synchronizer -> Modulator(PFN+Switch+XFMR) -> Magnetron -> Antenna
        box(44, 148, 146, 68, "Synchronizer", "Timing signal sets PRR", "8-11B5", AMBER),

        # Outer Modulator dashed frame
        f'  <rect x="224" y="128" width="268" height="122" rx="8" fill="{ACCENT}" fill-opacity="0.04" stroke="{ACCENT}" stroke-width="1.5" stroke-dasharray="6,3"/>',
        text(358, 145, "MODULATOR (8-11B2)", size=10.2, weight="700", fill=ACCENT, anchor="middle"),
        text(358, 240, "Provides shaped HV pulses of proper width", size=9.2, fill=MUTED, anchor="middle"),
        box(238, 155, 118, 66, "PFN", "Sets pulse width", "8-11B4", TEAL),
        box(370, 155, 108, 66, "Switch + XFMR", "SCR/Thyratron", "Step-up pulse", ACCENT),
        f'  <line x1="356" y1="188" x2="368" y2="188" stroke="{ACCENT}" stroke-width="1.7" marker-end="url(#e8k11-arr-accent)"/>',

        box(528, 148, 166, 68, "Magnetron", "Generates RF output freq", "8-11B1", ACCENT),
        box(728, 148, 110, 68, "Duplexer /", "Rotating Antenna", "SHF RF burst", TEAL),

        # Signal arrows
        f'  <line x1="190" y1="182" x2="222" y2="182" stroke="{AMBER}" stroke-width="1.9" marker-end="url(#e8k11-arr-amber)"/>',
        text(206, 174, "Trig", size=8.8, weight="600", fill=AMBER, anchor="middle"),
        f'  <line x1="492" y1="182" x2="526" y2="182" stroke="{ACCENT}" stroke-width="1.9" marker-end="url(#e8k11-arr-accent)"/>',
        text(509, 174, "HV−", size=8.8, weight="600", fill=ACCENT, anchor="middle"),
        f'  <line x1="694" y1="182" x2="726" y2="182" stroke="{TEAL}" stroke-width="1.9" marker-end="url(#e8k11-arr-teal)"/>',
        text(710, 174, "RF", size=8.8, weight="600", fill=TEAL, anchor="middle"),

        # Bottom-left Power Supplies
        panel(24, 288, 520, 128, "Split Power Supply Architecture (8-11B3)", "Modern radars isolate low-voltage logic/analog rails from high-voltage modulator DC"),
        f'  <rect x="44" y="344" width="218" height="54" rx="6" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="1.5"/>',
        text(153, 366, "LV Switching Supply", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(153, 384, "Multiple regulated DC & AC rails", size=9.6, fill=INK, anchor="middle"),

        f'  <rect x="278" y="344" width="248" height="54" rx="6" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.5"/>',
        text(402, 366, "HV DC Supply (1–5+ kV DC)", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(402, 384, "Rectified DC — NOT >5,000 V AC!", size=9.6, weight="600", fill=RED, anchor="middle"),

        # Feed arrow from HV DC up to Modulator
        f'  <path d="M 358 344 L 358 252" fill="none" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#e8k11-arr-amber)"/>',
        text(366, 282, "HV DC charge", size=8.8, fill=AMBER),

        # Bottom-right Exclusion badge
        panel(562, 288, 294, 128, "NOT in Transmitting System", "Receiver-only microwave tube (8-11B6)"),
        f'  <rect x="582" y="344" width="254" height="54" rx="6" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.7"/>',
        text(709, 366, "✕  Klystron (Reflex Klystron)", size=11.5, weight="700", fill=RED, anchor="middle"),
        text(709, 384, "Receiver Local Oscillator — NOT TX", size=9.8, fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Shipboard RADAR Transmitter Chain",
        "Block diagram of a shipboard pulse radar transmitter showing synchronizer, pulse forming network, modulator, magnetron, split low-voltage and high-voltage DC supplies, and exclusion of the receiver klystron.",
        "\n".join(parts),
        marker_prefix="e8k11",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
