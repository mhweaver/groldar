"""Generate SVG diagram for Element 8 Key Topic 40: Transmission Lines."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt40/tx-line-z0-vswr-and-drain.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 420
    parts = [
        text(28, 34, "Transmission Line Engineering: Z₀, VSWR, Shielding & Drainage", size=17, weight="700"),
        text(28, 54, "Characteristic impedance (8-40E2, E4), standing waves & VSWR tools (8-40E1, E5), shielding (8-40E3), and elbow drain (8-40E6)", size=10.5, fill=MUTED),

        # Panel 1: Characteristic Impedance
        panel(24, 72, 416, 158, "1. Characteristic Impedance Z₀ (8-40E2, E4)", "Geometry-dependent; completely independent of line length"),
        f'  <rect x="40" y="124" width="384" height="30" rx="5" fill="{ACCENT}" fill-opacity="0.10" stroke="{ACCENT}" stroke-width="1.2"/>',
        text(232, 144, "Z₀ = √(L / C) = √(250 µH / 1000 pF) = 500 Ω", size=11.5, weight="700", fill=ACCENT, anchor="middle", mono=True),
        # Cut cable in half
        f'  <rect x="64" y="176" width="132" height="22" rx="4" fill="{CORE}" fill-opacity="0.5" stroke="{CORE_STROKE}" stroke-width="1.4"/>',
        text(130, 191, "72 Ω Left Half", size=10, weight="700", fill=INK, anchor="middle"),
        f'  <line x1="214" y1="168" x2="214" y2="206" stroke="{RED}" stroke-width="1.8" stroke-dasharray="4,3"/>',
        text(214, 166, "Cut!", size=8.8, weight="700", fill=RED, anchor="middle"),
        f'  <rect x="232" y="176" width="132" height="22" rx="4" fill="{CORE}" fill-opacity="0.5" stroke="{CORE_STROKE}" stroke-width="1.4"/>',
        text(298, 191, "72 Ω Right Half", size=10, weight="700", fill=INK, anchor="middle"),
        text(232, 218, "Cutting a 72 Ω line in half leaves BOTH halves at 72 Ω (8-40E4)", size=9.2, weight="600", fill=TEAL, anchor="middle"),

        # Panel 2: Standing Waves & VSWR Tools
        panel(460, 72, 416, 158, "2. Standing Waves & VSWR Tools (8-40E1, E5)", "Mismatched load reflects power back toward transmitter"),
        # Forward + Reflected sine waves
        f'  <line x1="484" y1="150" x2="652" y2="150" stroke="{GRID}" stroke-width="1.2"/>',
        f'  <path d="M 484 150 Q 505 118 526 150 T 568 150 T 610 150 T 652 150" fill="none" stroke="{ACCENT}" stroke-width="2.2"/>',
        f'  <path d="M 484 150 Q 505 170 526 150 T 568 150 T 610 150 T 652 150" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="4,3"/>',
        text(568, 190, "Standing wave = energy NOT", size=9.2, weight="600", fill=RED, anchor="middle"),
        text(568, 203, "absorbed by load (8-40E5)", size=9.2, fill=MUTED, anchor="middle"),
        # Measurement tool list
        f'  <rect x="668" y="122" width="192" height="90" rx="6" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="1.2"/>',
        text(764, 140, "Microwave VSWR Tools", size=9.8, weight="700", fill=TEAL, anchor="middle"),
        text(682, 160, "✓ Dual directional coupler", size=9.4, fill=INK, weight="600"),
        text(682, 178, "✓ Power meter", size=9.4, fill=INK, weight="600"),
        text(682, 196, "✓ Network analyzer (8-40E1)", size=9.4, fill=INK, weight="600"),

        # Panel 3: Shielding & Termination
        panel(24, 246, 416, 150, "3. Shielding & Proper Termination (8-40E3)", "Prevents pulsed radar energy radiating into ship comms"),
        f'  <rect x="52" y="308" width="136" height="28" rx="5" fill="{RED}" fill-opacity="0.12" stroke="{RED}" stroke-width="1.3"/>',
        text(120, 326, "Unshielded / Open", size=9.8, weight="700", fill=RED, anchor="middle"),
        # Radiated squiggles
        f'  <path d="M 196 312 Q 214 300 228 312 T 260 312" fill="none" stroke="{RED}" stroke-width="1.8" marker-end="url(#e8e40-arr-red)"/>',
        f'  <path d="M 196 330 Q 214 342 228 330 T 260 330" fill="none" stroke="{RED}" stroke-width="1.8" marker-end="url(#e8e40-arr-red)"/>',
        f'  <rect x="270" y="304" width="144" height="36" rx="5" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.3"/>',
        text(342, 320, "Ship Comm RX", size=9.8, weight="700", fill=AMBER, anchor="middle"),
        text(342, 333, "Interference!", size=9.2, fill=RED, anchor="middle"),
        text(232, 374, "Improper shielding/termination causes receiver interference", size=9.4, weight="600", fill=INK, anchor="middle"),

        # Panel 4: Horizontal Waveguide Drain Hole
        panel(460, 246, 416, 150, "4. Horizontal Waveguide Drainage (8-40E6)", "Prevent trapped moisture inside low-point bends"),
        # Sloped horizontal waveguide
        f'  <path d="M 508 308 L 728 324 L 728 364 L 700 364 L 700 342 L 508 328 Z" fill="{CORE}" fill-opacity="0.5" stroke="{CORE_STROKE}" stroke-width="1.6"/>',
        # Slope arrow
        f'  <line x1="530" y1="300" x2="680" y2="311" stroke="{TEAL}" stroke-width="1.5" marker-end="url(#e8e40-arr-teal)"/>',
        text(606, 297, "Slope gently down", size=9, weight="700", fill=TEAL, anchor="middle"),
        # Drain hole at lowest point
        f'  <circle cx="714" cy="364" r="3" fill="{BG if False else ACCENT}"/>',
        f'  <path d="M 714 369 Q 711 378 714 382 Q 717 378 714 369 Z" fill="{ACCENT}"/>',
        text(738, 354, "Drain hole at", size=9.2, weight="700", fill=ACCENT),
        text(738, 367, "lowest elbow point", size=9.2, weight="700", fill=ACCENT),
        text(738, 380, "(8-40E6)", size=8.8, fill=MUTED),
    ]
    return svg_doc(
        w, h,
        "Transmission Line Engineering: Z0, VSWR, Shielding, and Waveguide Drainage",
        "Four-panel technical diagram covering characteristic impedance formula and length independence, standing waves and microwave VSWR tools, shielding interference, and waveguide elbow drain hole.",
        "\n".join(parts),
        marker_prefix="e8e40",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
