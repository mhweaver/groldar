"""Generate SVG diagram for Element 8 Key Topic 19: Shipboard Microwave RADAR Receiver Architecture."""

from pathlib import Path
from style import ACCENT, AMBER, GRID, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt19/radar-receiver-architecture.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def box(x: float, y: float, w: float, h: float, title: str, sub1: str, sub2: str = "", stroke: str = ACCENT) -> str:
    parts = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{SURFACE}" stroke="{stroke}" stroke-width="1.8"/>',
        text(x + w / 2, y + (21 if sub2 else h / 2 - 3), title, size=11.4, weight="700", fill=INK, anchor="middle"),
        text(x + w / 2, y + (37 if sub2 else h / 2 + 13), sub1, size=9.2, fill=MUTED, anchor="middle"),
    ]
    if sub2:
        parts.append(text(x + w / 2, y + 51, sub2, size=8.9, weight="600", fill=stroke, anchor="middle"))
    return "\n".join(parts)


def build() -> str:
    w, h = 880, 440
    parts = [
        text(28, 34, "Shipboard Microwave RADAR Receiver Architecture", size=17, weight="700"),
        text(28, 54, "Superheterodyne chain, no front-end RF power amp, log-IF compression, video amp to display, and digital decision logic (8-19C1–C6)", size=10.8, fill=MUTED),

        panel(24, 72, 832, 198, "Superheterodyne Microwave Receiver Signal Chain (8-19C3)", "Similar to microwave receivers — weak echoes go directly into the mixer without front-end RF power amplification"),

        # Main chain
        box(42, 134, 108, 66, "Duplexer /", "TR Cell", "Echoes in", TEAL),
        # No RF Power Amp red dashed badge above gap
        f'  <rect x="160" y="134" width="114" height="66" rx="7" fill="{RED}" fill-opacity="0.07" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5,3"/>',
        text(217, 154, "✕ NO RF", size=10.5, weight="700", fill=RED, anchor="middle"),
        text(217, 170, "Power Amp", size=10.2, weight="700", fill=RED, anchor="middle"),
        text(217, 187, "8-19C1, C6", size=8.9, weight="600", fill=RED, anchor="middle"),

        box(286, 134, 114, 66, "Crystal Mixer", "1st Detector", "LO + RF → IF", ACCENT),
        box(420, 134, 134, 66, "Logarithmic IF", "Cannot saturate!", "8-19C2", TEAL),
        box(574, 134, 104, 66, "Video", "Detector", "2nd Detector", ACCENT),
        box(698, 134, 140, 66, "Video Amp →", "PPI / LCD Display", "8-19C4", AMBER),

        # Arrows
        f'  <line x1="150" y1="167" x2="158" y2="167" stroke="{TEAL}" stroke-width="1.7" marker-end="url(#e8k19-arr-teal)"/>',
        f'  <line x1="274" y1="167" x2="284" y2="167" stroke="{ACCENT}" stroke-width="1.7" marker-end="url(#e8k19-arr-accent)"/>',
        f'  <line x1="400" y1="167" x2="418" y2="167" stroke="{ACCENT}" stroke-width="1.7" marker-end="url(#e8k19-arr-accent)"/>',
        f'  <line x1="554" y1="167" x2="572" y2="167" stroke="{TEAL}" stroke-width="1.7" marker-end="url(#e8k19-arr-teal)"/>',
        f'  <line x1="678" y1="167" x2="696" y2="167" stroke="{AMBER}" stroke-width="1.7" marker-end="url(#e8k19-arr-amber)"/>',

        # LO feed below Mixer
        box(286, 214, 114, 40, "Local Osc.", "Klystron / Gunn", "", MUTED),
        f'  <line x1="343" y1="214" x2="343" y2="202" stroke="{ACCENT}" stroke-width="1.5" marker-end="url(#e8k19-arr-accent)"/>',

        # Notes below chain
        text(487, 224, "Compresses huge clutter,", size=9.2, fill=TEAL, anchor="middle"),
        text(487, 238, "preserves weak echoes", size=9.2, fill=MUTED, anchor="middle"),
        text(768, 224, "Sends video signals", size=9.2, fill=AMBER, anchor="middle"),
        text(768, 238, "to display system", size=9.2, fill=MUTED, anchor="middle"),

        # Bottom panel: Analog vs Digital Decision Circuitry
        panel(24, 286, 832, 130, "Analog vs. Digital Receiver: Decision Circuitry (8-19C5)", "Modern digital radar receivers pass noisy echo waves through a threshold comparator to output crisp ON / OFF binary pulses"),

        # Analog noisy wave box
        f'  <rect x="44" y="340" width="230" height="62" rx="6" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.3"/>',
        f'  <line x1="56" y1="382" x2="262" y2="382" stroke="{GRID}" stroke-width="1"/>',
        f'  <line x1="56" y1="362" x2="262" y2="362" stroke="{AMBER}" stroke-width="1.1" stroke-dasharray="4,3"/>',
        f'  <path d="M56 382 L72 379 L80 385 L92 378 L104 384 L112 374 L122 349 L132 376 L144 383 L156 377 L170 385 L182 378 L194 345 L206 379 L220 383 L236 376 L248 384 L260 380" fill="none" stroke="{ACCENT}" stroke-width="2"/>',
        text(159, 396, "Noisy Analog Echo + Clutter", size=9.0, fill=MUTED, anchor="middle"),
        text(258, 358, "Thresh", size=7.8, fill=AMBER, anchor="end"),

        f'  <line x1="276" y1="371" x2="318" y2="371" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e8k19-arr-accent)"/>',

        # Decision circuitry block
        box(322, 340, 212, 62, "Decision Circuitry", "Threshold Comparator", "Analog → Binary ON/OFF", AMBER),

        f'  <line x1="536" y1="371" x2="578" y2="371" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e8k19-arr-teal)"/>',

        # Clean digital pulse output
        f'  <rect x="582" y="340" width="254" height="62" rx="6" fill="{TEAL}" fill-opacity="0.06" stroke="{TEAL}" stroke-width="1.4"/>',
        f'  <path d="M600 382 L658 382 L658 350 L682 350 L682 382 L738 382 L738 350 L762 350 L762 382 L818 382" fill="none" stroke="{TEAL}" stroke-width="2.4"/>',
        text(670, 346, "1", size=9.0, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(750, 346, "1", size=9.0, weight="700", fill=TEAL, anchor="middle", mono=True),
        text(628, 377, "0", size=8.5, fill=MUTED, anchor="middle", mono=True),
        text(710, 377, "0", size=8.5, fill=MUTED, anchor="middle", mono=True),
        text(790, 377, "0", size=8.5, fill=MUTED, anchor="middle", mono=True),
        text(709, 396, "Clean Digital Target Pulses (ON / OFF)", size=9.0, weight="600", fill=TEAL, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Shipboard Microwave RADAR Receiver Architecture",
        "Block diagram of a shipboard superheterodyne microwave radar receiver with no front-end RF power amp, logarithmic IF amplifier, video amplifier to display, and digital decision circuitry.",
        "\n".join(parts),
        marker_prefix="e8k19",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
