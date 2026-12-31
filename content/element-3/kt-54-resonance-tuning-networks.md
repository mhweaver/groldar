---
title: "Resonance - Tuning Networks"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 54
weight: 54
status: "draft"
summary: "L, Pi, and Pi-L RF output impedance-matching networks, resonance (X_C = X_L), and harmonic suppression."
questions:
  - "3-54G1"
  - "3-54G2"
  - "3-54G3"
  - "3-54G4"
  - "3-54G5"
  - "3-54G6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain radio, modulation & power-source theory)"
---

## Overview & Commercial Radio Context

The output transistor or vacuum tube of a commercial RF transmitter almost never happens to have an exact $50\text{-ohm}$ output impedance—a solid-state 12 V mobile PA might present $3\text{ to }5\ \Omega$, while a high-voltage vacuum-tube HF linear amplifier might present $2{,}500\ \Omega$! To achieve maximum power transfer into a $50\text{-ohm}$ coaxial transmission line—and simultaneously crush unwanted 2nd, 3rd, and 4th harmonics so the station obeys strict FCC spurious-emission rules—engineers connect a resonant reactive **impedance-matching network** between the final amplifier and the antenna feedline. This Key Topic defines resonance and compares the three workhorse transmitter output matching topologies: **L**, **Pi**, and **Pi-L** networks.

---

## Resonant Frequency Definition

Recall from Key Topic 29 that inductive reactance ($X_L = 2\pi f L$) rises with frequency while capacitive reactance ($X_C = \frac{1}{2\pi f C}$) falls with frequency. **The resonant frequency in an electrical circuit is the frequency at which capacitive reactance equals inductive reactance** {{< q "3-54G3" >}} ($X_C = X_L$, yielding $f_r = \frac{1}{2\pi\sqrt{LC}}$). At resonance, opposing reactances cancel and the network transfers RF energy cleanly with unity power factor.

---

## The Three Classic RF Output Matching Networks: L, Pi, and Pi-L

Between the final amplifying device (transistor collector/drain or tube plate) and the $50\text{-ohm}$ coaxial transmission line, **the three network types commonly used to match an amplifying device to a transmission line are the L network, pi network, and pi-L network** {{< q "3-54G4" >}}. Each builds progressively on the previous one by adding reactive filtering poles:

### 1. L-Network (2 Reactive Components)
Shaped schematically like the uppercase letter **L** (or inverted L), **an L-network is a network consisting of an inductor and a capacitor** {{< q "3-54G1" >}}—one connected in series with the signal path and one in shunt to ground.
- **Pros:** Simplest possible lossless reactive impedance transformer (only 2 parts; widely used inside automatic marine HF antenna tuners!).
- **Cons:** Fixed loaded $Q$ determined strictly by the impedance ratio, and modest harmonic attenuation (a 2-pole low-pass filter, rolling off at ~12 dB/octave).

### 2. Pi-Network (3 Reactive Components)
Shaped like the Greek letter **$\pi$** (two vertical shunt legs bridged across the top by one horizontal series element), **a pi-network is a network consisting of one inductor and two capacitors, or two inductors and one capacitor** {{< q "3-54G2" >}}.
- In transmitter outputs, the **low-pass pi-network** (shunt **tuning capacitor $C_1$** $\rightarrow$ series **tank inductor $L$** $\rightarrow$ shunt **loading capacitor $C_2$**) is an all-time RF classic: $C_1$ and $C_2$ give independent control over both impedance transformation and circuit $Q$, while the 3-pole low-pass ladder rolls off harmonics at ~18 dB/octave.

### 3. Pi-L Network (4 Reactive Components — Greatest Harmonic Suppression!)
Take a standard low-pass **Pi-network** ($C_1 - L_1 - C_2$) and bolt an extra series output **L-section** inductor ($L_2$) right onto its output—creating a four-element cascade!
- Formally, **a pi-L network is a network consisting of two inductors and two capacitors** {{< q "3-54G5" >}} ($C_1, L_1, C_2, L_2$).
- Because it stacks an extra low-pass filtering stage onto the standard pi-network (boosting harmonic rejection by an additional 10–15 dB at the 2nd harmonic and even more at higher harmonics, while also smoothing extreme high-to-low impedance transformations in two gentler steps!), **the pi-L network provides the greatest harmonic suppression** {{< q "3-54G6" >}} among L, inverse-L, pi, and pi-L matching networks!

### Matching Network Comparison Table

| Network | Schematic Shape | Reactive Component Count | Harmonic Suppression | Key Notes |
| :--- | :---: | :--- | :--- | :--- |
| **L-Network** | `L` / `Γ` | **1 inductor + 1 capacitor** (2 parts, `3-54G1`) | Basic (2-pole) | Simplest; fixed Q; standard in auto-tuners |
| **Pi-Network** | `π` | **1 L + 2 C** (or **2 L + 1 C**) (3 parts, `3-54G2`) | Strong (3-pole) | Classic transmitter output tank; adjustable Q |
| **Pi-L Network** | `π` + `L` | **2 inductors + 2 capacitors** (4 parts, `3-54G5`) | **Greatest** (4-pole, `3-54G6`) | Extra series $L_2$ crushes 2nd/3rd harmonics |

{{< diagram src="diagrams/e3-kt54/l-pi-pil-matching-networks.svg" caption="Comparison of L-network (2 parts), Pi-network (3 parts), and Pi-L network (4 parts — greatest harmonic suppression) (3-54G1–3-54G6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **No Resistors in Lossless RF Matching Networks (`3-54G2`):** Reject Choice A (*"capacitor, resistor and inductor"*)—RF transmitter matching networks use lossless reactive **inductors and capacitors** only!
- **Count the Parts Directly:** **L** = 2 parts (1 L + 1 C, `3-54G1`); **Pi** = 3 parts (1 L + 2 C or 2 L + 1 C, `3-54G2`); **Pi-L** = 4 parts (2 L + 2 C, `3-54G5`) = **Greatest harmonic suppression** (`3-54G6`).
- **Trio Question (`3-54G4`):** **L network, pi network, and pi-L network** (ignore invented distractors like "Pi-C", "M", or "Z" networks!).

{{< pool-quiz >}}
