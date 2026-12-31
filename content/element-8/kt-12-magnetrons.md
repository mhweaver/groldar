---
title: "Magnetrons"
element: 8
subelement: "B"
subelement_title: "Transmitting Systems"
key_topic: 12
weight: 12
status: "draft"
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

## Overview & Shipboard Context

Invented in 1940 and still powering the vast majority of commercial marine navigation radars today, the **cavity magnetron** is a masterpiece of crossed-field microwave physics: a rugged, compact, self-contained vacuum tube capable of turning a brief $-10\text{ kV}$ DC pulse directly into a $25\text{ kW}$ burst of 9.4 GHz microwave energy at 40%–60% efficiency! Every shipboard radar technician must understand its **diode-plus-external-magnet structure**, why its **anode is grounded** while **negative high voltage drives the cathode**, and why a **razor-sharp pulse rise time** is essential for accurate nautical-mile ranging.

---

## Magnetron Structure: A Crossed-Field Diode With an External Magnetic Field

Despite producing tens of kilowatts of microwave oscillation, a magnetron has **NO control grid, screen grid, or suppressor grid**—only **two** internal electrical elements:
1. A central heated cylindrical **cathode** emitting a dense cloud of electrons.
2. A surrounding solid machined copper **anode block** drilled with an even ring of keyhole-shaped resonant cavities (which act like tiny high-$Q$ LC tank circuits tuned to 3 GHz or 9.4 GHz!).

Wrapped externally around the vacuum envelope sits a massive, horseshoe-shaped permanent magnet establishing a strong axial magnetic field perpendicular ("crossed") to the radial electric field between cathode and anode. When a high-voltage pulse fires, electrons accelerate outward toward the anode, get bent sideways by the external magnetic field into swirling spoke-like clouds ("pinwheel" trajectories) that whistle past the resonant cavity openings—shock-exciting intense microwave oscillations just like blowing across the mouth of a glass bottle!

Check both core identification facts:
* **Marine RADAR Transmitter Device:** **A magnetron is the device used as a transmitter in a marine RADAR system** {{< q "8-12B3" >}}.
* **Electrical Classification:** **The magnetron is a type of diode that requires an external magnetic field** {{< q "8-12B4" >}} *(never a triode, and its magnetic field is **external**, not internal!)*.

---

## High Voltage on the Cathode, Grounded Anode for Safety

Remember that electrons always travel from the more *negative* cathode to the more *positive* anode—physics only cares about the *difference* in voltage between them ($V_{\text{anode}} - V_{\text{cathode}} = +10{,}000\text{ V}$). Engineers have two equivalent choices:
- Ground the cathode (`0 V`) and pulse the bulky outer copper anode block to `+10,000 V` (extremely dangerous—the entire metal magnetron body, cooling fins, and bolted waveguide flange would sit at lethal +10 kV!).
- **Ground the outer copper anode block (`0 V`)** and pulse the small, deeply insulated inner **cathode** down to **`-10,000 V` negative**!

Because grounding the anode keeps the magnetron's heavy metal housing, heatsink fins, and attached waveguide flange safely at **0 V chassis ground**, every shipboard marine radar uses negative cathode pulsing! That single engineering decision answers three separate Element 8 questions cleanly:

1. **Where High Voltage Is Applied:** **High voltage is applied to the cathode of the magnetron** {{< q "8-12B1" >}}.
2. **Why Negative Voltage Goes to the Cathode:** **Engineers normally apply negative high voltage to the magnetron cathode instead of positive voltage to the anode so the anode block can remain at ground potential for safety reasons** {{< q "8-12B5" >}}.
3. **Why the Anode Stays Grounded:** **Operating the magnetron's outer anode block at ground potential is standard practice strictly for safety purposes** {{< q "8-12B6" >}}.

---

## Pulse Rise Time & Range Measurement Accuracy (`8-12B2`)

When a marine radar times the round trip of a microwave pulse to calculate target distance down to a few yards, *which exact part* of the transmitted and returning pulse triggers the distance measurement? **The very first leading edge!**

- If the magnetron output pulse snaps instantaneously from zero to full peak power (**fast, steep rise time**), the leading edge of the returning echo is razor-sharp, pinning target range accurately on the PPI display.
- If the pulse has a sluggish, sloping **rise time** (e.g., from a failing cathode, weak modulator, or poorly shaped PFN), the exact starting instant of the echo blurs across dozens of yards, degrading range accuracy!

Therefore, **among the magnetron output pulse parameters, rise time is what governs accurate range measurement** {{< q "8-12B2" >}}. *(Contrast: Pulse **duration/width** determines *minimum range* and *range resolution* between two targets, whereas **rise time** determines **range measurement accuracy** of a target's leading edge!)*

{{< diagram src="diagrams/e8-kt12/magnetron-cutaway-and-risetime.svg" caption="Cavity magnetron cross-section showing grounded copper anode block (8-12B5, 8-12B6), negative HV cathode (8-12B1), external permanent magnet diode structure (8-12B3, 8-12B4), and fast versus slow pulse rise time affecting range accuracy (8-12B2)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Magnetron = DIODE + EXTERNAL Magnetic Field (`8-12B4`):** Reject "internal magnetic field" (Choice A) and "triode" (Choice B)—always choose **Choice D (A type of diode that requires an external magnetic field)**!
- **Rise Time vs. Duration (`8-12B2`):** Accurate range measurement depends on **rise time** (leading edge sharpness), NOT duration or amplitude!
- **HV on Cathode, Ground on Anode (`8-12B1`, `B5`, `B6`):** All three questions reinforce the same rule: **negative HV on the cathode** lets the **anode sit at ground potential for safety**.

{{< pool-quiz >}}
