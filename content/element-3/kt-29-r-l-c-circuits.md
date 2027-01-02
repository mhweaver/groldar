---
title: "R-L-C Circuits"
element: 3
subelement: "D"
subelement_title: "Circuits"
key_topic: 29
weight: 29
status: "ai-reviewed"
summary: "Series vs. parallel R-L-C resonance, impedance curves, circulating current, resonance voltage rise, and in-phase voltage/current at resonance."
questions:
  - "3-29D1"
  - "3-29D2"
  - "3-29D3"
  - "3-29D4"
  - "3-29D5"
  - "3-29D6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement D, Key Topic 29 — 3-29D1 through 3-29D6)"
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
  - "U.S. Navy NEETS Module 9 — Introduction to Wave-Generation and Wave-Shaping Circuits (NAVEDTRA 14181)"

---

Every antenna simultaneously intercepts thousands of broadcast, marine, aviation, and radar signals across the spectrum, and resonant **R-L-C tuned circuits** act as frequency-selective gates that admit a desired channel while rejecting everything else. Inside a commercial transceiver, resonant circuits form front-end preselectors, intermediate-frequency (IF) [filters]({{< relref "/element-3/kt-47-filters.md" >}}), local oscillator tanks, and transmitter [resonance tuning networks]({{< relref "/element-3/kt-54-resonance-tuning-networks.md" >}}). Although **series** and **parallel** R-L-C circuits share the same resonant frequency equation ($f_r = \frac{1}{2\pi\sqrt{LC}}$), they behave as opposites in impedance and current flow at resonance.

## The Condition of Resonance: Zero Net Reactance and In-Phase Power

Inductive reactance ($X_L = 2\pi f L$) rises linearly with frequency, while capacitive reactance ($X_C = \frac{1}{2\pi f C}$) falls inversely with frequency. At one exact frequency—the **resonant frequency ($f_r$)**—the two magnitudes cross and become equal:

$$X_L = X_C \implies f_r = \frac{1}{2\pi \sqrt{LC}}$$

As developed in [Impedance Networks-1]({{< relref "/element-3/kt-16-impedance-networks-1.md" >}}), inductive and capacitive reactances carry opposite phase signs ($+jX_L$ versus $-jX_C$, $180^\circ$ apart), so at resonance their reactive effects cancel completely. With zero net reactance remaining, the resonant network behaves purely resistively at $f_r$, with a unity power factor ($\text{PF} = 1.0$, $\theta = 0^\circ$).

In *any* resonant circuit (whether series or parallel), voltage across the circuit and current through it sit strictly **in phase** at resonance {{< q "3-29D6" >}}.

## Series R-L-C Resonance: Minimum Impedance, Maximum Current, and Voltage Magnification

In a **series R-L-C circuit**, the resistor $R$, inductor $L$, and capacitor $C$ sit end-to-end in a single loop, so the same current flows through all three components. Total series impedance is:

$$Z_{\text{series}} = \sqrt{R^2 + (X_L - X_C)^2}$$

At resonance, $X_L = X_C$, so $(X_L - X_C) = 0$ and the expression reduces to $Z_{\text{series}} = R$:

1. **Impedance at Resonance:** The magnitude of the impedance of a series R-L-C circuit at resonance drops to its minimum across all frequencies, approximately equal to the **circuit resistance** {{< q "3-29D2" >}}.
2. **Current Flow at Resonance:** Because total opposition drops to its minimum ($R$), the current flow in a series R-L-C circuit at resonance is **maximum** {{< q "3-29D4" >}} ($I_{\max} = E_{\text{applied}} / R$).
3. **Voltage Magnification Across Reactances:** This reactive cancellation produces a striking effect across the individual reactive elements. Suppose a $10\text{ V}$ RF source drives a high-$Q$ series resonant circuit with $R = 10\ \Omega$, $X_L = 500\ \Omega$, and $X_C = 500\ \Omega$. At resonance, $X_L$ and $X_C$ cancel out of the *total* impedance, so $Z = 10\ \Omega$ and $I = 10\text{ V} / 10\ \Omega = 1\text{ A}$ flows around the loop. Across each individual reactive part, however, the voltage is:
   - $V_L = I \times X_L = 1\text{ A} \times 500\ \Omega = \mathbf{500\text{ V}}$ ($50\times$ the source voltage)
   - $V_C = I \times X_C = 1\text{ A} \times 500\ \Omega = \mathbf{500\text{ V}}$ ($50\times$ the source voltage)
   This still obeys Kirchhoff's Voltage Law because $V_L$ ($+90^\circ$) and $V_C$ ($-90^\circ$) are $180^\circ$ out of phase with each other: their sum across the L-C pair cancels to zero, leaving the $10\text{ V}$ source across $R$ while individual component voltages rise to $Q \times E_{\text{applied}}$. That is why **resonance** is the condition by which voltage across series reactances can exceed the applied voltage {{< q "3-29D3" >}}, and why capacitors inside high-power antenna tuners require high breakdown-voltage ratings.

## Parallel R-L-C Resonance (Tank Circuits): High Impedance and Maximum Circulating Current

Now wire the inductor $L$, capacitor $C$, and effective parallel circuit resistance $R$ **in parallel** across the RF source to form a **parallel tank circuit**. Here, the applied source voltage sits equally across every branch, while branch currents split and interact.

At resonance ($X_L = X_C$), the inductive branch current ($I_L$, lagging voltage by $90^\circ$) and capacitive branch current ($I_C$, leading voltage by $90^\circ$) are equal in size and $180^\circ$ out of phase. Instead of drawing continuous reactive current from the external power source, energy oscillates back and forth directly between the inductor's magnetic field and the capacitor's electrostatic field.

Distinguish carefully between the two currents in a parallel resonant tank:
- **External *Line* Current (from the source):** Drops to a **minimum** at resonance, because the source only needs to supply small resistive losses—meaning the external tank presents its **maximum** impedance.
- **Internal *Circulating* Current (within the parallel L and C elements):** Swings back and forth at $Q$ times the small line current, so current inside the parallel elements peaks at its **maximum** {{< q "3-29D5" >}}.

At the terminals of a parallel R-L-C circuit, the equal-and-opposite susceptances of $L$ and $C$ cancel out in parallel (leaving an ideal open circuit for the pure LC pair), so only the parallel resistive branch $R$ remains across the terminals. The magnitude of a parallel R-L-C circuit's resonant impedance is approximately equal to the **circuit resistance** {{< q "3-29D1" >}}. *(In an ideal parallel R-L-C circuit with a parallel resistor $R$, $Z_{\text{res}} = R$—high compared to the individual reactances $X_L$ and $X_C$, whereas a series R-L-C circuit's resonant impedance equals its low series resistance $R$.)*

### Series vs. Parallel R-L-C Resonance Comparison

| Property at Resonance ($X_L = X_C$) | Series R-L-C Circuit | Parallel R-L-C Circuit (Tank) |
| :--- | :--- | :--- |
| **Voltage-to-Current Phase** | **In phase** ($\theta = 0^\circ$) | **In phase** ($\theta = 0^\circ$) |
| **Impedance Magnitude ($|Z|$)** | **Minimum** — approx. equal to series $R$ | **Maximum** — approx. equal to parallel $R$ |
| **External Source / Line Current** | **Maximum** ($I = E / R$) | **Minimum** ($I = E / R_p$) |
| **Internal Circulating Current (in L & C)** | Same as line current (**Maximum**) | **Maximum** ($I_{\text{circ}} \approx Q \cdot I_{\text{line}}$) |
| **Magnification Effect** | **Voltage** across L or C $= Q \times E_{\text{applied}}$ | **Current** inside L-C loop $= Q \times I_{\text{line}}$ |

{{< diagram src="diagrams/e3-kt29/series-vs-parallel-resonance.svg" caption="Series vs. parallel R-L-C resonance: impedance valleys and peaks, resonance voltage rise, maximum tank circulating current, and in-phase voltage and current at fᵣ (3-29D1–3-29D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Phase at resonance | Voltage and current are strictly in phase ($\theta = 0^\circ$) | {{< q "3-29D6" >}} |
| Series resonant impedance | Minimum, approximately equal to circuit resistance | {{< q "3-29D2" >}} |
| Series resonant current | Maximum ($I = E / R$) | {{< q "3-29D4" >}} |
| Voltage magnification | Resonance lets $V_L$ or $V_C$ exceed applied voltage | {{< q "3-29D3" >}} |
| Parallel circulating current | Maximum inside L and C (even while line current is minimum) | {{< q "3-29D5" >}} |
| Parallel resonant impedance | Maximum, approximately equal to parallel circuit resistance | {{< q "3-29D1" >}} |

{{< pool-quiz >}}
