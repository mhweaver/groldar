"""Generate SVG diagram for Element 8 Key Topic 50: Safety."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt50/radar-technician-safety-pillars.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 900, 410
    parts = [
        text(28, 34, "Shipboard RADAR Technician Safety Pillars (Key Topic 50)", size=17, weight="700"),
        text(28, 54, "HV capacitor discharge, flammable cargo clearance, CRT implosion PPE, and latent ESD protection (8-50F1–F6)", size=10.5, fill=MUTED),

        # Pillar 1: HV Capacitors
        panel(24, 72, 416, 154, "1. High-Voltage Capacitors (8-50F3)", "Lethal stored energy remains after power-off"),
        f'  <rect x="44" y="132" width="376" height="72" rx="6" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.5"/>',
        text(232, 160, "⚡ ALWAYS discharge all", size=12, weight="700", fill=RED, anchor="middle"),
        text(232, 180, "high-voltage capacitors to ground", size=11, weight="700", fill=INK, anchor="middle"),
        text(232, 196, "using an insulated grounding probe before touching.", size=9.2, fill=MUTED, anchor="middle"),

        # Pillar 2: Flammable / Explosive Cargo
        panel(460, 72, 416, 154, "2. Flammable & Explosive Cargo (8-50F2)", "RF sparks and microwave energy hazard on deck"),
        f'  <rect x="480" y="132" width="376" height="72" rx="6" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.5"/>',
        text(668, 160, "Ensure NO explosives or", size=12, weight="700", fill=AMBER, anchor="middle"),
        text(668, 180, "flammable cargo are being loaded", size=11, weight="700", fill=INK, anchor="middle"),
        text(668, 196, "before energizing or testing the radar transmitter.", size=9.2, fill=MUTED, anchor="middle"),

        # Pillar 3: CRT Implosion Protection
        panel(24, 240, 416, 154, "3. CRT Implosion Hazard (8-50F4, F5)", "High-vacuum glass funnel shatters violently if dropped"),
        f'  <rect x="44" y="300" width="376" height="72" rx="6" fill="{RED}" fill-opacity="0.10" stroke="{RED}" stroke-width="1.5"/>',
        text(232, 328, "Wear Gloves & Goggles", size=12, weight="700", fill=RED, anchor="middle"),
        text(232, 348, "when handling or removing a CRT", size=10.8, weight="700", fill=INK, anchor="middle"),
        text(232, 364, "A dropped CRT may IMPLODE and throw glass.", size=9.2, fill=MUTED, anchor="middle"),

        # Pillar 4: ESD Protection & Latent Failures
        panel(460, 240, 416, 154, "4. ESD Grounding & Latent Failures (8-50F1, F6)", "Protecting modern solid-state radar PCBs"),
        f'  <rect x="480" y="300" width="376" height="72" rx="6" fill="{TEAL}" fill-opacity="0.10" stroke="{TEAL}" stroke-width="1.5"/>',
        text(668, 328, "Use ESD Mats & Wrist Straps", size=12, weight="700", fill=TEAL, anchor="middle"),
        text(668, 348, "Prevents immediate OR delayed", size=10.8, weight="700", fill=INK, anchor="middle"),
        text(668, 364, "latent failures when radar is critically needed!", size=9.2, fill=MUTED, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Shipboard RADAR Technician Safety Pillars",
        "Two-by-two safety chart highlighting high-voltage capacitor discharge, flammable/explosive cargo checks before TX testing, CRT implosion PPE, and ESD grounding against latent failures.",
        "\n".join(parts),
        marker_prefix="e8e50",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
