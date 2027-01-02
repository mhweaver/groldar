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

* **Physical mechanism:** A Gunn diode oscillator relies on both **negative resistance** and **bulk-effect** conduction {{< q "8-8A5" >}} (the transferred-electron or Gunn effect, which requires both properties together).
* **Frequency-determining element:** Mounted inside a precision machined metal waveguide housing, the **resonant cavity** sets the Gunn oscillator's fundamental frequency {{< q "8-8A1" >}} (whose physical dimensions place oscillation in the 9.4 GHz microwave band, often fine-tuned electronically by an adjacent varactor diode).

### Reflex Klystrons (Vacuum-Tube Microwave LO)
A **reflex klystron** fires an electron beam from its cathode through a pair of grids inside a hollow metallic **resonant cavity** toward a negatively charged **repeller (reflector) plate**. The negative repeller turns the electrons around ("reflexes" them) so they pass *back* through the resonant cavity in velocity-modulated bunches to sustain microwave oscillation.

A reflex klystron separates coarse mechanical alignment from fine electronic tuning:
* **Primary operating frequency:** **Resonant-cavity dimensions** govern the reflex klystron's primary operating frequency {{< q "8-8A4" >}}, adjusted mechanically with a tuning screw that flexes the cavity wall during initial alignment.
* **Fine electronic tuning (AFC):** Changing the negative DC voltage on the repeller plate slightly alters the electrons' turnaround transit time, shifting the oscillation frequency smoothly by several megahertz—so varying the **repeller voltage** provides fine adjustments {{< q "8-8A6" >}}, allowing the radar's Automatic Frequency Control (AFC) loop to track magnetron drift.

## From Microwave Front End to Digital Processing

Once the microwave local oscillator down-converts incoming echoes to IF and the detector recovers video, modern shipboard radars digitize those pulses and process them in high-speed logic.

### Analog-to-Digital Conversion Methods
Modern digital radars and marine electronics use several established circuit architectures to convert analog voltages into binary numbers:
- **Delta-sigma ($\Delta\Sigma$) conversion:** High-resolution oversampling ADC.
- **Switched-capacitor conversion:** Charge-redistribution ADC common in successive-approximation converters.
- **Dual-slope integration:** Noise-immune integrating ADC widely used in precision digital multimeters.

By contrast, **"dynamic-range conversion"** is not an analog-to-digital conversion method {{< q "8-8A2" >}}.

### High-Frequency Power Consumption: CMOS vs. TTL
CMOS logic draws near-zero microwatts of static DC power when idle because one transistor in each complementary N/P pair remains turned off. Each time a CMOS gate switches between logic states, however, it must charge and discharge internal gate capacitances—dissipating dynamic power directly proportional to switching frequency ($P_{\text{dyn}} = C \cdot V^2 \cdot f$).

As digital radar clock rates climb into tens or hundreds of megahertz, CMOS dynamic switching power rises accordingly. Comparing logic families (whose voltage thresholds appear in [Types of Logic]({{< relref "/element-3/kt-33-types-of-logic.md" >}})), **at higher frequencies** CMOS consumes almost as much power as TTL {{< q "8-8A3" >}}. *(Note: Tying unused CMOS inputs high or low is also sound bench practice to prevent floating gates and erratic switching, though the dynamic-power equivalence is the defining high-frequency comparison.)*

{{< diagram src="diagrams/e8-kt08/gunn-vs-klystron-and-cmos-power.svg" caption="Gunn diode bulk-effect oscillator (8-8A1, 8-8A5) vs. reflex klystron cavity and repeller tuning (8-8A4, 8-8A6), CMOS vs. TTL power at high frequency (8-8A3), and valid ADC methods (8-8A2)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Gunn oscillator frequency | Set by machined resonant cavity dimensions | {{< q "8-8A1" >}} |
| Non-ADC method | "Dynamic-range conversion" is not a real ADC topology | {{< q "8-8A2" >}} |
| CMOS power at high speed | Approaches TTL power as switching frequency rises ($C V^2 f$) | {{< q "8-8A3" >}} |
| Reflex klystron primary freq | Controlled by resonant cavity dimensions | {{< q "8-8A4" >}} |
| Gunn diode mechanism | Combines negative resistance and bulk-effect conduction | {{< q "8-8A5" >}} |
| Klystron fine tuning | Adjusted electronically by varying repeller voltage | {{< q "8-8A6" >}} |

{{< pool-quiz >}}
