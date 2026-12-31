"""Generate SVG diagram for Element 8 Key Topic 13: Line-Type RADAR Pulse Modulator."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt13/line-type-pulse-modulator.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 410
    parts = [
        text(28, 34, "Line-Type RADAR Pulse Modulator", size=17, weight="700"),
        text(28, 54, "PFN, SCR/thyratron switch, step-up pulse transformer, and magnetron cathode pulse modulation (8-13B1–8-13B6)", size=11.2, fill=MUTED),

        panel(24, 72, 832, 232, "Line-Type Modulator Schematic", "Provides the correct high-voltage waveform to the magnetron transmitter (8-13B6)"),

        # HV DC Supply
        f'  <rect x="44" y="152" width="112" height="58" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(100, 177, "HV DC Supply", size=11, weight="700", fill=INK, anchor="middle"),
        text(100, 195, "+E_DC", size=9.8, weight="600", fill=AMBER, anchor="middle"),

        # Charging choke/diode
        f'  <line x1="156" y1="181" x2="188" y2="181" stroke="{INK}" stroke-width="1.8"/>',
        f'  <path d="M 188 181 C 192 169 200 169 204 181 C 208 169 216 169 220 181 C 224 169 232 169 236 181" fill="none" stroke="{ACCENT}" stroke-width="2"/>',
        text(212, 162, "Choke", size=9.2, fill=MUTED, anchor="middle"),
        f'  <line x1="236" y1="181" x2="254" y2="181" stroke="{INK}" stroke-width="1.8"/>',
        # Diode symbol
        f'  <polygon points="254,172 254,190 268,181" fill="{ACCENT}"/>',
        f'  <line x1="268" y1="172" x2="268" y2="190" stroke="{ACCENT}" stroke-width="2"/>',
        f'  <line x1="268" y1="181" x2="294" y2="181" stroke="{INK}" stroke-width="1.8"/>',

        # PFN box
        f'  <rect x="294" y="142" width="154" height="78" rx="7" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="2"/>',
        text(371, 165, "PFN", size=12.5, weight="700", fill=TEAL, anchor="middle"),
        text(371, 182, "Pulse Forming Network", size=9.6, weight="600", fill=INK, anchor="middle"),
        text(371, 197, "Sets shape & duration", size=9.1, fill=MUTED, anchor="middle"),
        text(371, 211, "(8-13B1, 8-13B4)", size=9.0, weight="600", fill=TEAL, anchor="middle"),

        # Connection to switch node and transformer
        f'  <line x1="448" y1="181" x2="554" y2="181" stroke="{INK}" stroke-width="1.8"/>',
        f'  <circle cx="496" cy="181" r="3.8" fill="{INK}"/>',

        # Switch box to ground
        f'  <line x1="496" y1="181" x2="496" y2="206" stroke="{INK}" stroke-width="1.8"/>',
        f'  <rect x="454" y="206" width="84" height="58" rx="6" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.8"/>',
        text(496, 226, "Switch", size=10.8, weight="700", fill=AMBER, anchor="middle"),
        text(496, 241, "Thyratron / SCR", size=8.8, weight="600", fill=INK, anchor="middle"),
        text(496, 255, "(8-13B5)", size=8.7, fill=AMBER, anchor="middle"),
        f'  <line x1="496" y1="264" x2="496" y2="281" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="484" y1="281" x2="508" y2="281" stroke="{INK}" stroke-width="1.8"/>',
        f'  <line x1="488" y1="286" x2="504" y2="286" stroke="{INK}" stroke-width="1.5"/>',
        f'  <line x1="492" y1="291" x2="500" y2="291" stroke="{INK}" stroke-width="1.2"/>',

        # Trigger from Synchronizer into Switch
        f'  <line x1="406" y1="242" x2="452" y2="242" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4,2" marker-end="url(#e8k13-arr-amber)"/>',
        text(404, 238, "Sync Trig", size=9.2, weight="700", fill=AMBER, anchor="end"),
        text(404, 251, "(PRR)", size=8.8, fill=MUTED, anchor="end"),

        # Step-up Pulse Transformer
        f'  <rect x="554" y="142" width="108" height="78" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.8"/>',
        text(608, 165, "Step-Up", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(608, 180, "Pulse XFMR", size=10.5, weight="700", fill=INK, anchor="middle"),
        text(608, 197, "Inverts & steps", size=9.0, fill=MUTED, anchor="middle"),
        text(608, 210, "up to −10 kV", size=9.0, weight="600", fill=RED, anchor="middle"),

        # Arrow to Magnetron
        f'  <line x1="662" y1="181" x2="700" y2="181" stroke="{RED}" stroke-width="2" marker-end="url(#e8k13-arr-red)"/>',
        text(681, 171, "−HV", size=9.0, weight="700", fill=RED, anchor="middle"),

        # Magnetron
        f'  <rect x="702" y="142" width="132" height="78" rx="7" fill="{RED}" fill-opacity="0.08" stroke="{RED}" stroke-width="1.9"/>',
        text(768, 165, "Magnetron", size=12, weight="700", fill=RED, anchor="middle"),
        text(768, 182, "Cathode Driven", size=9.6, fill=INK, anchor="middle"),
        text(768, 197, "→ Pulse Modulation", size=9.2, weight="700", fill=ACCENT, anchor="middle"),
        text(768, 211, "(8-13B3)", size=8.9, fill=ACCENT, anchor="middle"),

        # Bottom takeaway row
        f'  <rect x="24" y="320" width="536" height="68" rx="8" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(44, 344, "Key Role Separation (8-13B1, B4, B5, B6)", size=11.5, weight="700", fill=TEAL),
        text(44, 364, "PFN = sets pulse shape & duration/width   •   Thyratron/SCR = modulator switch", size=10.2, fill=INK),
        text(44, 380, "Step-up transformer drives magnetron cathode → Pulse Modulation (8-13B3)", size=9.8, fill=MUTED),

        f'  <rect x="578" y="320" width="278" height="68" rx="8" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.6"/>',
        text(717, 344, "FCC Exam Pool Spec (8-13B2)", size=11.2, weight="700", fill=AMBER, anchor="middle"),
        text(717, 366, "Modulation Frequency:", size=10, fill=INK, anchor="middle"),
        text(717, 382, "60 and 500 Hz", size=11.8, weight="700", fill=AMBER, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Line-Type RADAR Pulse Modulator",
        "Schematic of a line-type marine radar pulse modulator showing HV DC supply, charging choke and diode, PFN, thyratron or SCR switch, step-up pulse transformer, and magnetron cathode with the 8-13B2 modulation frequency exam note.",
        "\n".join(parts),
        marker_prefix="e8k13",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
