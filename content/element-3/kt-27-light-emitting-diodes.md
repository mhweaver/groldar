---
title: "Light Emitting Diodes"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 27
weight: 27
status: "draft"
summary: "LED forward biasing, semiconductor bandgap color physics, standard 20 mA operating limits, series current-limiting resistors, and optoisolators."
questions:
  - "3-27C1"
  - "3-27C2"
  - "3-27C3"
  - "3-27C4"
  - "3-27C5"
  - "3-27C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 27 — 3-27C1 through 3-27C6)"
  - "Original engineering synthesis (public-domain LED physics & current-limiting circuit design)"
---

## Overview & Commercial Radio Context

From front-panel TX/RX status indicators and marine DSC alarm strobes to internal optoisolators and fiber-optic data links, **Light-Emitting Diodes (LEDs)** are everywhere in commercial radio and avionics equipment. Because an LED is a true semiconductor diode—not a resistive incandescent filament bulb—connecting one directly across a 5 V or 12 V supply without current limiting destroys it in milliseconds! This Key Topic explains LED forward biasing, why semiconductor chemistry determines emitted color, standard 20 mA operating limits, series current-limiting resistor sizing, and the optoisolator pairing.

---

## Electroluminescence: Forward Bias and Color Physics

### Forward Bias Required
When an ordinary silicon diode is forward-biased, electrons and holes recombine across the P-N junction and release their excess energy mostly as silent heat (lattice vibrations). An LED is fabricated from **direct-bandgap compound semiconductors** (such as gallium arsenide phosphide or indium gallium nitride) so that when electrons drop across the bandgap to recombine with holes, they release that energy directly as **photons of light**—a process called **electroluminescence**.

Because recombination current only flows when the anode is positive relative to the cathode, **forward bias is required for an LED to produce luminescence** {{< q "3-27C1" >}}. *(Bonus bench caution: LEDs typically have a very low reverse breakdown voltage—often just 5 V—so reverse-biasing an LED on a 12 V bus can also ruin it unless protected by a series or anti-parallel diode.)*

### What Determines an LED's Visible Color?
A common misconception is that changing the voltage or current changes an LED's color, or that colored plastic epoxy lenses create the color (many bright LEDs actually use completely *water-clear* lenses!). In reality, the emitted photon wavelength ($\lambda$) depends strictly on the **bandgap energy ($E_g$)** of the semiconductor crystal compound:

- **Gallium Arsenide (GaAs):** Infrared (~850–940 nm, invisible — used inside optoisolators and remote controls).
- **Gallium Arsenide Phosphide (GaAsP) / Aluminum Gallium Arsenide (AlGaAs):** Red, orange, or yellow (~1.8–2.1 V forward drop).
- **Gallium Phosphide (GaP) / Indium Gallium Nitride (InGaN):** Green, blue, or ultraviolet (~2.2–3.5 V forward drop).

Therefore, **the materials used to construct the device determine the visible color radiated by an LED junction** {{< q "3-27C2" >}}.

---

## Operating Current Limits and Series Resistor Protection

Standard indicator LEDs have an exponential diode I-V curve: once applied voltage passes the LED's forward threshold ($V_F$, typically $1.8\text{ V}$ to $3.3\text{ V}$ depending on color), tiny voltage increases cause current to skyrocket toward destructive levels.

For standard discrete indicator LEDs tested on the FCC Element 3 exam:
- **The approximate operating current of a light-emitting diode is 20 mA** {{< q "3-27C3" >}}.
- Likewise, **the maximum current to safely illuminate a standard indicator LED is 20 mA** {{< q "3-27C4" >}}. *(High-power illumination LEDs used in flashlights or navigation lamps require heat-sinked constant-current drivers at 350 mA–1 A+, but classic panel/board indicator LEDs are universally rated around $20\text{ mA}$ continuous maximum.)*

To keep current pinned safely at or below $20\text{ mA}$, **a series resistor must be connected in series to protect an LED** {{< q "3-27C6" >}}. Sizing that resistor is a one-line Ohm's Law application:

$$R_{\text{series}} = \frac{V_{\text{supply}} - V_F}{I_F}$$

**Worked Bench Example:** Driving a red $2.0\text{ V}$, $20\text{ mA}$ ($0.020\text{ A}$) TX indicator LED from a $12\text{ V DC}$ marine radio rail:
$$R_{\text{series}} = \frac{12\text{ V} - 2.0\text{ V}}{0.020\text{ A}} = \frac{10\text{ V}}{0.020\text{ A}} = 500\ \Omega$$
Using a standard $510\ \Omega$ or $560\ \Omega$ ($\frac{1}{2}\text{ W}$, since $P_R = 10\text{ V} \times 0.02\text{ A} = 0.2\text{ W}$) resistor keeps the LED bright, cool, and long-lived.

---

## Optical Isolation Pairing (Reinforcing Key Topic 19)

When an LED is paired directly opposite a light detector inside a sealed, opaque package so external ambient light is blocked out, **an LED facing a photodiode in a light-tight enclosure is commonly known as an optoisolator** {{< q "3-27C5" >}}. *(Contrast with an **optointerrupter**, which has an open physical slot between the LED and detector so a spinning radar shaft encoder blade or mechanical flag can physically pass through and break the beam!)*

{{< diagram src="diagrams/e3-kt27/led-circuit-and-color-bandgap.svg" caption="Forward-biased LED circuit with 500 Ω series current-limiting resistor for 20 mA (3-27C1, 3-27C3, 3-27C4, 3-27C6), semiconductor bandgap color scale (3-27C2), and light-tight optoisolator pairing (3-27C5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **20 mA Appears Twice (`3-27C3`, `3-27C4`):** Both approximate operating current and safe maximum current for a standard indicator LED on Element 3 are **20 mA**.
- **Color Source (`3-27C2`):** Color comes from the **materials used to construct the device** (semiconductor bandgap)—NOT lens color, voltage, or current.
- **Optoisolator vs. Optointerrupter (`3-27C5`):** *Light-tight enclosure* = **optoisolator** (not optointerrupter, which has an open mechanical slot!).

{{< pool-quiz >}}
