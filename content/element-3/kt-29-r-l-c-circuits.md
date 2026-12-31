---
title: "R-L-C Circuits"
element: 3
subelement: "D"
subelement_title: "Circuits"
key_topic: 29
weight: 29
status: "draft"
summary: "Series vs. parallel R-L-C resonance, impedance curves, circulating current, resonance voltage rise, and in-phase voltage/current at f_r."
questions:
  - "3-29D1"
  - "3-29D2"
  - "3-29D3"
  - "3-29D4"
  - "3-29D5"
  - "3-29D6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement D, Key Topic 29 — 3-29D1 through 3-29D6)"
  - "Original engineering synthesis (public-domain electronics & digital logic fundamentals)"
---

## Overview & Commercial Radio Context

Without electrical **resonance**, radio communication as we know it would be impossible. Every antenna simultaneously picks up thousands of broadcast, marine, aviation, and radar signals across the spectrum; resonant **R-L-C tuned circuits** act as frequency-selective gates that welcome the one channel you want while rejecting everything else. Inside a commercial transceiver, resonant circuits form front-end preselectors, intermediate-frequency (IF) transformers, local oscillator tanks, and transmitter output matching networks. Although **series** and **parallel** R-L-C circuits share the exact same resonant frequency formula ($f_r = \frac{1}{2\pi\sqrt{LC}}$), they behave as dramatic opposites in impedance and current flow—and understanding both their shared traits and their mirror-image contrasts is the key to acing every resonance question.

---

## The Condition of Resonance: Zero Net Reactance and In-Phase Power

Inductive reactance ($X_L = 2\pi f L$) rises linearly with frequency, while capacitive reactance ($X_C = \frac{1}{2\pi f C}$) falls inversely with frequency. At one exact frequency—the **resonant frequency ($f_r$)**—the two magnitudes cross and become exactly equal:

$$X_L = X_C \implies f_r = \frac{1}{2\pi \sqrt{LC}}$$

Because inductive and capacitive reactances have opposite phase signs ($+jX_L$ vs. $-jX_C$, $180^\circ$ apart), at resonance their reactive effects **cancel each other out completely**! With zero net reactance left in the circuit, the entire resonant network behaves purely resistively at $f_r$, with a unity power factor ($\text{PF} = 1.0$, $\theta = 0^\circ$).

Therefore, in *any* resonant circuit (whether series or parallel), **at resonance the voltage across the circuit and the current through the circuit are in phase** {{< q "3-29D6" >}}.

---

## Series R-L-C Resonance: Minimum Impedance, Maximum Current, and Voltage Magnification

In a **series R-L-C circuit**, the resistor $R$, inductor $L$, and capacitor $C$ sit end-to-end in a single loop, so the exact same current flows through all three components. Total series impedance is:

$$Z_{\text{series}} = \sqrt{R^2 + (X_L - X_C)^2}$$

At resonance, $X_L = X_C$, so $(X_L - X_C) = 0$, collapsing the formula to $Z_{\text{series}} = R$:

1. **Impedance at Resonance:** **The approximate magnitude of the impedance of a series R-L-C circuit at resonance is approximately equal to the circuit resistance** {{< q "3-29D2" >}}—its **minimum** possible value across all frequencies!
2. **Current Flow at Resonance:** Because total opposition drops to its bare minimum ($R$), **the current flow in a series R-L-C circuit at resonance is maximum** {{< q "3-29D4" >}} ($I_{\max} = E_{\text{applied}} / R$).
3. **Voltage Magnification Across Reactances:** Here is one of the most startling phenomena in AC electronics! Suppose a $10\text{ V}$ RF source drives a high-$Q$ series resonant circuit with $R = 10\ \Omega$, $X_L = 500\ \Omega$, and $X_C = 500\ \Omega$. At resonance, $X_L$ and $X_C$ cancel out of the *total* impedance, so $Z = 10\ \Omega$ and a full $I = 10\text{ V} / 10\ \Omega = 1\text{ A}$ flows around the loop. Now check the voltage across each individual reactive part:
   - $V_L = I \times X_L = 1\text{ A} \times 500\ \Omega = \mathbf{500\text{ V}}$ (50× the source voltage!)
   - $V_C = I \times X_C = 1\text{ A} \times 500\ \Omega = \mathbf{500\text{ V}}$ (50× the source voltage!)
   How does that obey Kirchhoff's Voltage Law? Because $V_L$ ($+90^\circ$) and $V_C$ ($-90^\circ$) are **$180^\circ$ out of phase** with each other, their sum across the L-C pair cancels to zero, leaving the full $10\text{ V}$ source across $R$—while individual component voltages soar to $Q \times E_{\text{applied}}$! That is why **resonance** is the phenomenon by which **voltage can be greater across reactances in series than the applied voltage** {{< q "3-29D3" >}}—and why capacitors inside high-power antenna tuners must have massive breakdown-voltage ratings!

---

## Parallel R-L-C Resonance (Tank Circuits): High Impedance and Maximum Circulating Current

Now wire the inductor $L$, capacitor $C$, and effective parallel circuit resistance $R$ **in parallel** across the RF source (a classic **parallel tank circuit**). Here, the applied source voltage sits equally across every branch, while branch currents split and interact.

At resonance ($X_L = X_C$), the inductive branch current ($I_L$, lagging voltage by $90^\circ$) and capacitive branch current ($I_C$, leading voltage by $90^\circ$) are equal in size and **$180^\circ$ out of phase**. Instead of drawing continuous reactive current from the external power source, energy simply sloshes back and forth directly between the inductor's magnetic field and the capacitor's electrostatic field—like water sloshing inside a closed tank!

Look carefully at the two distinct currents in a parallel resonant tank (a famous exam distinction!):
- **External *Line* Current (from the source):** Drops to a **minimum** at resonance, because the source only needs to supply small resistive losses—meaning the external tank presents its **maximum** impedance!
- **Internal *Circulating* Current (within the parallel L and C elements):** Swings back and forth at $Q$ times the tiny line current! Thus, **the current flow *within the parallel elements* in a parallel R-L-C circuit at resonance is maximum** {{< q "3-29D5" >}}.

And what about the total **impedance magnitude** seen at the terminals of a parallel R-L-C circuit at resonance? Because the equal-and-opposite susceptances of $L$ and $C$ cancel out cleanly in parallel (leaving an ideal open circuit for the pure LC pair), only the parallel resistive branch $R$ remains across the terminals! Therefore, **the approximate magnitude of the impedance of a parallel R-L-C circuit at resonance is approximately equal to the circuit resistance** {{< q "3-29D1" >}}. *(Note the wording nuance: in an ideal parallel R-L-C circuit with a parallel resistor $R$, $Z_{\text{res}} = R$—which is high compared to the individual reactances $X_L$ and $X_C$, whereas a series R-L-C circuit's resonant impedance equals its low series resistance $R$!)*

### Series vs. Parallel R-L-C Resonance Comparison

| Property at Resonance ($X_L = X_C$) | Series R-L-C Circuit | Parallel R-L-C Circuit (Tank) |
| :--- | :--- | :--- |
| **Voltage-to-Current Phase** | **In phase** ($\theta = 0^\circ$) (`3-29D6`) | **In phase** ($\theta = 0^\circ$) (`3-29D6`) |
| **Impedance Magnitude ($|Z|$)** | **Minimum** — approx. equal to series $R$ (`3-29D2`) | **Maximum** — approx. equal to parallel $R$ (`3-29D1`) |
| **External Source / Line Current** | **Maximum** ($I = E / R$) (`3-29D4`) | **Minimum** ($I = E / R_p$) |
| **Internal Circulating Current (in L & C)** | Same as line current (**Maximum**) | **Maximum** ($I_{\text{circ}} \approx Q \cdot I_{\text{line}}$) (`3-29D5`) |
| **Magnification Effect** | **Voltage** across L or C $= Q \times E_{\text{applied}}$ (`3-29D3`) | **Current** inside L-C loop $= Q \times I_{\text{line}}$ |

{{< diagram src="diagrams/e3-kt29/series-vs-parallel-resonance.svg" caption="Series vs. parallel R-L-C resonance: impedance valleys and peaks, resonance voltage rise, maximum tank circulating current, and in-phase voltage and current at fᵣ (3-29D1–3-29D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Read `3-29D5` Extra Carefully!** Many students memorize "parallel resonance = minimum current" and accidentally pick `Minimum` for `3-29D5`. Look at the exact phrase: *"current flow **within the parallel elements** in a parallel R-L-C circuit at resonance."* External *line* current is minimum, but circulating current **within the parallel elements** is **Maximum**!
- **Both `3-29D1` and `3-29D2` Equal Circuit Resistance:** Both parallel R-L-C (`3-29D1`) and series R-L-C (`3-29D2`) have an impedance at resonance **approximately equal to the circuit resistance** (because $X_L$ and $X_C$ cancel out cleanly in both topologies!).
- **Phase at Resonance (`3-29D6`):** Neither leads nor lags—voltage and current are strictly **in phase**.

{{< pool-quiz >}}
