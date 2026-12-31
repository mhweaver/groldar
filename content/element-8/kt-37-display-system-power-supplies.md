---
title: "Display System Power Supplies"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 37
weight: 37
status: "draft"
summary: "Switching display PSU chain: raw DC, chopper, 18 kHz inverter, ferrite transformer, +5 V logic, ±12 V analog/sweep, and 17 kV tripler CRT anode."
questions:
  - "8-37D1"
  - "8-37D2"
  - "8-37D3"
  - "8-37D4"
  - "8-37D5"
  - "8-37D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---

## Overview & Shipboard Context

Inside the bridge display console of a commercial shipboard CRT radar sits a dedicated, compact **switching power supply** engineered to deliver three radically different voltage tiers from a single shipboard 115 V AC or 24 V DC bus: crisp low-voltage **`+5 V DC`** for digital logic and memory chips, dual-polarity **`±12 V DC`** for analog video/sweep op-amps and deflection drivers, and a scorching **`17 kV DC`** high-voltage supply for the CRT anode! Key Topic 37 walks straight down that display power supply block-by-block from raw DC input through the **chopper**, **18 kHz inverter**, and **high-voltage tripler**.

---

## Display Power Supply Output Rails (`8-37D1`, `8-37D2`, `8-37D6`)

Check the exact three voltage outputs provided inside the bridge **display** console (and notice what does *NOT* come from the display supply—the transmitter's PFN and masthead resolver have their own separate transmitter/pedestal power sources!):

1. **`+5 volts DC`:** Powers TTL/CMOS digital microprocessors, shift registers, and DRAM display memory.
2. **`±12 volts DC`:** Powers dual-rail analog video amplifiers, comparators, and X/Y sweep deflection drivers.
3. **`17 kV DC` (CRT HV Anode):** Powers the CRT final accelerating anode (`aquadag`), generated cleanly from a ~5–6 kV flyback/secondary winding multiplied cleanly ×3 by a solid-state diode-capacitor **voltage tripler**!

Verify all three output questions directly:
* **Low-Voltage Display Rails (`8-37D1`):** **The display power supply provides 5 volts DC for logic circuits and ±12 volts DC for analog and sweep circuits** {{< q "8-37D1" >}} *(note: do NOT pick "All of the above" on `8-37D1` because Choice A cites PFN voltage and Choice C cites 80 V AC antenna resolver power—neither belongs to the display PSU!)*.
* **Complete Display Rails (`8-37D2`):** When all three choices *do* belong strictly to the display console (`+5 V DC` logic, `±12 V DC` analog/sweep, and `17 kV DC` for the CRT HV anode), choose **All of the above** {{< q "8-37D2" >}}!
* **Voltage Tripler Application (`8-37D6`):** **The HV supply for the CRT anode is the display system power supply output that uses a tripler circuit** {{< q "8-37D6" >}}.

---

## Inside the Display Switching Supply: Chopper, Inverter & 18 kHz Frequency

Trace how raw shipboard DC is converted into isolated, regulated multi-rail voltages without heavy 60 Hz iron transformers:

1. **The Chopper (`8-37D3`):** Sits immediately after the raw DC input rectifier/bus and chops/regulates the DC feeding the inverter stage: **in a display system power supply, the chopper acts as an electronic switch between the raw DC output and the inverter** {{< q "8-37D3" >}}.
2. **The Inverter (`8-37D4`):** Remember a transformer cannot transform steady DC—it requires rapidly changing current! Therefore, **in a display system power supply, the purpose of the inverter is to produce the pulsed DC input voltage to the power transformer** {{< q "8-37D4" >}} (converting chopped DC into high-frequency alternating/pulsed waveforms driving the primary of the compact ferrite power transformer!).
3. **Classic Switching Frequency (`8-37D5`):** Why did classic commercial marine radar CRT display power supplies switch right near **18 kHz** (closely akin to classic TV horizontal flyback rates at 15.75–18 kHz)? Because 18 kHz sits right at the upper edge of human hearing (minimizing audible transformer whine on a quiet ship bridge while keeping switching losses tiny in classic bipolar/MOSFET transistors and ferrite cores!). Accordingly, **a common switching frequency for a display system power supply is 18 kHz** {{< q "8-37D5" >}}.

{{< diagram src="diagrams/e8-kt37/display-psu-chopper-inverter-tripler.svg" caption="RADAR display switching power supply chain: Raw DC → Chopper → 18 kHz Inverter → Ferrite Transformer branching to +5 V logic, ±12 V analog/sweep, and voltage tripler → 17 kV CRT HV anode (8-37D1–D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Compare `8-37D1` vs. `8-37D2` Side by Side!**
  - In **`8-37D1`**, Choices A (PFN) and C (80 V AC antenna resolver) are *NOT* display PSU rails $\implies$ pick **Choice B (`5 V DC for logic and ±12 V DC for analog/sweep`)**!
  - In **`8-37D2`**, Choices A (`5 V DC`), B (`±12 V DC`), and C (`17 kV DC CRT HV anode`) are ALL display PSU rails $\implies$ pick **Choice D (`All of the above`)**!
- **Chopper vs. Inverter (`8-37D3` vs. `8-37D4`):** **Chopper** = electronic switch between **raw DC and inverter**; **Inverter** = produces **pulsed DC input to the power transformer**!
- **18 kHz Switching Frequency (`8-37D5`):** Remember **18 kHz** (not 120 Hz, 60 kHz, or 120 kHz!).

{{< pool-quiz >}}
