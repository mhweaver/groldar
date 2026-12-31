"""Generate SVG diagram for Element 8 Key Topic 42: Waveguides-1."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt42/waveguide-theory-and-stripline.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 410
    parts = [
        text(28, 34, "Microwave Guides: Hollow Waveguide & Stripline", size=17, weight="700"),
        text(28, 54, "Brass/aluminum/copper tube, skin effect, λ/4 stubs & J-hook probe (8-42E1, E3–E6) vs. stripline (8-42E2)", size=10.5, fill=MUTED),

        # Left Panel: Hollow Rectangular Waveguide
        panel(24, 72, 476, 314, "1. Hollow Rectangular Waveguide (8-42E1, E3–E6)", "Brass, aluminum, or copper — lower transmission losses than other feedlines"),
        # Waveguide tube
        f'  <rect x="66" y="168" width="388" height="84" rx="4" fill="{CORE}" fill-opacity="0.22" stroke="{CORE_STROKE}" stroke-width="2.5"/>',
        # Inner skin-effect glow lines
        f'  <line x1="68" y1="173" x2="452" y2="173" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="7,3"/>',
        f'  <line x1="68" y1="247" x2="452" y2="247" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="7,3"/>',
        # EM wave inside
        f'  <path d="M 80 210 Q 112 180 144 210 T 208 210 T 272 210 T 336 210 T 400 210" fill="none" stroke="{ACCENT}" stroke-width="2.4"/>',
        f'  <line x1="120" y1="210" x2="364" y2="210" stroke="{ACCENT}" stroke-width="1.2" stroke-dasharray="3,3" marker-end="url(#e8e42-arr-accent)"/>',
        # Quarter-wave stub indicator on top
        f'  <rect x="176" y="138" width="44" height="30" rx="2" fill="{AMBER}" fill-opacity="0.16" stroke="{AMBER}" stroke-width="1.5"/>',
        text(198, 157, "λ/4", size=10, weight="700", fill=AMBER, anchor="middle", mono=True),
        text(198, 130, "Shorted Stub (8-42E3)", size=8.8, weight="600", fill=AMBER, anchor="middle"),
        # J-Hook probe extracting signal
        f'  <path d="M 380 168 L 380 220 Q 380 232 368 232 Q 356 232 356 218" fill="none" stroke="{AMBER}" stroke-width="2.8" stroke-linecap="round"/>',
        text(392, 148, "J-Hook Probe", size=9.2, weight="700", fill=AMBER),
        text(392, 160, "extracts signal (8-42E6)", size=8.6, fill=MUTED),
        # Annotations bottom
        f'  <rect x="44" y="274" width="436" height="92" rx="6" fill="{ACCENT}" fill-opacity="0.06" stroke="{GRID}" stroke-width="1"/>',
        text(60, 296, "• Materials (8-42E1): Brass, Aluminum, or Copper", size=9.8, weight="600", fill=INK),
        text(60, 316, "• Advantage (8-42E4): Lower transmission losses than coax/twin-lead", size=9.8, weight="600", fill=TEAL),
        text(60, 336, "• Propagation (8-42E5): Movement of electromagnetic (EM) field", size=9.8, weight="600", fill=ACCENT),
        text(60, 356, "• Theory (8-42E3): Skin effect + 1/4-wavelength shorted stubs", size=9.8, weight="600", fill=AMBER),

        # Right Panel: Stripline vs Microstrip
        panel(516, 72, 360, 314, "2. Stripline vs. Microstrip (8-42E2)", "PCB microwave transmission-line cross-sections"),
        # Stripline (highlighted)
        text(696, 134, "STRIPLINE (8-42E2)", size=10.5, weight="700", fill=TEAL, anchor="middle"),
        f'  <rect x="566" y="144" width="260" height="10" fill="{CORE_STROKE}"/>',
        f'  <rect x="566" y="154" width="260" height="44" fill="{TEAL}" fill-opacity="0.10" stroke="{GRID}" stroke-width="1"/>',
        f'  <rect x="656" y="170" width="80" height="12" rx="2" fill="{AMBER}"/>',
        f'  <rect x="566" y="198" width="260" height="10" fill="{CORE_STROKE}"/>',
        text(696, 226, "Center conductor sandwiched BETWEEN", size=9.4, weight="700", fill=INK, anchor="middle"),
        text(696, 240, "top & bottom parallel ground planes", size=9.4, weight="700", fill=TEAL, anchor="middle"),

        # Contrast divider
        f'  <line x1="546" y1="262" x2="846" y2="262" stroke="{GRID}" stroke-width="1.2" stroke-dasharray="4,3"/>',

        # Microstrip inset
        text(696, 286, "Microstrip (Contrast Only)", size=9.8, weight="700", fill=MUTED, anchor="middle"),
        f'  <rect x="656" y="298" width="80" height="10" rx="2" fill="{ACCENT}"/>',
        f'  <rect x="586" y="308" width="220" height="30" fill="{CORE}" fill-opacity="0.25" stroke="{GRID}" stroke-width="1"/>',
        f'  <rect x="586" y="338" width="220" height="10" fill="{CORE_STROKE}"/>',
        text(696, 366, "Trace on top; only ONE ground plane underneath", size=9.2, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Hollow Rectangular Waveguide and Stripline Cross-Section",
        "Cutaway rectangular waveguide illustrating EM field propagation, skin effect, quarter-wave stub, and J-hook probe contrasted with stripline and microstrip PCB cross-sections.",
        "\n".join(parts),
        marker_prefix="e8e42",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
