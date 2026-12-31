"""Generate SVG diagram for Element 8 Key Topic 27: RADAR Noise & Interference Diagnostics."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path("assets/diagrams/e8-kt27/radar-noise-and-interference.svg")
OUT.parent.mkdir(parents=True, exist_ok=True)


def card(x: float, y: float, w: float, h: float, qid: str, title: str, line1: str, line2: str, color: str) -> str:
    return "\n".join([
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{SURFACE}" stroke="{color}" stroke-width="1.7"/>',
        f'  <rect x="{x}" y="{y}" width="{w}" height="28" rx="7" fill="{color}" fill-opacity="0.11"/>',
        text(x + 12, y + 18, title, size=11.0, weight="700", fill=color),
        text(x + w - 12, y + 18, qid, size=9.4, weight="700", fill=color, anchor="end", mono=True),
        text(x + 14, y + 58, line1, size=10.6, weight="700", fill=INK),
        text(x + 14, y + 78, line2, size=9.5, fill=MUTED),
    ])


def build() -> str:
    w, h = 880, 390
    parts = [
        text(28, 34, "RADAR Noise & Interference Diagnostics", size=17, weight="700"),
        text(28, 54, "Primary noise source, target masking, LCD symptoms, isolation fix, weather/sea clutter, and comm-RX tone (8-27C1–C6)", size=10.8, fill=MUTED),

        panel(24, 72, 832, 294, "Key Topic 27 Diagnostic Grid", "Six core troubleshooting facts for radar receiver noise and external interference"),

        card(44, 132, 254, 102, "8-27C2", "Primary Noise Source", "Thermal Noise", "From warm mixer & IF components", AMBER),
        card(314, 132, 254, 102, "8-27C6", "Target Hazard", "Masks Small Targets", "High noise floor hides tiny echoes", RED),
        card(584, 132, 252, 102, "8-27C3", "LCD Symptom", "Erratic Video & Intensity", "Sharp speckled flashes on screen", ACCENT),

        card(44, 248, 254, 102, "8-27C1", "Best Mitigation", "Isolation", "Shield noisy modulator & motors", TEAL),
        card(314, 248, 254, 102, "8-27C5", "Common Interference", "Weather & Sea Return", "Rain clouds & nearby ocean waves", AMBER),
        card(584, 248, 252, 102, "8-27C4", "EMI on Ship Radio", "Steady Tone in Comm RX", "Constant note at radar PRF", RED),
    ]
    return svg_doc(
        w, h,
        "RADAR Noise and Interference Diagnostics",
        "3x2 diagnostic grid summarizing thermal receiver noise, masking small targets, LCD erratic video, isolation mitigation, weather and sea return, and steady tone interference on shipboard communications receivers.",
        "\n".join(parts),
        marker_prefix="e8k27",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
