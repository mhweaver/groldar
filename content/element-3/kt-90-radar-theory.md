---
title: "RADAR Theory"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 90
weight: 90
status: "ai-reviewed"
summary: "SHF marine pulse RADAR fundamentals: the 12.346 µs RADAR mile, pulse width, magnetron PRR, and echo-delay ranging."
questions:
  - "3-90O1"
  - "3-90O2"
  - "3-90O3"
  - "3-90O4"
  - "3-90O5"
  - "3-90O6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "47 CFR Part 80 (§ 80.169 — Operators required to adjust transmitters or radar)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

---

Shipboard **RADAR** (*Radio Detection and Ranging*) provides the microwave sensing that allows commercial vessels to navigate dense fog, narrow shipping lanes, and busy ports safely. A pulse radar fires brief bursts of microwave energy from a rotating directional antenna, listens during the quiet interval between pulses for faint echoes bouncing back off buoys, coastlines, and ships, and converts microsecond round-trip echo timing directly into nautical-mile target range—the foundation expanded across [Element 8: Ship Radar Endorsement]({{< relref "/element-8/_index.md" >}}).

## Operating Frequency Band: SHF (Super High Frequency)

Marine navigation radars operate at microwave frequencies—around 3 GHz (S-band) and 9.4 GHz (X-band)—rather than VHF or HF because short microwave wavelengths ($3\text{–}10\text{ cm}$) reflect effectively off relatively small metal buoys and boat hulls while allowing a compact 4-to-8-foot rotating antenna bar to focus a narrow horizontal beam, as explored further in [Frequency and Wavelength]({{< relref "/element-8/kt-03-frequency-and-wavelength.md" >}}).

Recall the ITU radio spectrum band boundaries:

- VHF: $30\text{–}300\text{ MHz}$
- UHF: $300\text{ MHz–}3\text{ GHz}$
- **SHF** (Super High Frequency): $3\text{–}30\text{ GHz}$ (encompassing both 3 GHz S-band and 9.4 GHz X-band marine radar)
- EHF: $30\text{–}300\text{ GHz}$

Shipboard RADAR most commonly operates in the **SHF** band {{< q "3-90O4" >}}.

## The "RADAR Mile" Constant (12.346 µs) & Range Calculation

Electromagnetic waves travel at the speed of light: $299{,}792{,}458\text{ m/s}$, or about $161{,}875$ nautical miles per second ($1\text{ NM} = 1{,}852\text{ m}$), which gives $6.178\ \mu\text{s}$ one-way and $12.355\ \mu\text{s/NM}$ round-trip (often rounded to $12.36\ \mu\text{s/NM}$ in radar references). Using the classic rounded approximation of $162{,}000\text{ NM/s}$ yields $6.173\ \mu\text{s}$ *one way* and twice that for the 2-nautical-mile round trip:

$$1\text{ RADAR Mile (Round-Trip)} = 2 \times 6.173\ \mu\text{s} = \mathbf{12.346\ \mu\text{s/NM}}$$

1. **Range Formula:** Dividing elapsed round-trip echo time in microseconds by **12.346 µs** yields target range in nautical miles {{< q "3-90O2" >}} (derived step-by-step in [Distance and Time]({{< relref "/element-8/kt-02-distance-and-time.md" >}})):
   $$\text{Range (NM)} = \frac{\text{Elapsed Time }(\mu\text{s})}{12.346\ \mu\text{s/NM}}$$
2. **Worked Range Problem:** For an elapsed round-trip time of $62\ \mu\text{s}$:
   $$\text{Range} = \frac{62\ \mu\text{s}}{12.346\ \mu\text{s/NM}} = 5.02\text{ NM} \approx \mathbf{5\text{ NM}}$$ {{< q "3-90O6" >}}

## Normal Shipboard Pulse Width (PW) and Pulse Repetition Rate (PRR)

Two timing parameters define how a shipboard radar paints its surroundings:

1. **Pulse Repetition Rate (PRR, or PRF — Pulses Per Second):**
   Counts how many individual microwave bursts the radar transmitter fires each second. Because the high-power microwave oscillator in a conventional marine radar is the magnetron, PRR is the **firing rate of the magnetron** {{< q "3-90O5" >}}. Normal shipboard rates span **500 to 2,000 pps** {{< q "3-90O1" >}}—slower near 500 pps for long 24–48 NM ocean ranges so echoes have sufficient listening time to return, and faster near 2,000 pps for short 0.5–1.5 NM harbor ranges to paint nearby buoys reliably.
2. **Pulse Width (PW — Microseconds):**
   Measures how long the magnetron stays energized during each burst. Normal shipboard widths span **0.05 µs to 1.0 µs** {{< q "3-90O3" >}}—narrow $0.05\ \mu\text{s}$ pulses for sharp close-range harbor resolution and wider $1.0\ \mu\text{s}$ pulses to put more total energy onto distant targets.

{{< diagram src="diagrams/e3-kt90/radar-timing-and-radar-mile.svg" caption="Marine SHF pulse RADAR timing: 12.346 µs RADAR mile, 0.05–1.0 µs pulse width, 500–2,000 pps magnetron PRR, and 62 µs (5 NM) echo delay (3-90O1–3-90O6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Normal marine PRR | **500 to 2,000 pps** | {{< q "3-90O1" >}} |
| RADAR mile constant | Divide round-trip µs by **12.346 µs** | {{< q "3-90O2" >}} |
| Normal marine pulse width | **0.05 µs to 1.0 µs** | {{< q "3-90O3" >}} |
| Operating band | **SHF** (3–30 GHz; S-band & X-band) | {{< q "3-90O4" >}} |
| PRR definition | **Firing rate of the magnetron** | {{< q "3-90O5" >}} |
| 62 µs round-trip echo | $62 / 12.346 \approx$ **5 NM** | {{< q "3-90O6" >}} |

{{< pool-quiz >}}

