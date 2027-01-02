---
title: "Magnetrons"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 12
weight: 12
status: "fact-checked"
summary: "Cavity magnetron diode structure with external magnetic field, grounded anode safety with negative HV cathode pulsing, and pulse rise time for accurate range measurement."
questions:
  - "8-12B1"
  - "8-12B2"
  - "8-12B3"
  - "8-12B4"
  - "8-12B5"
  - "8-12B6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 11 & Module 18 — Cavity Magnetrons (public domain)"
  - "Original engineering synthesis (public-domain magnetron physics, grounding safety, and pulse rise-time ranging)"
---

Developed in 1940 and still powering most commercial marine navigation radars, the **cavity magnetron** is a crossed-field vacuum tube capable of converting a brief $-10\text{ kV}$ DC pulse directly into a $25\text{ kW}$ burst of 9.4 GHz microwave energy at 40%–60% efficiency. Understanding its diode-plus-external-magnet structure (introduced in [Components]({{< relref "/element-3/kt-91-components.md" >}})), why its anode is grounded while negative high voltage pulses the cathode, and why pulse rise time governs range accuracy ties microwave physics directly to shipboard safety and ranging precision.

## Magnetron Structure: A Crossed-Field Diode With an External Magnetic Field

Despite generating tens of kilowatts of microwave oscillation, a magnetron has *no* control grid, screen grid, or suppressor grid—only two internal electrical elements:
1. A central heated cylindrical **cathode** emitting a dense cloud of electrons.
2. A surrounding machined copper **anode block** drilled with an even ring of keyhole-shaped resonant cavities, which act as high-$Q$ LC tank circuits tuned to 3 GHz or 9.4 GHz.

Wrapped externally around the vacuum envelope sits a strong permanent magnet establishing an axial magnetic field perpendicular ("crossed") to the radial electric field between cathode and anode. When a high-voltage pulse arrives, electrons accelerate outward toward the anode and are bent sideways by the external magnetic field into rotating spoke-like clouds that sweep past the resonant cavity openings, exciting microwave oscillations in each cavity.

Two core identification principles follow directly from this structure:
* **Marine RADAR transmitter device:** A **magnetron** is the device used as the transmitter in a marine RADAR system {{< q "8-12B3" >}}.
* **Electrical classification:** The **magnetron** is a type of **diode** that requires an **external magnetic field** {{< q "8-12B4" >}} (it is not a triode, and its magnetic field is supplied externally rather than internally).

## High Voltage on the Cathode, Grounded Anode for Safety

Electrons always travel from the more *negative* cathode to the more *positive* anode; the electron stream depends only on the potential *difference* between them ($V_{\text{anode}} - V_{\text{cathode}} = +10{,}000\text{ V}$). Grounding the cathode (`0 V`) and pulsing the bulky outer copper anode block to `+10,000 V` would place the entire magnetron housing, cooling fins, and bolted waveguide flange at lethal positive voltage. Instead, marine radars **ground the outer copper anode block (`0 V`)** and pulse the insulated inner **cathode** to **`-10,000 V` negative**.

Because the magnetron's heater filament ties directly to the pulsed cathode, the filament leads also carry negative high voltage during operation—a shock hazard emphasized in [Circuits-1]({{< relref "/element-8/kt-09-circuits-1.md" >}}). Keeping the outer anode at chassis ground establishes three core principles:

1. **Where high voltage is applied:** High voltage is applied to the **cathode** of the magnetron {{< q "8-12B1" >}}.
2. **Why negative voltage goes to the cathode:** Negative high voltage is applied to the magnetron cathode instead of positive voltage to the anode so the anode block can remain at ground potential for **safety reasons** {{< q "8-12B5" >}}.
3. **Why the anode stays grounded:** Operating the magnetron's outer anode block at ground potential is standard practice for **safety purposes** {{< q "8-12B6" >}}—not for higher efficiency or greater peak-power ratings.

## Pulse Rise Time and Range Measurement Accuracy

When a marine radar times the round trip of a microwave pulse to calculate target distance down to a few yards, range timing triggers on the **leading edge** of the pulse:

- If the magnetron output pulse snaps cleanly from zero to full peak power (**fast, steep rise time**), the leading edge of the returning echo is sharp and pins target range accurately on the display.
- If the pulse has a sluggish, sloping **rise time** (caused by a failing cathode, weak modulator switch, or misshaped [pulse forming network]({{< relref "/element-8/kt-14-pulse-forming-networks-modulation.md" >}})), the starting instant of the echo blurs across tens of yards and degrades range accuracy.

Therefore, among the magnetron output pulse parameters, **rise time** is what governs accurate range measurement {{< q "8-12B2" >}}. *(By contrast, pulse duration determines minimum range and range resolution between two targets, and trailing-edge **decay time** or pulse **amplitude** do not set the leading-edge timing used to measure range.)*

{{< diagram src="diagrams/e8-kt12/magnetron-cutaway-and-risetime.svg" caption="Cavity magnetron cross-section showing grounded copper anode block (8-12B5, 8-12B6), negative HV cathode (8-12B1), external permanent magnet diode structure (8-12B3, 8-12B4), and fast versus slow pulse rise time affecting range accuracy (8-12B2)." >}}

## Quick Exam Checkpoints

- **Diode with external magnetic field:** A magnetron is a **diode** (not a triode) that requires an **external** magnetic field (not an internal magnetic field).
- **Rise time vs. duration:** Accurate range measurement depends on a sharp pulse **rise time** rather than pulse duration or amplitude.
- **Cathode HV and grounded anode:** Applying negative high voltage to the **cathode** keeps the outer **anode** block at ground potential strictly for **safety**.

{{< pool-quiz >}}
