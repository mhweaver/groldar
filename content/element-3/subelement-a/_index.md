---
title: "Subelement A: Principles"
element: 3
subelement: "A"
subelement_title: "Principles"
weight: 1
status: "fact-checked"
summary: "The physical behavior of electric and magnetic fields, real-world conductors and dielectrics, semiconductor junctions, AC waveforms, and power transfer that underpins every circuit in Element 3."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement A: Key Topics 1–8)"
  - "U.S. Navy NEETS Module 1 — Introduction to Matter, Energy, and Direct Current (NAVEDTRA 14173)"
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 7 — Introduction to Solid-State Devices and Power Supplies (NAVEDTRA 14179)"
---

Before you calculate a single component value or trace a receiver schematic, you need a solid physical picture of how electricity actually behaves inside real materials. Subelement A establishes that intuition. Every later chapter in Element 3—from resonant tuning networks and transistor amplifiers to RF transmission lines and marine corrosion—rests on the physical relationships introduced in **Key Topics 1 through 8**.

## Physical Foundations of Radio Hardware

Rather than memorizing disconnected definitions, read Subelement A as three linked questions that build directly into one another:

### 1. Where Does Electrical Energy Go? (KT 1, KT 2, KT 4, KT 8)
Every passive circuit element interacts with energy in one of two ways: resistors convert electrical energy permanently into heat (true power in watts), while capacitors and inductors temporarily store energy in **electric fields** and **magnetic fields** ([KT 1]({{< relref "/element-3/kt-01-electrical-elements.md" >}})). Understanding magnetism—how current creates flux, how core permeability opposes magnetic reluctance, and how Lenz's law generates self-induced back EMF whenever current tries to change ([KT 2]({{< relref "/element-3/kt-02-magnetism.md" >}}))—explains *why* an inductor opposes alternating current more strongly as frequency rises ($X_L = 2\pi fL$).

That same physical behavior explains how components combine in real networks ([KT 4]({{< relref "/element-3/kt-04-resistance-capacitance-inductance.md" >}}))—why inductors add in series while capacitors add in parallel, and why a bypass capacitor offers an easy low-reactance escape path for AC without shorting DC. It also clarifies the difference between **true power** dissipated in resistance, **reactive power** sloshing back and forth without doing net work, and the **maximum power transfer** condition that governs every RF matching stage you will study later ([KT 8]({{< relref "/element-3/kt-08-conduction.md" >}})).

### 2. Why Do Real Materials and Semiconductors Behave Imperfectly? (KT 3, KT 4, KT 5, KT 8)
Textbook wires have zero resistance and ideal insulators leak nothing, but commercial radio gear lives on ships, aircraft, and towers. Conductor resistance scales directly with length and resistivity and inversely with cross-sectional area ([KT 8]({{< relref "/element-3/kt-08-conduction.md" >}})), while the availability of free electrons ranks metals like silver, copper, and gold ([KT 4]({{< relref "/element-3/kt-04-resistance-capacitance-inductance.md" >}}), [KT 8]({{< relref "/element-3/kt-08-conduction.md" >}})). Once frequencies climb into RF and UHF, alternating current crowds toward the outer surface of a conductor (**skin effect**), dielectric losses limit which insulators survive UHF fields, and dissimilar metals in marine environments form galvanic cells unless protected by sacrificial zinc anodes ([KT 3]({{< relref "/element-3/kt-03-materials.md" >}})).

Passive materials can only dissipate or store energy; **semiconductors** ([KT 5]({{< relref "/element-3/kt-05-semi-conductors.md" >}})) allow a small electrical control signal to steer a much larger current. Here you meet the physical constraints that govern diodes, BJTs, JFETs, and MOSFETs—reverse voltage ratings (PIV), junction-temperature limits on forward current, fragile MOSFET gate oxides protected by Zener diodes, and the stark contrast between voltage-controlled high-impedance FETs and current-controlled BJTs.

### 3. How Do We Describe and Measure Time-Varying Signals? (KT 6, KT 7)
Radio work deals with alternating waveforms, not flat DC lines. Seeing how uniform circular motion generates a pure sine wave—and how non-sinusoidal shapes like square waves (odd harmonics) and sawtooth waves (all integer harmonics) are built by stacking sine waves together ([KT 7]({{< relref "/element-3/kt-07-waveforms.md" >}}))—gives you the frequency-domain intuition you will rely on when filtering harmonics out of transmitters. Because an AC waveform spends most of its cycle below its peak, Subelement A connects waveform geometry directly to measurement ([KT 6]({{< relref "/element-3/kt-06-electrical-measurements.md" >}})): **RMS (effective) voltage** tells you the equivalent DC voltage that produces the same heating power, tying peak, average, and peak-to-peak oscilloscope readings back to real energy.

## From Physical Intuition to Equations

As you work through Key Topics 1–8 below, focus on *cause and effect* rather than isolated facts: changing current creates changing flux, changing flux creates opposition, opposition scales with frequency, and real materials impose physical limits. In [**Subelement B**]({{< relref "/element-3/subelement-b/_index.md" >}}), you will turn these exact physical relationships into working equations.
