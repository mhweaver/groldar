"""Generate SVG diagram for Element 3 Key Topic 66: Transmission Lines."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt66" / "tx-lines-vf-stub-loss.svg"


def build() -> str:
    w, h = 920, 420
    parts = [
        text(24, 34, "Transmission Line Physics: Velocity Factor, Nitrogen, Stubs & dB Loss", size=17, weight="700"),
        text(24, 54, "Dielectric velocity factor, dry nitrogen pressurization, λ/4 shorted harmonic stub, and coax attenuation (3-66J1–3-66J6).", size=12, fill=MUTED),

        # Top-Left: Coax cutaway & VF + Nitrogen
        panel(24, 72, 428, 166, "1. Velocity Factor & Dry Nitrogen (3-66J1, J2, J3)", "Dielectric slows RF wave; nitrogen blocks moisture entry"),
        # Coax cylinder
        f'  <rect x="52" y="138" width="210" height="44" rx="6" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="1.5"/>',
        f'  <rect x="52" y="148" width="210" height="24" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1"/>',
        f'  <line x1="52" y1="160" x2="262" y2="160" stroke="{AMBER}" stroke-width="4"/>',
        text(157, 132, "Outer Shield", size=9.5, fill=MUTED, anchor="middle"),
        text(157, 198, "Dielectric sets Velocity Factor", size=10.5, weight="700", fill=ACCENT, anchor="middle"),
        text(157, 214, "VF = v_line / c  (always < 1.0)", size=10.2, fill=INK, anchor="middle", mono=True),
        # Nitrogen gauge
        f'  <circle cx="352" cy="158" r="28" fill="{BG}" stroke="{TEAL}" stroke-width="2"/>',
        f'  <line x1="352" y1="158" x2="368" y2="144" stroke="{TEAL}" stroke-width="2"/>',
        text(352, 174, "N₂", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        text(352, 200, "Dry Nitrogen Fill", size=10.2, weight="700", fill=TEAL, anchor="middle"),
        text(352, 214, "Prevents moisture", size=9.8, fill=MUTED, anchor="middle"),

        # Top-Right: 1/4-Wave Shorted Harmonic Stub
        panel(468, 72, 428, 166, "2. Shorted λ/4 Harmonic Stub (3-66J5)", "Passes fundamental f₁; absorbs even harmonics (2f₁, 4f₁)"),
        # Main line
        f'  <line x1="498" y1="142" x2="866" y2="142" stroke="{ACCENT}" stroke-width="3"/>',
        f'  <circle cx="620" cy="142" r="4" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2"/>',
        # Stub down
        f'  <line x1="620" y1="142" x2="620" y2="208" stroke="{TEAL}" stroke-width="2.6"/>',
        f'  <line x1="606" y1="208" x2="634" y2="208" stroke="{RED}" stroke-width="3"/>',
        text(552, 134, "TX In →", size=10, weight="700", fill=ACCENT, anchor="middle"),
        text(812, 134, "→ Antenna", size=10, weight="700", fill=ACCENT, anchor="middle"),
        text(620, 224, "Shorted End (λ/4 @ f₁)", size=9.6, weight="600", fill=RED, anchor="middle"),
        # Behavior boxes
        f'  <rect x="658" y="152" width="214" height="30" rx="4" fill="{BG}" stroke="{TEAL}" stroke-width="1.2"/>',
        text(765, 171, "At f₁ (λ/4): OPEN Z (passes!)", size=10, weight="700", fill=TEAL, anchor="middle"),
        f'  <rect x="658" y="190" width="214" height="30" rx="4" fill="{BG}" stroke="{RED}" stroke-width="1.2"/>',
        text(765, 209, "At 2f₁ (λ/2): SHORT (absorbs!)", size=10, weight="700", fill=RED, anchor="middle"),

        # Bottom-Left: 200-ft Coax Loss
        panel(24, 254, 428, 144, "3. 200-Foot Coax Loss Example (3-66J6)", "6 dB / 100 ft × 2 = 12 dB total loss (÷ 16 power)"),
        f'  <rect x="44" y="314" width="84" height="44" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.5"/>',
        text(86, 333, "100 W", size=12, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(86, 349, "TX Out", size=9.5, fill=MUTED, anchor="middle"),
        f'  <line x1="128" y1="336" x2="156" y2="336" stroke="{AMBER}" stroke-width="2" marker-end="url(#e3k66-arr-amber)"/>',
        f'  <rect x="160" y="314" width="144" height="44" rx="6" fill="{BG}" stroke="{AMBER}" stroke-width="1.5"/>',
        text(232, 333, "200 ft Coax", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(232, 349, "−12 dB total loss", size=9.8, fill=INK, anchor="middle", mono=True),
        f'  <line x1="304" y1="336" x2="332" y2="336" stroke="{TEAL}" stroke-width="2" marker-end="url(#e3k66-arr-teal)"/>',
        f'  <rect x="336" y="314" width="96" height="44" rx="6" fill="{BG}" stroke="{TEAL}" stroke-width="1.5"/>',
        text(384, 333, "~6.3 W", size=12, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(384, 349, "At Antenna", size=9.5, fill=MUTED, anchor="middle"),
        text(238, 381, "Step-down: 100 → 50 (−3) → 25 (−6) → 12.5 (−9) → 6.25 W (−12 dB)", size=9.8, fill=MUTED, anchor="middle", mono=True),

        # Bottom-Right: 7 dB Power Ratio
        panel(468, 254, 428, 144, "4. Quick dB Loss Reference (3-66J4)", "7 dB ≈ 5 : 1 power ratio"),
        f'  <rect x="492" y="316" width="380" height="58" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(682, 339, "5 W × 10^(−7/10)  =  5 W × 0.1995  ≈  1 W", size=11.5, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(682, 360, "Rule of thumb: 3 dB ≈ 2× | 7 dB ≈ 5× | 10 dB = 10× | 20 dB = 100×", size=10, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Transmission Line Physics: Velocity Factor, Nitrogen, Stubs and dB Loss",
        "2x2 diagram showing coaxial velocity factor and dry nitrogen pressurization, quarter-wave shorted harmonic stub, 12 dB feedline loss, and 7 dB power ratio.",
        "\n".join(parts),
        marker_prefix="e3k66",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
