---
title: "Transmitting Systems"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 11
weight: 11
status: "draft"
summary: "Shipboard radar transmitter architecture: synchronizer PRR timing, PFN pulse width, modulator HV pulses, magnetron RF output, split LV/HV DC supplies, and klystron exclusion."
questions:
  - "8-11B1"
  - "8-11B2"
  - "8-11B3"
  - "8-11B4"
  - "8-11B5"
  - "8-11B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar transmitter architecture)"
---

## Overview & Shipboard Context

Unlike a continuous-wave (CW) or voice marine communications transmitter—which builds a low-level crystal oscillator signal and passes it through a chain of linear RF multiplier and amplifier stages—a classic commercial marine pulse radar generates its entire 4 kW to 50+ kW microwave RF burst inside **one single self-excited microwave oscillator tube: the magnetron**! Because the magnetron has no continuous RF exciter ahead of it, the entire transmitter section exists to store electrical energy, carve it into a razor-sharp rectangular high-voltage DC pulse of exact microsecond duration, and slam that pulse into the magnetron cathode at the exact rate commanded by the system timer.

---

## The Four Core Subsystems of a Marine RADAR Transmitter

Trace a single transmitted radar pulse from start to finish across the four interlocking blocks of the transmitting system:

1. **The Synchronizer (Master Timing Signal — Sets PRR):**
   Every pulse cycle starts in the **synchronizer** (timer). It does not deliver heavy power to the magnetron—instead, **the synchronizer's job is generating the master timing signal that sets the pulse repetition rate (PRR)** {{< q "8-11B5" >}}, simultaneously firing the modulator trigger and starting the indicator display sweep from zero miles.

2. **The Pulse Forming Network — PFN (Sets Exact Pulse Width):**
   Before each trigger arrives, an LC ladder delay line called the **Pulse Forming Network (PFN)** charges up slowly from the high-voltage DC power supply. When triggered to discharge, the PFN releases all of its stored energy as a crisp, flat-topped rectangular pulse whose exact duration (say $0.05\ \mu\text{s}$, $0.25\ \mu\text{s}$, or $1.0\ \mu\text{s}$) is locked strictly by the PFN's physical inductor and capacitor values! Formally, **the Pulse Forming Network exists specifically to produce a pulse of the correct width** {{< q "8-11B4" >}}.

3. **The Modulator (Switches & Delivers Shaped HV Pulses to the Magnetron):**
   The **modulator** houses the PFN, a high-speed electronic switch (an SCR or hydrogen thyratron), and a step-up pulse transformer. When the synchronizer fires a tiny low-voltage trigger into the modulator switch, the modulator dumps the PFN's energy straight into the magnetron cathode! Formally, **the modulator's role is delivering high-voltage pulses of the proper shape and width straight to the magnetron** {{< q "8-11B2" >}}.

4. **The Magnetron (Generates the High-Power Microwave Output Signal):**
   Powered by that brief rectangular high-voltage pulse, the **magnetron** oscillates violently at its fixed microwave cavity frequency (e.g., 3.05 GHz S-band or 9.41 GHz X-band) for the exact duration of the pulse, then snaps instantly silent the moment the pulse ends! Formally, **the magnetron is used to generate the output signal at the proper operating frequency** {{< q "8-11B1" >}}.

### What Does NOT Belong in the Transmitting System? The Klystron! (`8-11B6`)
Always keep your microwave vacuum tubes strictly separated by job:
- **Magnetron** $\rightarrow$ High-power **Transmitter** RF oscillator (`8-11B1`).
- **Klystron (Reflex Klystron)** $\rightarrow$ Low-power **Receiver** Local Oscillator (LO)!

Therefore, among Magnetron, Modulator, Pulse Forming Network, and Klystron, **the klystron is NOT part of the transmitting system** {{< q "8-11B6" >}}.

---

## Modern RADAR Transmitter Power Supplies: DC vs. AC High Voltage (`8-11B3`)

Modern commercial shipboard radar transmitters partition their power architectures cleanly into two independent sections:
- **Separate Low-Voltage and High-Voltage Supplies:** Keeps delicate digital microprocessors, display logic, and low-noise receiver front ends isolated from noisy kilovolt modulator spikes.
- **Low-Voltage Switching Supplies:** High-efficiency switching power supplies generate multiple regulated DC rails (+5 V logic, ±12 V/±15 V analog/sweep, 24 V/28 V scanner drive) and may also supply AC voltages (such as heater/filament or synchro/resolver excitation).
- **High-Voltage Power Supply — ALWAYS DC, Never Raw HV AC!** To charge the Pulse Forming Network cleanly to a known positive polarity before discharging a negative high-voltage pulse to the magnetron cathode, a radar's high-voltage supply rectifies and filters its output into **high-voltage DC** (often 1,000 V to 5,000+ V DC—not 5,000+ V AC!).

Accordingly, **the FALSE statement about most modern RADAR transmitter power supplies is that "high voltage supplies may produce voltages in excess of 5,000 volts AC"** {{< q "8-11B3" >}} (the trick is the single word **AC** instead of **DC**!).

{{< diagram src="diagrams/e8-kt11/radar-tx-chain.svg" caption="Shipboard pulse RADAR transmitter chain showing synchronizer timing (8-11B5), pulse forming network width control (8-11B4), modulator shaped HV pulses (8-11B2), magnetron RF generation (8-11B1), split LV/HV DC power supplies (8-11B3), and receiver klystron exclusion (8-11B6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Four Blocks, Four Distinct Jobs (`8-11B1`, `B2`, `B4`, `B5`):**
  - **Synchronizer** = sets **PRR** (`8-11B5`).
  - **PFN** = sets **pulse width** (`8-11B4`).
  - **Modulator** = provides **HV pulses of proper shape and width** to magnetron (`8-11B2`).
  - **Magnetron** = generates **RF output signal at operating frequency** (`8-11B1`).
- **Spot the "AC" Trap in `8-11B3`:** Read Choice A down to the very last word! High-voltage radar power supplies produce HV **DC**, making *"in excess of 5,000 volts **AC**"* the **false** statement!

{{< pool-quiz >}}
