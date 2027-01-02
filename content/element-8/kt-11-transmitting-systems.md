---
title: "Transmitting Systems"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 11
weight: 11
status: "fact-checked"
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

Unlike a continuous-wave (CW) or voice marine communications transmitter—which starts with a low-level crystal oscillator and builds power through a chain of linear RF multiplier and amplifier stages—a commercial marine pulse radar generates its entire 4 kW to 50+ kW microwave burst inside a single self-excited oscillator tube: the **magnetron**. Because the magnetron has no continuous RF exciter ahead of it, the transmitter section stores electrical energy between pulses, shapes it into a rectangular high-voltage DC pulse of exact microsecond duration, and applies that pulse to the magnetron cathode at the rate commanded by the system timer.

## The Four Core Subsystems of a Marine RADAR Transmitter

Trace a single transmitted radar pulse from start to finish across the four interlocking blocks of the transmitting system:

1. **The Synchronizer (Master Timing Signal):**
   Every pulse cycle starts in the **synchronizer** (timer, examined in detail in [Timer - Trigger - Synchronizer Circuits]({{< relref "/element-8/kt-17-timer-trigger-synchronizer-circuits.md" >}})). Rather than delivering heavy power to the magnetron, the synchronizer generates the master timing signal that sets the **pulse repetition rate (PRR)** {{< q "8-11B5" >}}, simultaneously firing the modulator trigger and starting the indicator display sweep from zero miles.

2. **The Pulse Forming Network (PFN):**
   Before each trigger arrives, an LC ladder delay line called the **Pulse Forming Network (PFN)** charges from the high-voltage DC power supply. When triggered to discharge, the PFN releases its stored energy as a flat-topped rectangular pulse whose duration (such as $0.05\ \mu\text{s}$, $0.25\ \mu\text{s}$, or $1.0\ \mu\text{s}$) is fixed by its physical inductor and capacitor values. Thus, the **Pulse Forming Network** produces a pulse of the correct width {{< q "8-11B4" >}}.

3. **The Modulator:**
   The **modulator** houses the PFN, a high-speed electronic switch (an SCR or hydrogen thyratron), and a step-up pulse transformer. When the synchronizer sends a low-voltage trigger to the switch, the modulator delivers high-voltage pulses of the proper shape and width directly to the magnetron {{< q "8-11B2" >}}.

4. **The Magnetron:**
   Driven by that brief rectangular high-voltage pulse, the **magnetron** oscillates at its fixed microwave cavity frequency (for example, 3.05 GHz S-band or 9.41 GHz X-band) for the exact duration of the pulse and turns off immediately when the pulse ends. The **magnetron** generates the RF output signal at the proper operating frequency {{< q "8-11B1" >}}.

### Separating Transmitter and Receiver Microwave Tubes

Keep microwave vacuum tubes separated by role: the **magnetron** serves as the high-power transmitter RF oscillator, whereas a **reflex klystron** serves as a low-power local oscillator (LO) inside the [receiving system]({{< relref "/element-8/kt-19-receiving-systems.md" >}}). Among the magnetron, modulator, pulse forming network, and klystron, the **klystron** is not part of the transmitting system {{< q "8-11B6" >}}.

## Modern RADAR Transmitter Power Supplies: DC vs. AC High Voltage

Modern commercial shipboard radar transmitters partition their power architectures into two separate sections:
- **Separate low-voltage and high-voltage supplies:** Isolates digital microprocessors, display logic, and low-noise receiver front ends from high-voltage modulator switching transients.
- **Low-voltage switching supplies:** High-efficiency switching regulators generate multiple regulated DC rails (+5 V logic, ±12 V or ±15 V analog/sweep, and 24 V or 28 V scanner drive) and may also supply AC voltages (such as heater or synchro excitation).
- **High-voltage DC supply:** To charge the Pulse Forming Network cleanly to a known polarity before applying a negative high-voltage pulse to the magnetron cathode, a radar's high-voltage supply rectifies and filters its output into **high-voltage DC** (often 1,000 V to 5,000+ V DC, rather than raw AC).

Accordingly, the false statement about most modern RADAR transmitter power supplies is that high-voltage supplies may produce voltages in excess of 5,000 volts AC {{< q "8-11B3" >}}, because the high-voltage supply produces DC rather than AC.

{{< diagram src="diagrams/e8-kt11/radar-tx-chain.svg" caption="Shipboard pulse RADAR transmitter chain showing synchronizer timing (8-11B5), pulse forming network width control (8-11B4), modulator shaped HV pulses (8-11B2), magnetron RF generation (8-11B1), split LV/HV DC power supplies (8-11B3), and receiver klystron exclusion (8-11B6)." >}}

## Quick Exam Checkpoints

- **Four transmitter subsystems:** The **synchronizer** sets PRR; the **PFN** produces a pulse of the correct width; the **modulator** delivers shaped high-voltage pulses to the magnetron; and the **magnetron** generates the output signal at the proper operating frequency.
- **Klystron exclusion:** A **klystron** belongs in the receiver local oscillator, not the transmitting system.
- **High-voltage supply output:** Modern radar high-voltage supplies produce high-voltage **DC**, making any statement claiming they produce over 5,000 volts **AC** false.

{{< pool-quiz >}}
