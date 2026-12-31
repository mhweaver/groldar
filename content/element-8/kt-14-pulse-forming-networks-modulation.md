---
title: "Pulse Forming Networks Modulation"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 14
weight: 14
status: "draft"
summary: "Guillemin pulse-forming networks (artificial delay/transmission lines) using series inductors and shunt capacitors, SCR/thyratron switching, and resonant charging choke voltage doubling."
questions:
  - "8-14B1"
  - "8-14B2"
  - "8-14B3"
  - "8-14B4"
  - "8-14B5"
  - "8-14B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain Guillemin PFN artificial delay lines & resonant choke charging)"
---

## Overview & Shipboard Context

Discharge a single ordinary capacitor into a magnetron and you get a sloppy, exponentially decaying shark-fin pulse that makes the magnetron chirp wildly in frequency as voltage drops! To keep a magnetron locked sharply on one microwave frequency with a clean, flat-topped rectangular pulse, engineers mimic a real open-ended coaxial transmission line using a compact ladder of lumped inductors and capacitors called a **Pulse Forming Network (PFN)**—also known as an **artificial transmission line** or **artificial delay line**. Key Topic 14 opens up the PFN's exact internal circuit, explains **resonant charging** (which magically doubles the DC supply voltage onto the PFN!), and reinforces its switching hardware.

---

## Inside the PFN: Artificial Delay Line (Series L, Shunt C)

Remember how a real coaxial cable behaves electrically: its copper wire has distributed **series inductance ($L$)** along its length, and its insulation between center conductor and shield forms distributed **shunt capacitance ($C$)** to ground! If you charge an open-ended piece of coax to voltage $V$ and suddenly short its input through a matched load resistor ($R_L = Z_0$), a perfectly crisp, flat-topped rectangular square pulse emerges whose duration equals exactly **twice the one-way electrical propagation delay of the cable** ($t_{\text{PW}} = 2 \sqrt{L_{\text{total}} C_{\text{total}}}$)!

Instead of coiling 300 feet of bulky high-voltage coax inside a marine radar cabinet, engineers build a compact lumped-element **Guillemin Pulse Forming Network** that mimics that exact transmission line in a few square inches:
* **Component Topology (`8-14B5`):** **Pulse-forming networks are usually composed of series inductors and shunt capacitors** {{< q "8-14B5" >}} (forming a low-pass LC ladder!).
* **Synonyms — Artificial Delay Line / Artificial Transmission Line (`8-14B3`, `B4`, `B6`):** Because the PFN imitates a physical transmission line's propagation delay:
  - **The pulse-forming network's core job is determining the width of the modulating pulses** {{< q "8-14B3" >}}.
  - **An artificial delay line sets both the shape and duration of the high-voltage pulse fed to the magnetron** {{< q "8-14B4" >}}.
  - **Engineers employ an artificial transmission line to determine the shape and duration of transmitted pulses** {{< q "8-14B6" >}}.
* **Standard Switching Pair (`8-14B2`):** **The switching devices most often used in pulse-forming circuits are SCRs and Thyratrons** {{< q "8-14B2" >}}.

---

## Resonant Charging: Doubling Supply Voltage With a Charging Choke (`8-14B1`)

Here is one of the cleverest physics tricks in high-power radar engineering! When the PFN discharges through a matched load impedance ($Z_{\text{load}} = Z_{\text{PFN}}$), the voltage divides evenly in half—meaning if the PFN is charged to $V_{\text{PFN}}$, the pulse reaching the pulse transformer primary is only $\frac{1}{2} V_{\text{PFN}}$.

How can a modulator produce a pulse amplitude **greater** than (or equal to) the DC power supply voltage without building an enormous, bulky, twice-as-high DC supply? By connecting a large **resonant charging choke (inductor, $L_c$)** and a one-way **hold-off (charging) diode** in series between the DC power supply ($E_{\text{DC}}$) and the PFN capacitance ($C_{\text{PFN}}$)!

Watch the LC flywheel physics in action between transmit pulses:
1. When the PFN starts empty ($0\text{ V}$), current rushes from $E_{\text{DC}}$ through the charging choke $L_c$, building a strong magnetic field around the choke.
2. When the PFN reaches $E_{\text{DC}}$, that stored magnetic field in the choke **collapses** and keeps pushing current forward into the PFN—ringing the PFN voltage all the way up to nearly **twice the DC power supply voltage ($2 \times E_{\text{DC}}$)**!
3. At the exact peak of that half-sine resonant swing ($2 \times E_{\text{DC}}$), the series charging diode snaps reverse-biased and **traps** the doubled voltage cleanly on the PFN until the synchronizer fires the SCR/thyratron!

Therefore, **the pulse developed by the modulator may have an amplitude greater than the supply voltage by employing a resonant charging choke** {{< q "8-14B1" >}}! *(Which also directly explains `8-18B1` in Key Topic 18: resonant charging cuts the required high-voltage DC power supply rating in half!)*

{{< diagram src="diagrams/e8-kt14/pfn-artificial-line-and-resonant-charging.svg" caption="Guillemin PFN artificial delay line with series inductors and shunt capacitors (8-14B5), SCR/thyratron switching (8-14B2), pulse shape and duration control (8-14B3, 8-14B4, 8-14B6), and resonant charging choke swinging PFN voltage to ~2× E_DC (8-14B1)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Series INDUCTORS, Shunt CAPACITORS (`8-14B5`):** A PFN mimics a real transmission line (wire = series inductance, insulation = shunt capacitance)—never pick *"series capacitors and shunt inductors"*!
- **Artificial Delay Line = Artificial Transmission Line = PFN (`8-14B3`, `B4`, `B6`):** Don't get tricked by Choice B in `8-14B6` (*"testing the RADAR unit when actual targets are not available"*—that's an **echo box**!). An **artificial transmission line** is simply another name for the **PFN**, used for **determining the shape and duration of pulses**!
- **Exceeding Supply Voltage (`8-14B1`):** Always **employing a resonant charging choke**!

{{< pool-quiz >}}
