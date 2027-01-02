---
title: "Components-2"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 8
weight: 8
status: "fact-checked"
summary: "Gunn diode vs. reflex klystron microwave local oscillators, valid ADC topologies, and CMOS vs. TTL power consumption at high frequency."
questions:
  - "8-8A1"
  - "8-8A2"
  - "8-8A3"
  - "8-8A4"
  - "8-8A5"
  - "8-8A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles & Module 18 — Radar Principles (public domain)"
  - "Original engineering synthesis (public-domain Gunn diodes, reflex klystrons, ADC architectures, and CMOS dynamic power)"
---

A shipboard radar receiver needs a stable microwave local oscillator—typically near $9.46\text{ GHz}$ to beat against returning $9.40\text{ GHz}$ X-band echoes—to produce a $60\text{ MHz}$ intermediate frequency. Classic installations used a vacuum-tube **reflex klystron**, whereas modern solid-state transceivers use a low-voltage **Gunn diode oscillator** housed inside a machined resonant cavity, both examined further in [Local Oscillators]({{< relref "/element-8/kt-21-local-oscillators.md" >}}). Alongside microwave oscillators, modern radar processors rely on **analog-to-digital converters (ADCs)** and high-speed **CMOS** logic whose dynamic power rises sharply with clock frequency.

## Microwave Local Oscillators: Gunn Diodes and Reflex Klystrons

### Gunn Diode Oscillators (Solid-State Microwave LO)
Unlike an ordinary P-N junction diode, a **Gunn diode** has *no* P-N junction; it is a solid sliver of uniformly doped **N-type Gallium Arsenide (GaAs)** or Indium Phosphide. When a DC electric field exceeding roughly $3{,}000\text{ V/cm}$ is applied across the semiconductor bulk, electrons transfer into a lower-mobility upper energy valley—causing current to *decrease* as voltage *increases* (**negative resistance** across the semiconductor **bulk**).

* **Physical Mechanism:** **A Gunn diode oscillator takes advantage of negative resistance and bulk-effect** behavior {{< q "8-8A5" >}} (known as the transferred-electron or Gunn effect, which requires both properties together).
* **Frequency-Determining Element:** Mounted inside a precision machined metal waveguide housing, **the resonant cavity serves as the basic frequency-determining element in a Gunn oscillator** {{< q "8-8A1" >}} (whose physical dimensions set oscillation in the 9.4 GHz microwave band, often fine-tuned electronically by an adjacent varactor diode).

### Reflex Klystrons (Vacuum-Tube Microwave LO)
A **reflex klystron** fires an electron beam from its cathode through a pair of grids inside a hollow metallic **resonant cavity** toward a negatively charged **repeller (reflector) plate**. The negative repeller turns the electrons around ("reflexes" them) so they pass *back* through the resonant cavity in velocity-modulated bunches to sustain microwave oscillation.

A reflex klystron separates coarse mechanical alignment from fine electronic tuning:
* **Primary Operating Frequency:** **Resonant-cavity dimensions govern the reflex klystron's primary operating frequency** {{< q "8-8A4" >}}, adjusted mechanically with a tuning screw that flexes the cavity wall during initial alignment.
* **Fine Electronic Tuning (AFC):** Changing the negative DC voltage on the repeller plate slightly alters the electrons' turnaround transit time, shifting the oscillation frequency smoothly by several megahertz. Therefore, **varying the repeller voltage provides fine adjustments on a reflex klystron** {{< q "8-8A6" >}}, allowing the radar's Automatic Frequency Control (AFC) loop to track magnetron drift.

## Analog-to-Digital Conversion Methods & High-Frequency CMOS Power

### Analog-to-Digital Conversion Methods
Modern digital radars and marine electronics use several established circuit architectures to convert analog voltages into binary numbers:
- **Delta-sigma ($\Delta\Sigma$) conversion:** High-resolution oversampling ADC.
- **Switched-capacitor conversion:** Charge-redistribution ADC common in successive-approximation converters.
- **Dual-slope integration:** Noise-immune integrating ADC widely used in precision digital multimeters.

By contrast, **"dynamic-range conversion" is not a method of analog-to-digital conversion** {{< q "8-8A2" >}}.

### High-Frequency Power Consumption: CMOS vs. TTL
CMOS logic draws near-zero microwatts of static DC power when idle because one transistor in each complementary N/P pair remains turned off. Each time a CMOS gate switches between logic states, however, it must charge and discharge internal gate capacitances—dissipating dynamic power directly proportional to switching frequency ($P_{\text{dyn}} = C \cdot V^2 \cdot f$).

As digital radar clock rates climb into tens or hundreds of megahertz, CMOS dynamic switching power rises accordingly. Therefore, when comparing logic families (whose voltage thresholds are introduced in [Types of Logic]({{< relref "/element-3/kt-33-types-of-logic.md" >}})), **at higher operating frequencies, CMOS circuits consume almost as much power as TTL circuits** {{< q "8-8A3" >}}. *(Note: Although tying unused CMOS inputs high or low is good bench practice to prevent erratic switching, the 2009 FCC Element 8 pool specifically keys the high-frequency dynamic power comparison as the true statement here.)*

{{< diagram src="diagrams/e8-kt08/gunn-vs-klystron-and-cmos-power.svg" caption="Gunn diode bulk-effect oscillator (8-8A1, 8-8A5) vs. reflex klystron cavity and repeller tuning (8-8A4, 8-8A6), CMOS vs. TTL power at high frequency (8-8A3), and valid ADC methods (8-8A2)." >}}

## Quick Exam Checkpoints

- **Resonant Cavities Set Primary Frequency:** Both the **Gunn oscillator** {{< q "8-8A1" >}} and the **reflex klystron** {{< q "8-8A4" >}} derive their primary frequency from a **resonant cavity**, while **varying the repeller voltage** provides fine frequency adjustments on the klystron {{< q "8-8A6" >}}.
- **Gunn Oscillator Physical Mechanism:** A Gunn diode oscillator relies on both **negative resistance and bulk-effect** conduction rather than a single partial property {{< q "8-8A5" >}}.
- **Valid ADC Architectures:** Delta-sigma, switched-capacitor, and dual-slope integration are valid ADC methods; **"dynamic-range conversion"** is not {{< q "8-8A2" >}}.
- **CMOS Dynamic Power at High Frequency:** **At higher operating frequencies, CMOS circuits consume almost as much power as TTL circuits** because switching power scales linearly with frequency {{< q "8-8A3" >}}.

{{< pool-quiz >}}
