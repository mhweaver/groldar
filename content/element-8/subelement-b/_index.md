---
title: "Subelement B: Transmitting Systems"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
weight: 2
status: "fact-checked"
summary: "Tracing how a marine radar transmitter turns steady DC power into sharp, multi-kilowatt SHF pulses—linking synchronizer timing, PFN modulators, cavity magnetrons, switching supplies, and duplexers."
sources:
  - "2009 FCC Commercial Element 8 Question Pool (updated 6 March 2024; Subelement B: Key Topics 11–18)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190)"
---

A shipboard radar transmitter performs an extreme feat of energy compression hundreds to thousands of times every second: it draws modest continuous DC power, packs that energy into a crisp, multi-kilovolt microsecond pulse, converts it into kilowatts of microwave RF, launches it toward the antenna, and immediately seals off the receiver path so the fragile crystal mixer sitting inches away survives. Subelement B (**Key Topics 11 through 18**) walks through that exact energy chain from trigger to waveguide.

## How the Pieces Connect

Follow one transmit cycle from start to finish to see why every block in Subelement B is indispensable:

### 1. The Master Heartbeat and Energy Replenishment (KT 11, KT 17, KT 18)
Everything begins at the **timer/synchronizer** ([Transmitting Systems]({{< relref "/element-8/kt-11-transmitting-systems.md" >}}), [Timer - Trigger - Synchronizer Circuits]({{< relref "/element-8/kt-17-timer-trigger-synchronizer-circuits.md" >}}))—built around precision single-swing blocking oscillators—which establishes the **Pulse Repetition Rate (PRR)** and dispatches simultaneous trigger pulses to the modulator, range-marker generators, and CRT blanking/unblanking circuits so transmit and display never drift out of step. Between those triggers, high-efficiency **PWM switching power supplies** (driven by power MOSFETs whose gate oxides must be protected from punch-through, covered in [Power Supplies]({{< relref "/element-8/kt-18-power-supplies.md" >}})) feed split low- and high-voltage DC rails, while a **resonant charging choke** doubles the charging voltage into the pulse network ([Pulse Forming Networks Modulation]({{< relref "/element-8/kt-14-pulse-forming-networks-modulation.md" >}})).

### 2. Shaping the HV Pulse — Line-Type Modulators and PFNs (KT 13, KT 14)
A cavity magnetron needs a flat-topped, vertical-edged voltage pulse so it oscillates cleanly on one frequency from start to finish. A **line-type pulse modulator** ([Modulation]({{< relref "/element-8/kt-13-modulation.md" >}})) accomplishes this with a **Guillemin Pulse Forming Network (PFN)**—an artificial transmission line built from series inductors and shunt capacitors whose electrical delay sets the exact **pulse width** and shape. On cue from the synchronizer, a fast **SCR or thyratron** switch discharges the PFN through a step-up **pulse transformer**, multiplying voltage and matching impedance into the magnetron cathode.

### 3. Generating the Microwave Burst — The Cavity Magnetron (KT 11, KT 12)
At the heart of the transmitter sits the **cavity magnetron** ([Magnetrons]({{< relref "/element-8/kt-12-magnetrons.md" >}}))—a self-excited crossed-field microwave diode surrounded by a strong external permanent magnet (distinct from the low-power klystron used in the receiver LO). For technician safety and straightforward cooling, the magnetron's copper anode block is bolted directly to **chassis ground**, and the modulator drives the **cathode** with a sharp **negative high-voltage pulse**. A steep, clean pulse rise time is critical: sloppy leading edges blur echo start times and directly degrade range measurement accuracy.

### 4. Sharing One Waveguide Without Destroying the Receiver (KT 15, KT 16)
Sending kilowatts of transmit RF down the same waveguide that feeds a milliwatt receiver requires an ultrafast switch—the **duplexer**. Subelement B compares both generations found aboard ships:

- **Gas-discharge TR and ATR tubes ([TR - ATR - Circulators - Directional Couplers-2]({{< relref "/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md" >}})):** Mounted in branch waveguides, the Transmit-Receive (TR) tube arcs into a short circuit during transmit—primed by a steady DC **keep-alive voltage** that partially ionizes the gas for instant firing—while the Anti-TR (ATR) tube blocks returning echoes from leaking back into the idle magnetron.
- **Non-reciprocal ferrite circulators ([TR - ATR - Circulators - Directional Couplers-1]({{< relref "/element-8/kt-15-tr-atr-circulators-directional-couplers-1.md" >}})):** Modern solid-state duplexers replace aging gas tubes with magnetized ferrite phase shifters that steer transmit power straight to the antenna and returning echoes straight to the receiver—paired with **directional couplers** (such as −30 dB taps) that sample RF power safely for AFC and power monitoring.

## What to Keep in Mind While Studying

Picture the transmitter as a two-speed machine: slow, steady charging during the long listening interval, followed by a brief microsecond discharge through the PFN, pulse transformer, magnetron, and duplexer. Notice how every timing parameter calculated in [Subelement A]({{< relref "/element-8/subelement-a/_index.md" >}}) (PRR from the synchronizer, PW from the PFN, peak power from the magnetron) is tied to a specific physical component—and hands the returning echo directly off to [Subelement C]({{< relref "/element-8/subelement-c/_index.md" >}}).
