"""Generate SVG diagram for Element 8 Key Topic 23: Video Detector, Video Amp & Peaking Inductors."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt23/video-detector-peaking-and-inputs.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def box(x: float, y: float, w: float, h: float, title: str, sub1: str, sub2: str = "", stroke: str = ACCENT) -> str:
    parts = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{SURFACE}" stroke="{stroke}" stroke-width="1.8"/>',
        text(x + w / 2, y + (20 if sub2 else h / 2 - 3), title, size=11.4, weight="700", fill=INK, anchor="middle"),
        text(x + w / 2, y + (36 if sub2 else h / 2 + 13), sub1, size=9.2, fill=MUTED, anchor="middle"),
    ]
    if sub2:
        parts.append(text(x + w / 2, y + 50, sub2, size=8.8, weight="600", fill=stroke, anchor="middle"))
    return "\n".join(parts)


def build() -> str:
    w, h = 880, 420
    parts = [
        text(28, 34, "RADAR Second (Diode) Detector & Broadband Video Amplifier", size=17, weight="700"),
        text(28, 54, "Signal chain location, valid control inputs vs. resolver exclusion, and series-in / shunt-out peaking inductors (8-23C1–C6)", size=10.8, fill=MUTED),

        # Top panel: Signal chain & inputs
        panel(24, 72, 832, 198, "Detector → Video Amplifier Signal Chain (8-23C1, C2, C4, C5, C6)", "Video amplifier sits between the IF amp / 2nd detector and the display to amplify weak video pulses"),

        box(44, 148, 128, 62, "IF Amplifier", "30 / 60 MHz", "Bandpass strip", ACCENT),
        f'  <line x1="172" y1="179" x2="206" y2="179" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8k23-arr-accent)"/>',

        box(210, 148, 148, 62, "Diode Detector", "2nd / Video Det.", "8-23C6", TEAL),
        f'  <line x1="358" y1="179" x2="394" y2="179" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8k23-arr-teal)"/>',

        box(398, 148, 210, 62, "Broadband Video Amp", "Amplifies weak pulses", "8-23C1, C2", AMBER),
        f'  <line x1="608" y1="179" x2="646" y2="179" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e8k23-arr-amber)"/>',

        box(650, 148, 184, 62, "Display System", "PPI / LCD Intensity", "Targets + Rings", ACCENT),

        # Valid inputs into Video Amp from top
        f'  <rect x="394" y="106" width="218" height="24" rx="5" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.2"/>',
        text(503, 122, "✓ Range • Brilliance • Contrast (C5)", size=9.2, weight="700", fill=TEAL, anchor="middle"),
        f'  <line x1="503" y1="130" x2="503" y2="146" stroke="{TEAL}" stroke-width="1.6" marker-end="url(#e8k23-arr-teal)"/>',

        # Excluded resolver diverted below
        f'  <rect x="398" y="226" width="210" height="28" rx="5" fill="{RED}" fill-opacity="0.09" stroke="{RED}" stroke-width="1.4"/>',
        text(503, 244, "✕ Resolver — NOT a Video Amp Input (C4)", size=9.1, weight="700", fill=RED, anchor="middle"),
        f'  <path d="M 608 240 L 742 240 L 742 212" fill="none" stroke="{RED}" stroke-width="1.3" stroke-dasharray="4,3" marker-end="url(#e8k23-arr-red)"/>',
        text(674, 234, "to Sweep / Deflection", size=8.4, fill=RED, anchor="middle"),

        # Bottom panel: Inductive Peaking Compensation
        panel(24, 286, 832, 112, "Inductive Peaking Compensation (8-23C3)", "Extends high-frequency response to prevent distortion of sharp radar video pulses"),

        # Series inductor on input
        f'  <rect x="48" y="340" width="224" height="44" rx="6" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="1.5"/>',
        text(160, 358, "L_series IN SERIES", size=10.6, weight="700", fill=TEAL, anchor="middle"),
        text(160, 374, "with input capacitance (C_in)", size=9.2, fill=INK, anchor="middle"),

        f'  <line x1="272" y1="362" x2="328" y2="362" stroke="{ACCENT}" stroke-width="2" marker-end="url(#e8k23-arr-accent)"/>',

        # Stage triangle
        f'  <polygon points="332,336 332,388 424,362" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="2.0"/>',
        text(364, 366, "Video", size=10.2, weight="700", fill=ACCENT, anchor="middle"),

        f'  <line x1="424" y1="362" x2="480" y2="362" stroke="{AMBER}" stroke-width="2" marker-end="url(#e8k23-arr-amber)"/>',

        # Parallel inductor on output
        f'  <rect x="484" y="340" width="224" height="44" rx="6" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.5"/>',
        text(596, 358, "L_shunt IN PARALLEL", size=10.6, weight="700", fill=AMBER, anchor="middle"),
        text(596, 374, "with output capacitance (C_out)", size=9.2, fill=INK, anchor="middle"),

        text(780, 358, "Crisp pulse", size=9.8, weight="700", fill=TEAL, anchor="middle"),
        text(780, 374, "edges preserved", size=9.0, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "RADAR Second Detector and Broadband Video Amplifier",
        "Signal chain from IF amp through diode 2nd detector and broadband video amplifier to display, showing valid control inputs, resolver exclusion, and series-in/shunt-out peaking inductors.",
        "\n".join(parts),
        marker_prefix="e8k23",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
