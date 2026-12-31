"""Generate SVG diagram for Element 3 Key Topic 56: Transmitter Site Hygiene & Technologies."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt56" / "tx-imd-isolator-pushpull-ss.svg"


def build() -> str:
    w, h = 920, 450
    parts = [
        text(24, 34, "Transmitter Technologies: Isolators, Push-Pull, Neutralization & Spread Spectrum", size=17, weight="700"),
        text(24, 54, "Four essential techniques for clean, stable, interference-free RF transmission (3-56G1–3-56G6).", size=12, fill=MUTED),

        # 1. Top-Left: Ferrite Isolator
        panel(24, 72, 428, 174, "1. Ferrite Isolator (3-56G1, G3)", "Terminated circulator blocks reverse RF from nearby TX"),
        f'  <rect x="44" y="140" width="84" height="44" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.6"/>',
        text(86, 166, "TX 1 PA", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        f'  <line x1="128" y1="162" x2="178" y2="162" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#e3k56-arr-teal)"/>',
        # Circulator circle
        f'  <circle cx="212" cy="162" r="30" fill="{BG}" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <path d="M 196 146 A 22 22 0 0 1 230 150" fill="none" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k56-arr-accent)"/>',
        f'  <path d="M 230 176 A 22 22 0 0 1 196 178" fill="none" stroke="{RED}" stroke-width="2" marker-end="url(#e3k56-arr-red)"/>',
        text(212, 166, "P1→2", size=9.5, weight="700", fill=INK, anchor="middle", mono=True),
        # Port 2 to Antenna / TX2 reverse
        f'  <line x1="242" y1="156" x2="322" y2="156" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k56-arr-teal)"/>',
        f'  <line x1="322" y1="170" x2="246" y2="170" stroke="{RED}" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#e3k56-arr-red)"/>',
        f'  <rect x="326" y="138" width="106" height="48" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.4"/>',
        text(379, 159, "Antenna", size=11, weight="700", fill=INK, anchor="middle"),
        text(379, 175, "(← TX 2 RF)", size=9.5, fill=RED, anchor="middle"),
        # Port 3 down to 50 ohm load
        f'  <line x1="212" y1="192" x2="212" y2="212" stroke="{RED}" stroke-width="2" marker-end="url(#e3k56-arr-red)"/>',
        f'  <rect x="148" y="214" width="128" height="24" rx="4" fill="{BG}" stroke="{RED}" stroke-width="1.2"/>',
        text(212, 230, "50 Ω Load (Absorbs)", size=10, weight="700", fill=RED, anchor="middle"),
        text(355, 224, "Stops TX IMD!", size=10.5, weight="700", fill=ACCENT, anchor="middle"),

        # 2. Top-Right: Push-Pull Amplifier
        panel(468, 72, 428, 174, "2. Push-Pull Amplifier (3-56G5)", "Symmetrical 180° pair cancels even-order harmonics"),
        f'  <rect x="498" y="132" width="118" height="36" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(557, 154, "Q1  (0° drive)", size=11, weight="700", fill=ACCENT, anchor="middle", mono=True),
        f'  <rect x="498" y="182" width="118" height="36" rx="6" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(557, 204, "Q2 (180° drive)", size=11, weight="700", fill=TEAL, anchor="middle", mono=True),
        f'  <line x1="616" y1="150" x2="660" y2="150" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k56-arr-accent)"/>',
        f'  <line x1="616" y1="200" x2="660" y2="200" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k56-arr-teal)"/>',
        # Center-tapped transformer block
        f'  <rect x="664" y="132" width="76" height="86" rx="6" fill="{BG}" stroke="{INK}" stroke-width="1.6"/>',
        text(702, 169, "CT", size=12, weight="700", fill=INK, anchor="middle"),
        text(702, 186, "Xfmr", size=11, fill=MUTED, anchor="middle"),
        f'  <rect x="756" y="144" width="120" height="62" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(816, 166, "2f, 4f, 6f", size=12, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(816, 182, "Even Harmonics", size=10, weight="700", fill=INK, anchor="middle"),
        text(816, 197, "CANCEL OUT", size=10, weight="700", fill=TEAL, anchor="middle"),

        # 3. Bottom-Left: Neutralization
        panel(24, 262, 428, 166, "3. Neutralization (3-56G2)", "Cancels unwanted internal feedback capacitance"),
        f'  <rect x="148" y="328" width="146" height="54" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(221, 353, "RF Power Amp", size=12, weight="700", fill=ACCENT, anchor="middle"),
        text(221, 370, "Stage", size=11, fill=MUTED, anchor="middle"),
        f'  <line x1="80" y1="355" x2="144" y2="355" stroke="{INK}" stroke-width="2" marker-end="url(#e3k56-arr-accent)"/>',
        f'  <line x1="294" y1="355" x2="368" y2="355" stroke="{INK}" stroke-width="2" marker-end="url(#e3k56-arr-accent)"/>',
        # Out-of-phase neutralizing capacitor feedback path
        f'  <path d="M 332 355 L 332 312 L 236 312 M 206 312 L 106 312 L 106 355" fill="none" stroke="{AMBER}" stroke-width="2"/>',
        f'  <line x1="216" y1="302" x2="216" y2="322" stroke="{AMBER}" stroke-width="2.4"/>',
        f'  <line x1="226" y1="302" x2="226" y2="322" stroke="{AMBER}" stroke-width="2.4"/>',
        text(221, 408, "Out-of-phase C_n feedback eliminates parasitic oscillations", size=10.5, weight="600", fill=AMBER, anchor="middle"),

        # 4. Bottom-Right: Spread Spectrum
        panel(468, 262, 428, 166, "4. Spread Spectrum (3-56G4, G6)", "Frequency hopping or simultaneous wideband carriers"),
        f'  <rect x="492" y="314" width="380" height="82" rx="5" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
        text(500, 326, "Freq", size=9.5, fill=MUTED),
        text(864, 391, "Time →", size=9.5, fill=MUTED, anchor="end"),
    ]

    # Hopping bars
    hops = [(512, 368, 36), (562, 332, 36), (612, 354, 36), (662, 326, 36), (712, 372, 36), (762, 342, 36), (812, 358, 36)]
    for hx, hy, hw in hops:
        parts.append(f'  <rect x="{hx}" y="{hy}" width="{hw}" height="10" rx="3" fill="{TEAL}"/>')

    parts.append(text(682, 414, "Hops in a predetermined wideband sequence (noise-like spectrum)", size=10.5, fill=INK, anchor="middle"))

    return svg_doc(
        w, h,
        "Transmitter Site Hygiene and Spread Spectrum Technologies",
        "2x2 grid showing ferrite isolator blocking TX IMD, push-pull cancelling even harmonics, neutralization stopping parasitics, and spread spectrum frequency hopping.",
        "\n".join(parts),
        marker_prefix="e3k56",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
