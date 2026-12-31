"""Generate SVG diagram for Element 3 Key Topic 41: Receiver Dynamic Range & Noise Floor."""

from pathlib import Path
from style import (
    ACCENT, AMBER, BG, GRID, INK, MUTED, RED, SURFACE, TEAL,
    panel, svg_doc, text,
)

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e3-kt41" / "receiver-dynamic-range-and-noise.svg"


def build() -> str:
    w, h = 920, 440
    parts = [
        text(24, 34, "Receiver Noise Floor, Dynamic Range & Adjacent-Channel Desensitizing", size=17, weight="700"),
        text(24, 54, "Front-end noise figure dominates overall sensitivity; strong nearby signals compress gain and raise the noise floor.", size=12, fill=MUTED),

        # Left panel: Dynamic Range & Desense
        panel(24, 72, 520, 344, "1. Dynamic Range & Desensitizing", "Span between Minimum Discernible Signal (MDS) and overload ceiling"),

        # dBm scale axis
        '<line x1="88" y1="138" x2="88" y2="376" stroke="' + MUTED + '" stroke-width="1.6"/>',
        text(78, 146, "0 dBm", size=11, fill=MUTED, anchor="end", mono=True),
        text(78, 224, "−60 dBm", size=11, fill=MUTED, anchor="end", mono=True),
        text(78, 302, "−100 dBm", size=11, fill=MUTED, anchor="end", mono=True),
        text(78, 372, "−130 dBm", size=11, fill=MUTED, anchor="end", mono=True),

        # Top ceiling line
        f'<line x1="88" y1="142" x2="520" y2="142" stroke="{RED}" stroke-width="2" stroke-dasharray="6,4"/>',
        text(100, 134, "Overload / 1 dB Compression Ceiling (Largest Tolerable Signal)", size=11, weight="600", fill=RED),

        # Bottom MDS / Noise floor line
        f'<line x1="88" y1="366" x2="520" y2="366" stroke="{TEAL}" stroke-width="2"/>',
        text(100, 384, "Noise Floor / MDS — Limits Sensitivity (3-41F1)", size=11, weight="600", fill=TEAL),

        # Dynamic Range bracket
        f'<line x1="122" y1="146" x2="122" y2="362" stroke="{ACCENT}" stroke-width="2.5" marker-start="url(#e3k41-arr-accent)" marker-end="url(#e3k41-arr-accent)"/>',
        f'<rect x="132" y="232" width="128" height="44" rx="6" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.2"/>',
        text(196, 250, "Dynamic Range", size=12, weight="700", fill=ACCENT, anchor="middle"),
        text(196, 266, "(dB)  [3-41F6]", size=10.5, fill=MUTED, anchor="middle"),

        # Spectrum inset: normal weak signal vs desensed
        f'<rect x="278" y="160" width="234" height="192" rx="6" fill="{BG}" stroke="{GRID}" stroke-width="1.1"/>',
        text(395, 178, "Adjacent-Channel Desense", size=11.5, weight="700", fill=INK, anchor="middle"),
        # Noise baseline normal
        f'<line x1="292" y1="322" x2="498" y2="322" stroke="{TEAL}" stroke-width="1.5"/>',
        # Weak desired signal
        f'<path d="M 332 322 L 338 258 L 344 322" fill="none" stroke="{TEAL}" stroke-width="2.2"/>',
        text(338, 250, "Desired", size=10, weight="600", fill=TEAL, anchor="middle"),
        text(338, 262, "(weak)", size=9.5, fill=MUTED, anchor="middle"),

        # Strong adjacent signal
        f'<path d="M 432 322 L 444 194 L 456 322" fill="none" stroke="{RED}" stroke-width="2.5"/>',
        text(444, 188, "Strong Nearby", size=9.5, weight="700", fill=RED, anchor="middle"),
        text(444, 336, "f_adj", size=10, fill=RED, anchor="middle", mono=True),
        text(338, 336, "f_0", size=10, fill=TEAL, anchor="middle", mono=True),

        # Raised effective noise floor due to desense
        f'<line x1="292" y1="276" x2="498" y2="276" stroke="{AMBER}" stroke-width="2" stroke-dasharray="5,3"/>',
        text(395, 294, "Raised Noise / Gain Compression", size=10, weight="600", fill=AMBER, anchor="middle"),
        text(395, 307, "Desensitizing (3-41F2, 3-41F3)", size=9.5, fill=MUTED, anchor="middle"),

        # Right panel: Front-End Noise Figure Dominance (Friis concept)
        panel(562, 72, 334, 344, "2. Front-End Noise Figure Dominance", "First stage sets the receiver's noise floor (3-41F4/F5)"),

        # Stage 1 box
        f'<rect x="588" y="136" width="282" height="58" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="2.2"/>',
        text(729, 159, "Stage 1: RF Amplifier / LNA", size=12.5, weight="700", fill=TEAL, anchor="middle"),
        text(729, 178, "Low NF, sufficient gain → DOMINATES", size=11, fill=INK, anchor="middle"),

        f'<line x1="729" y1="194" x2="729" y2="218" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k41-arr-accent)"/>',

        # Stage 2 box
        f'<rect x="588" y="220" width="282" height="50" rx="7" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.4"/>',
        text(729, 241, "Stage 2: Mixer", size=12, weight="600", fill=INK, anchor="middle"),
        text(729, 259, "Noise reduced by Stage 1 gain", size=10.5, fill=MUTED, anchor="middle"),

        f'<line x1="729" y1="270" x2="729" y2="292" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e3k41-arr-accent)"/>',

        # Stage 3 box
        f'<rect x="588" y="294" width="282" height="46" rx="7" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.4"/>',
        text(729, 314, "Stage 3: IF Strip & Detector", size=12, weight="600", fill=INK, anchor="middle"),
        text(729, 330, "Minimal impact on total NF", size=10.5, fill=MUTED, anchor="middle"),

        # Summary callout
        f'<rect x="588" y="354" width="282" height="46" rx="6" fill="{BG}" stroke="{ACCENT}" stroke-width="1.1"/>',
        text(729, 373, "NF_total = F1 + (F2−1)/G1 + (F3−1)/(G1·G2)", size=10.5, weight="700", fill=ACCENT, anchor="middle", mono=True),
        text(729, 390, "Later stages divided by cumulative earlier gain", size=10, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Receiver Noise Floor, Dynamic Range, and Desensitizing",
        "Diagram showing receiver dynamic range between MDS and overload ceiling, adjacent-channel desensitizing, and why the first RF stage dominates noise figure.",
        "\n".join(parts),
        marker_prefix="e3k41",
    )


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
