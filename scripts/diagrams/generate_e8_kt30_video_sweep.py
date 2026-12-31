"""Generate SVG diagram for Element 8 Key Topic 30: Video Amplifiers & Sweep Circuits."""

from pathlib import Path
from style import ACCENT, AMBER, CORE, CORE_STROKE, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt30/video-vs-sweep-crt-paths.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def box(x, y, w, h, title, sub="", stroke=ACCENT, fill_op=0.08):
    lines = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{stroke}" fill-opacity="{fill_op}" stroke="{stroke}" stroke-width="1.6"/>',
        text(x + w / 2, y + (22 if sub else h / 2 + 4), title, size=10.8, weight="700", fill=INK, anchor="middle"),
    ]
    if sub:
        lines.append(text(x + w / 2, y + 39, sub, size=8.8, fill=MUTED, anchor="middle"))
    return "\n".join(lines)


def build() -> str:
    w, h = 900, 410
    parts = [
        text(28, 34, "Parallel CRT Display Drive: Video Path vs. Sweep Path", size=17, weight="700"),
        text(28, 54, "Composite video drives the CRT cathode (brightness) while sweep amplifier drives 2 deflection coils (beam position) (8-30D1–D6)", size=10.3, fill=MUTED),

        # Upper Track background
        panel(24, 72, 608, 150, "Upper Track — VIDEO (Brightness Control)", "3 inputs combined into composite video → CRT cathode (8-30D1, D2, D6)"),
        # 3 valid inputs
        f'  <rect x="40" y="122" width="168" height="24" rx="4" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-width="1.2"/>',
        text(124, 138, "✓ Low-Level Video (8-30D1)", size=9.2, weight="600", fill=TEAL, anchor="middle"),
        f'  <rect x="40" y="152" width="168" height="24" rx="4" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-width="1.2"/>',
        text(124, 168, "✓ Fixed Range Rings", size=9.2, weight="600", fill=TEAL, anchor="middle"),
        f'  <rect x="40" y="182" width="168" height="24" rx="4" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-width="1.2"/>',
        text(124, 198, "✓ Variable Range Rings", size=9.2, weight="600", fill=TEAL, anchor="middle"),

        # Arrows from inputs to Video Amp
        f'  <line x1="208" y1="134" x2="254" y2="152" stroke="{TEAL}" stroke-width="1.5" marker-end="url(#e8d30-arr-teal)"/>',
        f'  <line x1="208" y1="164" x2="254" y2="164" stroke="{TEAL}" stroke-width="1.5" marker-end="url(#e8d30-arr-teal)"/>',
        f'  <line x1="208" y1="194" x2="254" y2="176" stroke="{TEAL}" stroke-width="1.5" marker-end="url(#e8d30-arr-teal)"/>',

        box(258, 134, 164, 60, "Video Amplifier", "Composite video (8-30D6)", stroke=ACCENT),

        # Excluded resolver callout
        f'  <rect x="444" y="176" width="174" height="36" rx="5" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.3" stroke-dasharray="4,2"/>',
        text(531, 191, "✗ Resolver Signal", size=9.2, weight="700", fill=RED, anchor="middle"),
        text(531, 205, "NOT a video input (8-30D2)", size=8.4, fill=RED, anchor="middle"),

        # Arrow from Video Amp to CRT cathode
        f'  <line x1="422" y1="156" x2="674" y2="156" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e8d30-arr-accent)"/>',
        text(531, 146, "Composite Video → Cathode", size=9.0, weight="700", fill=ACCENT, anchor="middle"),

        # Lower Track background
        panel(24, 236, 608, 150, "Lower Track — SWEEP (Beam Position Control)", "Sweep generator drives sweep amp → 2 orthogonal deflection coils (8-30D3–D5)"),
        box(40, 294, 138, 56, "Synchronizer", "& Antenna Resolver", stroke=AMBER),
        f'  <line x1="178" y1="322" x2="212" y2="322" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e8d30-arr-amber)"/>',
        box(216, 294, 164, 56, "Sweep Generator", "Drive signal (8-30D5)", stroke=TEAL),
        f'  <line x1="380" y1="322" x2="414" y2="322" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8d30-arr-teal)"/>',
        box(418, 294, 168, 56, "Sweep Amplifier", "Drives coils (8-30D3)", stroke=ACCENT),
        # Output arrow to deflection yoke
        f'  <path d="M 586 322 L 694 322 L 694 252" fill="none" stroke="{ACCENT}" stroke-width="2.2" marker-end="url(#e8d30-arr-accent)"/>',
        text(644, 338, "X & Y Current", size=8.8, weight="600", fill=ACCENT, anchor="middle"),

        # Right panel: CRT cutaway
        panel(648, 72, 228, 314, "CRT Display Tube", "Where both tracks meet"),
        f'  <path d="M 672 206 L 734 206 L 806 146 L 842 146 L 842 290 L 806 290 L 734 234 L 672 234 Z" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="2"/>',
        # Cathode inside neck
        f'  <rect x="676" y="213" width="22" height="14" rx="2" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="1"/>',
        f'  <line x1="687" y1="156" x2="687" y2="210" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8d30-arr-accent)"/>',
        text(712, 198, "Cathode", size=8.8, weight="700", fill=ACCENT),
        # 2 Deflection coils (X & Y yoke)
        f'  <rect x="716" y="192" width="28" height="14" rx="3" fill="{AMBER}" fill-opacity="0.35" stroke="{AMBER}" stroke-width="1.5"/>',
        f'  <rect x="716" y="234" width="28" height="14" rx="3" fill="{AMBER}" fill-opacity="0.35" stroke="{AMBER}" stroke-width="1.5"/>',
        text(762, 316, "2 Deflection Coils", size=10.2, weight="700", fill=AMBER, anchor="middle"),
        text(762, 332, "X & Y Yoke Around Neck", size=8.8, fill=MUTED, anchor="middle"),
        text(762, 347, "(8-30D4)", size=9.0, weight="700", fill=INK, anchor="middle", mono=True),
        # Electron beam sweeping
        f'  <line x1="698" y1="220" x2="836" y2="178" stroke="{TEAL}" stroke-width="2" stroke-dasharray="4,2"/>',
        f'  <line x1="698" y1="220" x2="836" y2="262" stroke="{TEAL}" stroke-width="1.2" stroke-dasharray="3,3" opacity="0.5"/>',
        f'  <line x1="842" y1="148" x2="842" y2="288" stroke="{TEAL}" stroke-width="4"/>',
        text(808, 134, "PPI Screen", size=8.8, weight="600", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Parallel CRT Display Drive Architecture: Video vs. Sweep",
        "Dual-track schematic separating the Video Amplifier path (3 valid inputs, no resolver, composite video to CRT cathode) from the Sweep Generator/Amplifier path driving 2 CRT deflection coils.",
        "\n".join(parts),
        marker_prefix="e8d30",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
