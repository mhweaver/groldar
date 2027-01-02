"""Generate SVG diagram for Element 8 Key Topic 43: Waveguides-2."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt43/waveguide-rotary-joint-bend-and-fields.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 420
    parts = [
        text(28, 34, "Waveguide Installation: Rotary Joint, Bends, Fields & Coupling", size=17, weight="700"),
        text(28, 54, "Rotary joint & >2\" X-band bend (8-43E1, E3), TE₁₀ fields (8-43E5), low resistive loss (8-43E2, E6), and coupling (8-43E4)", size=10.5, fill=MUTED),

        # Panel 1: Rotary Joint & Bend Radius
        panel(24, 72, 416, 158, "1. Rotary Joint & X-Band Bend (8-43E1, E3)", "Smooth bend into spinning antenna array"),
        # Waveguide sweeping bend
        f'  <path d="M 76 196 L 160 196 Q 214 196 214 150 L 214 132" fill="none" stroke="{CORE_STROKE}" stroke-width="18" stroke-linecap="butt"/>',
        f'  <path d="M 76 196 L 160 196 Q 214 196 214 150 L 214 132" fill="none" stroke="{SURFACE}" stroke-width="10" stroke-linecap="butt"/>',
        # Rotary joint collar
        f'  <rect x="190" y="122" width="48" height="22" rx="4" fill="{TEAL}" fill-opacity="0.22" stroke="{TEAL}" stroke-width="1.6"/>',
        # Antenna bar
        f'  <rect x="148" y="110" width="132" height="10" rx="3" fill="{ACCENT}"/>',
        text(248, 136, "Rotary Joint (8-43E1)", size=9.4, weight="700", fill=TEAL),
        text(248, 150, "Stationary guide → rotating array", size=8.8, fill=MUTED),
        text(248, 180, "X-Band Bend Radius (8-43E3):", size=9.4, weight="700", fill=AMBER),
        text(248, 194, "Greater than 2 inches", size=10, weight="700", fill=INK),

        # Panel 2: TE10 Cross-Section Fields
        panel(460, 72, 416, 158, "2. TE₁₀ Field Distribution (8-43E5)", "Cross-section showing E-field center & H_z at side walls"),
        f'  <rect x="536" y="128" width="264" height="68" rx="3" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="2.2"/>',
        # E-field vertical arrows tallest in center
        f'  <line x1="600" y1="190" x2="600" y2="154" stroke="{ACCENT}" stroke-width="1.5" marker-end="url(#e8e43-arr-accent)"/>',
        f'  <line x1="634" y1="190" x2="634" y2="140" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8e43-arr-accent)"/>',
        f'  <line x1="668" y1="190" x2="668" y2="134" stroke="{ACCENT}" stroke-width="2.4" marker-end="url(#e8e43-arr-accent)"/>',
        f'  <line x1="702" y1="190" x2="702" y2="140" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8e43-arr-accent)"/>',
        f'  <line x1="736" y1="190" x2="736" y2="154" stroke="{ACCENT}" stroke-width="1.5" marker-end="url(#e8e43-arr-accent)"/>',
        # Highlighted H-field bars along left & right edges
        f'  <rect x="542" y="134" width="16" height="56" rx="2" fill="{AMBER}" fill-opacity="0.32" stroke="{AMBER}" stroke-width="1.4"/>',
        f'  <rect x="778" y="134" width="16" height="56" rx="2" fill="{AMBER}" fill-opacity="0.32" stroke="{AMBER}" stroke-width="1.4"/>',
        text(516, 165, "H_z max", size=8.6, weight="700", fill=AMBER, anchor="end"),
        text(814, 165, "H_z max", size=8.6, weight="700", fill=AMBER),
        text(668, 214, "Longitudinal H_z peaks at side walls (|H| shifts center > √2·f_c)", size=9.0, weight="700", fill=AMBER, anchor="middle"),

        # Panel 3: Low Resistive Loss
        panel(24, 246, 416, 150, "3. Why Waveguide Beats Coax (8-43E2, E6)", "Large inner surface area lowers microwave skin-effect loss"),
        # Coax tiny center wire
        f'  <circle cx="122" cy="330" r="24" fill="{CORE}" fill-opacity="0.2" stroke="{CORE_STROKE}" stroke-width="2"/>',
        f'  <circle cx="122" cy="330" r="4" fill="{RED}"/>',
        text(122, 372, "Coax: tiny center wire", size=9, weight="600", fill=RED, anchor="middle"),
        text(204, 334, "vs.", size=11, weight="700", fill=MUTED, anchor="middle"),
        # Large rectangular waveguide perimeter
        f'  <rect x="242" y="306" width="150" height="48" rx="3" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="3.2"/>',
        text(317, 334, "Huge inner wall area", size=9.2, weight="700", fill=TEAL, anchor="middle"),
        text(317, 372, "Very small resistive loss (8-43E2, E6)", size=9, weight="700", fill=TEAL, anchor="middle"),

        # Panel 4: Coupling Methods Checklist
        panel(460, 246, 416, 150, "4. Waveguide Coupling Methods (8-43E4)", "Identify which coupling method is NOT used"),
        text(494, 314, "✓  Voltage probe (E-field)", size=10.5, weight="600", fill=TEAL),
        text(494, 338, "✓  Current loop (H-field)", size=10.5, weight="600", fill=TEAL),
        text(494, 362, "✓  Aperture / window (slot)", size=10.5, weight="600", fill=TEAL),
        f'  <rect x="676" y="302" width="176" height="68" rx="6" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.5"/>',
        text(764, 328, "✗ NOT Used:", size=10.2, weight="700", fill=RED, anchor="middle"),
        text(764, 348, "Coupling Capacitance", size=10, weight="700", fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Waveguide Rotary Joint, Bend Radius, TE10 Fields, and Coupling",
        "Four-panel engineering graphic showing a waveguide rotary joint and X-band bend radius, TE10 field distribution, low resistive loss versus coax, and valid coupling methods.",
        "\n".join(parts),
        marker_prefix="e8e43",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
