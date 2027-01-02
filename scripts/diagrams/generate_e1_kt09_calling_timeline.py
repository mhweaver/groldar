"""Generate SVG diagram for Element 1 Key Topic 09: Calling-Channel Timing Timeline."""

from pathlib import Path
from style import ACCENT, AMBER, INK, MUTED, RED, SURFACE, TEAL, panel, svg_doc, text

OUT = Path(__file__).resolve().parents[2] / "assets" / "diagrams" / "e1-kt09" / "calling-channel-timeline.svg"
OUT.parent.mkdir(parents=True, exist_ok=True)


def build() -> str:
    w, h = 880, 310
    parts = [
        text(28, 34, "Calling-Channel Procedure Timeline (2182 kHz & VHF Ch 16)", size=17, weight="700"),
        text(28, 54, "47 CFR § 80.92, § 80.102, § 80.116 & § 80.101 timing rules for keeping shared distress/calling channels clear", size=11, fill=MUTED),

        panel(24, 72, 832, 146, "Preliminary Voice Call Sequence", "For routine coast-station calls, initiate directly on a ship-to-shore working frequency"),

        # Step 1: Listen first
        f'  <rect x="44" y="130" width="142" height="62" rx="7" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-width="1.6"/>',
        text(115, 155, "1. Monitor First", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(115, 173, "Verify channel clear", size=9.8, fill=INK, anchor="middle"),
        f'  <line x1="186" y1="161" x2="216" y2="161" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#e1k09-arr-teal)"/>',

        # Step 2: ≤30 s call
        f'  <rect x="220" y="130" width="166" height="62" rx="7" fill="{ACCENT}" fill-opacity="0.12" stroke="{ACCENT}" stroke-width="1.6"/>',
        text(303, 155, "2. Preliminary Call", size=11.5, weight="700", fill=ACCENT, anchor="middle"),
        text(303, 173, "30 seconds or less", size=9.8, weight="600", fill=INK, anchor="middle"),
        f'  <line x1="386" y1="161" x2="416" y2="161" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#e1k09-arr-accent)"/>',

        # Step 3: ≥2 min wait if no reply
        f'  <rect x="420" y="130" width="182" height="62" rx="7" fill="{AMBER}" fill-opacity="0.12" stroke="{AMBER}" stroke-width="1.6"/>',
        text(511, 155, "3. If No Reply: Wait", size=11.5, weight="700", fill=AMBER, anchor="middle"),
        text(511, 173, "At least 2 minutes", size=9.8, weight="600", fill=INK, anchor="middle"),
        f'  <line x1="602" y1="161" x2="632" y2="161" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#e1k09-arr-amber)"/>',

        # Step 4: Switch to working freq
        f'  <rect x="636" y="130" width="198" height="62" rx="7" fill="{TEAL}" fill-opacity="0.14" stroke="{TEAL}" stroke-width="1.6"/>',
        text(735, 155, "4. On Reply: Switch", size=11.5, weight="700", fill=TEAL, anchor="middle"),
        text(735, 173, "Authorized working freq", size=9.8, weight="600", fill=INK, anchor="middle"),

        # Bottom comparison cards: Station ID + On-Air Test rule
        f'  <rect x="24" y="232" width="268" height="56" rx="7" fill="{SURFACE}" stroke="{ACCENT}" stroke-width="1.4"/>',
        text(158, 253, "Station Identification (§ 80.102)", size=11, weight="700", fill=ACCENT, anchor="middle"),
        text(158, 272, "Beginning, end, and every 15 min", size=10, fill=INK, anchor="middle"),

        f'  <rect x="306" y="232" width="268" height="56" rx="7" fill="{SURFACE}" stroke="{AMBER}" stroke-width="1.4"/>',
        text(440, 253, "On-Air Test Limit (§ 80.101)", size=11, weight="700", fill=AMBER, anchor="middle"),
        text(440, 272, "Max 10 s in any 5-min period (KT 17)", size=10, fill=INK, anchor="middle"),

        f'  <rect x="588" y="232" width="268" height="56" rx="7" fill="{SURFACE}" stroke="{RED}" stroke-width="1.4"/>',
        text(722, 253, "Coast Station Protection", size=11, weight="700", fill=RED, anchor="middle"),
        text(722, 272, "May interfere only in distress", size=10, fill=INK, anchor="middle"),
    ]
    return svg_doc(
        w, h,
        "Calling-Channel Timing Timeline",
        "Four-step voice calling timeline on 2182 kHz and VHF Channel 16: monitor first, call 30 seconds or less, wait at least 2 minutes if unanswered, and switch immediately to a working frequency upon reply.",
        "\n".join(parts),
        marker_prefix="e1k09",
    )


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")
