---
title: "Pulse Forming Networks Modulation"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 14
weight: 14
status: "fact-checked"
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

Discharging a single ordinary capacitor into a magnetron produces an exponentially decaying pulse that causes the magnetron's frequency to drift as voltage drops. To keep the magnetron on a steady microwave frequency with a flat-topped rectangular pulse, [line-type modulators]({{< relref "/element-8/kt-13-modulation.md" >}}) mimic an open-ended coaxial transmission line using a compact ladder of lumped inductors and capacitors called a **Pulse Forming Network (PFN)**—also referred to as an **artificial transmission line** or **artificial delay line**.

## Inside the PFN: Artificial Delay Line (Series L, Shunt C)

A real coaxial cable possesses distributed **series inductance ($L$)** along its conductors and distributed **shunt capacitance ($C$)** between center conductor and shield. Charging an open-ended section of coax to voltage $V$ and discharging it into a matched load ($R_L = Z_0$) produces a flat-topped rectangular pulse whose duration equals twice the cable's one-way electrical propagation delay ($t_{\text{PW}} = 2 \sqrt{L_{\text{total}} C_{\text{total}}}$).

Instead of coiling hundreds of feet of bulky high-voltage coax inside a radar cabinet, engineers build a lumped-element **Guillemin Pulse Forming Network** that reproduces that delay-line behavior in a compact assembly:
* **Component topology:** Pulse-forming networks are composed of **series inductors** and **shunt capacitors** arranged as a low-pass LC ladder {{< q "8-14B5" >}}.
* **Modulating pulse width:** In a modulator, the **pulse-forming network** sets the width of the modulating pulses {{< q "8-14B3" >}}.
* **Shape and duration (three equivalent names):** Because the ladder slows wave propagation just like coax, technical schematics describe the same network as an **artificial delay line** fixing the magnetron pulse's shape and duration {{< q "8-14B4" >}}, or as an **artificial transmission line** governing transmitted pulse shape and duration {{< q "8-14B6" >}}.
* **Switching devices:** The high-current switches most often paired with pulse-forming networks and pulse transformers are **SCRs and thyratrons** {{< q "8-14B2" >}}.

## Resonant Charging: Doubling Supply Voltage With a Charging Choke

When a PFN discharges into a matched load impedance ($Z_{\text{load}} = Z_{\text{PFN}}$), the voltage divides evenly in half—meaning a PFN charged to $V_{\text{PFN}}$ delivers only $\frac{1}{2} V_{\text{PFN}}$ to the pulse transformer primary. To store twice the DC supply voltage on the PFN (so a matched primary receives the full $E_{\text{DC}}$ instead of only $\frac{1}{2} E_{\text{DC}}$—while the pulse transformer secondary steps that pulse much higher to drive the magnetron) without building a larger high-voltage DC supply, designers connect a **resonant charging choke (inductor, $L_c$)** and a one-way **hold-off (charging) diode** in series between the DC supply ($E_{\text{DC}}$) and the PFN capacitance ($C_{\text{PFN}}$).

Between transmit pulses, the LC charging circuit operates in three steps:
1. Starting with the PFN discharged ($0\text{ V}$), current flows from $E_{\text{DC}}$ through the charging choke $L_c$, storing energy in the choke's magnetic field.
2. When the PFN voltage reaches $E_{\text{DC}}$, the collapsing magnetic field in the choke continues driving current forward into the PFN, swinging the PFN voltage up to nearly **twice the DC power supply voltage ($2 \times E_{\text{DC}}$)**.
3. At the peak of that half-sine resonant swing, the series hold-off diode becomes reverse-biased and holds the doubled voltage on the PFN until the synchronizer triggers the SCR or thyratron.

Thus, the modulator develops a charged PFN voltage—and, after step-up transformation, a magnetron drive pulse—well above the raw DC supply voltage by employing a **resonant charging choke** {{< q "8-14B1" >}}—which also lowers the voltage rating required from the [high-voltage power supply]({{< relref "/element-8/kt-18-power-supplies.md" >}}).

{{< diagram src="diagrams/e8-kt14/pfn-artificial-line-and-resonant-charging.svg" caption="Guillemin PFN artificial delay line with series inductors and shunt capacitors (8-14B5), SCR/thyratron switching (8-14B2), pulse shape and duration control (8-14B3, 8-14B4, 8-14B6), and resonant charging choke swinging PFN voltage to ~2× E_DC (8-14B1)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Pulse exceeding DC supply | Uses a **resonant charging choke** (~$2\times E_{\text{DC}}$ swing) | {{< q "8-14B1" >}} |
| PFN switching devices | **SCRs and thyratrons** trigger discharge | {{< q "8-14B2" >}} |
| PFN primary purpose | Determines width of modulating pulses | {{< q "8-14B3" >}} |
| Artificial delay line | Establishes shape and duration of magnetron HV pulse | {{< q "8-14B4" >}} |
| PFN component topology | **Series inductors** and **shunt capacitors** | {{< q "8-14B5" >}} |
| Artificial transmission line | Determines shape and duration of transmitted pulses | {{< q "8-14B6" >}} |

{{< pool-quiz >}}
