---
title: "Light Emitting Diodes"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 27
weight: 27
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 7 — Introduction to Solid-State Devices and Power Supplies (NAVEDTRA 14179)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"

---

Front-panel transmit/receive indicators, DSC alarm strobes, and internal optical isolation links all depend on **Light-Emitting Diodes (LEDs)**. Because an LED behaves as a semiconductor diode rather than a resistive filament lamp, connecting one directly across a 5 V or 12 V supply without current limiting destroys the junction in milliseconds. Reliable LED circuits depend on proper forward biasing, semiconductor bandgap materials that set emitted color, standard 20 mA operating limits, series current-limiting resistors, and light-tight pairings with [photoconductive devices]({{< relref "/element-3/kt-19-photoconductive-devices.md" >}}).

## Electroluminescence: Forward Bias and Color Physics

### Forward Bias Required
When an ordinary silicon [diode]({{< relref "/element-3/kt-24-diodes.md" >}}) is forward-biased, electrons and holes recombine across the P-N junction and release their excess energy mostly as heat (lattice vibrations). An LED is fabricated from **direct-bandgap compound semiconductors** (such as gallium arsenide phosphide or indium gallium nitride) so that when electrons drop across the bandgap to recombine with holes, they release that energy directly as **photons of light**—a process called **electroluminescence**.

Because recombination current only flows when the anode is positive relative to the cathode, an LED requires **forward bias** to emit light {{< q "3-27C1" >}}. *(Practical note: LEDs typically have a low reverse breakdown voltage—often around 5 V—so reverse-biasing an LED on a 12 V bus can damage it unless protected by a series or anti-parallel diode.)*

### What Determines an LED's Visible Color?
A common misconception is that changing the voltage or current changes an LED's color, or that colored plastic epoxy lenses create the color (many bright LEDs use completely *water-clear* lenses). In reality, the emitted photon wavelength ($\lambda$) depends strictly on the **bandgap energy ($E_g$)** of the semiconductor crystal compound:

- **Gallium Arsenide (GaAs):** Infrared (~850–940 nm, invisible — used inside optoisolators and remote controls).
- **Gallium Arsenide Phosphide (GaAsP) / Aluminum Gallium Arsenide (AlGaAs):** Red, orange, or yellow (~1.8–2.1 V forward drop).
- **Gallium Phosphide (GaP) / Indium Gallium Nitride (InGaN):** Green, blue, or ultraviolet (~2.2–3.5 V forward drop).

Because bandgap energy is fixed by the crystal chemistry, the **construction materials** determine an LED's visible color {{< q "3-27C2" >}}.

## Operating Current Limits and Series Resistor Protection

Standard indicator LEDs have an exponential diode I-V curve: once applied voltage passes the LED's forward threshold ($V_F$, typically $1.8\text{ V}$ to $3.3\text{ V}$ depending on color), small voltage increases cause current to climb rapidly toward destructive levels.

For standard discrete indicator LEDs, the nominal operating current sits right around **20 mA** {{< q "3-27C3" >}}—which also doubles as the safe **continuous maximum** rating for illuminating the device {{< q "3-27C4" >}} without shortening lifespan or burning out the die. *(High-power illumination LEDs used in flashlights or navigation lamps require heat-sinked constant-current drivers at 350 mA–1 A or more, unlike small panel and board indicators.)*

To keep current safely at or below $20\text{ mA}$, add a **series resistor** to limit current and protect the junction {{< q "3-27C6" >}}. Sizing that resistor is a direct Ohm's Law calculation:

$$R_{\text{series}} = \frac{V_{\text{supply}} - V_F}{I_F}$$

**Worked Bench Example:** Driving a red $2.0\text{ V}$, $20\text{ mA}$ ($0.020\text{ A}$) TX indicator LED from a $12\text{ V DC}$ marine radio rail:
$$R_{\text{series}} = \frac{12\text{ V} - 2.0\text{ V}}{0.020\text{ A}} = \frac{10\text{ V}}{0.020\text{ A}} = 500\ \Omega$$
Using a standard $510\ \Omega$ or $560\ \Omega$ ($\frac{1}{2}\text{ W}$, since $P_R = 10\text{ V} \times 0.02\text{ A} = 0.2\text{ W}$) resistor keeps the LED bright, cool, and reliable.

## Using LEDs Beyond Panel Indicators

LEDs also work inside sealed signal paths where no operator ever sees the light. When an LED faces a photodiode (or phototransistor) inside a light-tight, opaque enclosure so ambient room light is blocked out, the pair forms an **optoisolator** (or optocoupler) {{< q "3-27C5" >}}—transferring logic or control signals across a physical air gap with thousands of volts of electrical isolation between stages. *(Contrast this with an **optointerrupter**, which leaves an open physical slot between the LED and detector so a spinning radar shaft encoder blade or mechanical flag can pass through and break the beam.)*

{{< diagram src="diagrams/e3-kt27/led-circuit-and-color-bandgap.svg" caption="Forward-biased LED circuit with 500 Ω series current-limiting resistor for 20 mA (3-27C1, 3-27C3, 3-27C4, 3-27C6), semiconductor bandgap color scale (3-27C2), and light-tight optoisolator pairing (3-27C5)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| LED biasing | Requires forward bias for electroluminescence | {{< q "3-27C1" >}} |
| Visible color | Set by semiconductor materials (bandgap), not lens or current | {{< q "3-27C2" >}} |
| Nominal vs. max current | Typical operating current and safe max both sit at 20 mA | {{< q "3-27C3" >}}, {{< q "3-27C4" >}} |
| Current protection | Connect a series resistor to limit current | {{< q "3-27C6" >}} |
| Light-tight LED pair | LED facing photodiode in opaque package = optoisolator | {{< q "3-27C5" >}} |

{{< pool-quiz >}}
