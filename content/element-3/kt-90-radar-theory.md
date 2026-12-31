---
title: "RADAR Theory"
element: 3
subelement: "O"
subelement_title: "RADAR"
key_topic: 90
weight: 90
status: "draft"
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
  - "Original engineering synthesis (public-domain marine pulse radar timing & SHF physics)"
---

## Overview & Commercial Radio Context

Subelement O introduces **Shipboard RADAR** (*Radio Detection and Ranging*)—the microwave electronic eyes that allow commercial vessels to navigate dense fog, narrow shipping lanes, and busy ports safely (and the exact foundation for the optional Element 8 Ship RADAR Endorsement!). A pulse radar fires brief, ultra-intense bursts of microwave energy from a rotating directional antenna, listens during the quiet interval between pulses for faint echoes bouncing back off buoys, coastlines, and ships, and converts microsecond round-trip echo timing directly into nautical-mile target range.

---

## Operating Frequency Band: SHF (Super High Frequency)

Why do marine radars operate at microwave frequencies (~3 GHz S-band and ~9.4 GHz X-band) rather than VHF or HF? Because short microwave wavelengths ($3\text{–}10\text{ cm}$) produce strong specular reflections off relatively small metal buoys and boat hulls and allow a compact 4-to-8-foot rotating antenna bar to focus a razor-narrow horizontal beam!

Recall ITU radio spectrum band boundaries:
- VHF: $30\text{–}300\text{ MHz}$
- UHF: $300\text{ MHz–}3\text{ GHz}$
- **SHF (Super High Frequency): $3\text{ GHz–}30\text{ GHz}$** (encompassing both 3 GHz S-band and 9.4 GHz X-band marine radar!)
- EHF: $30\text{–}300\text{ GHz}$

Therefore, **shipboard RADAR is most commonly operated in the SHF band** {{< q "3-90O4" >}}.

---

## The "RADAR Mile" Constant (12.346 µs) & Range Calculation

Electromagnetic waves travel at the speed of light: approximately $161{,}875$ nautical miles per second ($299{,}792{,}458\text{ m/s}$, where $1\text{ NM} = 1{,}852\text{ m}$). That means a radar pulse takes roughly $6.173\ \mu\text{s}$ to travel **one way** to a target 1 nautical mile away—and because the pulse must travel **out to the target AND bounce all the way back** to the ship's antenna (a 2-nautical-mile round trip!):

$$1\text{ RADAR Mile (Round-Trip)} = 2 \times 6.173\ \mu\text{s} = \mathbf{12.346\ \mu\text{s/NM}}$$

1. **Range Formula (`3-90O2`):** **The RADAR range in nautical miles to an object can be found by measuring the elapsed round-trip time during a RADAR pulse and dividing this quantity by 12.346 µs** {{< q "3-90O2" >}}:
   $$\text{Range (NM)} = \frac{\text{Elapsed Time }(\mu\text{s})}{12.346\ \mu\text{s/NM}}$$
2. **Worked Range Problem (`3-90O6`):** If the elapsed round-trip time for a RADAR echo is **$62\text{ microseconds}$**, what is the distance in nautical miles to the object?
   $$\text{Range} = \frac{62\ \mu\text{s}}{12.346\ \mu\text{s/NM}} = 5.02\text{ NM} \approx \mathbf{5\text{ nautical miles}}$$ {{< q "3-90O6" >}}

---

## Normal Shipboard Pulse Width (PW) and Pulse Repetition Rate (PRR)

Two timing numbers define how a shipboard radar paints the ocean:

1. **Pulse Repetition Rate (PRR, or PRF — Pulses Per Second):**
   How many individual microwave bursts the radar transmitter fires every second. Because the high-power microwave oscillator in classic marine radar is the magnetron, **PRR is specifically the firing rate of the magnetron** {{< q "3-90O5" >}}.
   - **Normal Marine Range (`3-90O1`):** **The normal range of shipboard RADAR pulse repetition rates is 500 to 2,000 pps** {{< q "3-90O1" >}} (slower ~500 pps for long 24–48 NM ocean ranges so echoes have plenty of listening time to return; faster ~2,000 pps for short 0.5–1.5 NM harbor ranges to paint bright, high-detail nearby buoys!).
2. **Pulse Width (PW — Microseconds):**
   How long the magnetron stays turned ON during each individual burst.
   - **Normal Marine Range (`3-90O3`):** **The normal range of shipboard RADAR pulse widths is .05 µs to 1.0 µs** {{< q "3-90O3" >}} (ultra-narrow $0.05\ \mu\text{s}$ pulses for sharp close-range harbor resolution; wider $1.0\ \mu\text{s}$ pulses to put more total energy onto faint distant targets!).

{{< diagram src="diagrams/e3-kt90/radar-timing-and-radar-mile.svg" caption="Marine SHF pulse RADAR timing: 12.346 µs RADAR mile, 0.05–1.0 µs pulse width, 500–2,000 pps magnetron PRR, and 62 µs (5 NM) echo delay (3-90O1–3-90O6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Remember the Three Exact Marine Radar Benchmarks:**
  - Band: **SHF** (`3-90O4`).
  - Normal PRR: **500 to 2,000 pps** (`3-90O1`) — pulse rate of the **magnetron** (`3-90O5`).
  - Normal PW: **.05 µs to 1.0 µs** (`3-90O3`).
  - Round-trip constant: **12.346 µs** per nautical mile (`3-90O2`) $\implies 62 / 12.346 = \mathbf{5\text{ NM}}$ (`3-90O6`).

{{< pool-quiz >}}
