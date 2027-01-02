"""Generate SVG diagram for Element 1 Key Topic 01: Offshore Equipment Tiers & Power Limits."""

from pathlib import Path
from style import ACCENT, AMBER, BG, CORE, CORE_STROKE, GRID, INK, MUTED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e1-kt01" / "offshore-equipment-tiers.svg"
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 330
    parts = [
        text(28, 34, "Small Passenger Vessel Offshore Radio Tiers & Power Limits", size=17, weight="700"),
        text(28, 54, "Comparing legacy 2009 FCC Subpart S bands with current 47 CFR § 80.905 distance tiers (VHF ≤ 25 W, MF ≥ 60 W PEP)", size=11, fill=MUTED),

        panel(24, 72, 832, 168, "Distance From Nearest Land (Nautical Miles)", "All U.S. commercial marine transmitters must carry FCC Part 80 certification (§ 80.203)"),

        # Shore silhouette on left
        f'  <path d="M 48 198 L 48 160 L 82 146 L 106 168 L 106 198 Z" fill="{CORE}" stroke="{CORE_STROKE}" stroke-width="1.5"/>',
        text(77, 216, "Shore", size=10, weight="700", fill=INK, anchor="middle"),

        # Axis line
        f'  <line x1="106" y1="198" x2="834" y2="198" stroke="{CORE_STROKE}" stroke-width="1.6"/>',

        # Zone 1: 0-20 NM (VHF)
        f'  <rect x="112" y="138" width="160" height="52" rx="6" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="1.6"/>',
        text(192, 159, "0–20 NM", size=12, weight="700", fill=TEAL, anchor="middle"),
        text(192, 176, "VHF-FM (F3E) ≤ 25 W", size=10, weight="600", fill=INK, anchor="middle"),
        text(192, 216, "20 NM", size=9.6, fill=MUTED, anchor="middle", mono=True),

        # Zone 2: 20-100 NM (current eCFR) / 20-150 NM (2009 pool)
        f'  <rect x="280" y="138" width="246" height="52" rx="6" fill="{ACCENT}" fill-opacity="0.12" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(403, 158, "Current § 80.905: 20–100 NM", size=10.8, weight="700", fill=ACCENT, anchor="middle"),
        text(403, 175, "Add MF-HF SSB (≥ 60 W PEP)", size=10, weight="600", fill=INK, anchor="middle"),
        text(526, 216, "100 NM", size=9.6, fill=MUTED, anchor="middle", mono=True),

        # Dashed extension for 2009 pool 150 NM
        f'  <rect x="526" y="138" width="122" height="52" rx="6" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="5,3"/>',
        text(587, 158, "2009 Pool Tier", size=10.2, weight="700", fill=AMBER, anchor="middle"),
        text(587, 175, "extends to 150 NM", size=9.5, fill=INK, anchor="middle"),
        text(648, 216, "150 NM", size=9.6, fill=MUTED, anchor="middle", mono=True),

        # Zone 3: >100 / >200 NM
        f'  <rect x="656" y="138" width="174" height="52" rx="6" fill="{SURFACE}" stroke="{CORE_STROKE}" stroke-width="1.5"/>',
        text(743, 158, "Beyond 100 / 200 NM", size=10.2, weight="700", fill=INK, anchor="middle"),
        text(743, 175, "Long-range GMDSS / Sat", size=9.5, fill=MUTED, anchor="middle"),
        text(792, 216, "200+ NM", size=9.6, fill=MUTED, anchor="middle", mono=True),

        # Bottom comparison strip: 3 compact cards
        f'  <rect x="24" y="254" width="266" height="54" rx="7" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.4"/>',
        text(157, 275, "VHF Carrier Ceiling", size=11, weight="700", fill=TEAL, anchor="middle"),
        text(157, 293, "Max 25 W (1 W harbor reduction)", size=10, fill=INK, anchor="middle"),

        f'  <rect x="307" y="254" width="266" height="54" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(440, 275, "Compulsory MF SSB Floor", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(440, 293, "Min 60 W PEP (J3E on 2182 kHz)", size=10, fill=INK, anchor="middle"),

        f'  <rect x="590" y="254" width="266" height="54" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.4"/>',
        text(723, 275, "DSC Controller Role", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(723, 293, "Automated MMSI distress & selective calls", size=10, fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Small Passenger Vessel Offshore Radio Tiers and Power Limits",
        "Distance tiers from nearest land comparing VHF-only coastal range (0 to 20 NM), current 47 CFR 80.905 MF tier (20 to 100 NM), and legacy 2009 pool tier (20 to 150 NM), with VHF 25 W ceiling and MF 60 W PEP floor.",
        "\n".join(parts),
        marker_prefix="e1k01",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
