---
title: "Resonance - Tuning Networks"
element: 3
subelement: "G"
subelement_title: "Transmitters"
key_topic: 54
weight: 54
status: "ai-reviewed"
summary: "L, Pi, and Pi-L RF output impedance-matching networks, reactive cancellation at resonance, and harmonic suppression."
questions:
  - "3-54G1"
  - "3-54G2"
  - "3-54G3"
  - "3-54G4"
  - "3-54G5"
  - "3-54G6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

An RF power transistor or vacuum tube rarely exhibits a $50\ \Omega$ output impedance: a 12 V mobile solid-state amplifier might present $3\text{ to }5\ \Omega$, whereas a high-voltage vacuum-tube HF linear stage may present $2{,}500\ \Omega$. To transform that output impedance to a $50\ \Omega$ [transmission line]({{< relref "/element-3/kt-66-transmission-lines.md" >}}) for maximum power transfer—while attenuating 2nd, 3rd, and higher harmonics to meet FCC spurious-emission limits—transmitters place a resonant reactive matching network between the final amplifier and the feedline.

## Resonant Frequency Definition

As developed in [R-L-C Circuits]({{< relref "/element-3/kt-29-r-l-c-circuits.md" >}}), inductive reactance ($X_L = 2\pi f L$) rises with frequency while capacitive reactance ($X_C = \frac{1}{2\pi f C}$) falls with frequency. **Resonance** occurs in an electrical circuit at the frequency where capacitive reactance equals inductive reactance {{< q "3-54G3" >}} ($X_C = X_L$, giving $f_r = \frac{1}{2\pi\sqrt{LC}}$). At that frequency, opposing reactances cancel and the network transfers RF energy with unity power factor.

## The Three Classic RF Output Matching Networks: L, Pi, and Pi-L

Between the final amplifying device (transistor collector or drain, or vacuum-tube plate) and a coaxial transmission line or [antenna system]({{< relref "/element-3/kt-63-antenna-theory.md" >}}), three standard topologies handle impedance matching: the L network, pi network, and pi-L network {{< q "3-54G4" >}}. Each builds on the previous topology by adding reactive filtering poles:

### 1. L-Network (2 Reactive Components)
Shaped schematically like the uppercase letter **L** (or inverted L), an **L-network** consists of an inductor and a capacitor {{< q "3-54G1" >}}—one connected in series with the signal path and one in shunt to ground.
- **Advantages:** Simplest lossless reactive impedance transformer (two components, widely used inside automatic marine HF antenna tuners).
- **Limitations:** Loaded $Q$ is fixed solely by the impedance ratio, and harmonic attenuation is modest (a two-pole low-pass filter rolling off at roughly 12 dB/octave).

### 2. Pi-Network (3 Reactive Components)
Shaped like the Greek letter **$\pi$** (two vertical shunt legs bridged across the top by one horizontal series element), a **pi-network** consists of one inductor and two capacitors, or two inductors and one capacitor {{< q "3-54G2" >}}.
- In transmitter outputs, the low-pass pi-network (shunt tuning capacitor $C_1$ $\rightarrow$ series tank inductor $L$ $\rightarrow$ shunt loading capacitor $C_2$) gives independent control over both impedance transformation and circuit $Q$, while the three-pole low-pass ladder attenuates harmonics at roughly 18 dB/octave.

### 3. Pi-L Network (4 Reactive Components — Greatest Harmonic Suppression)
Adding an extra series output inductor ($L_2$) onto the output of a standard low-pass **Pi-network** ($C_1 - L_1 - C_2$) creates a four-element cascade.
- A **pi-L network** consists of two inductors and two capacitors {{< q "3-54G5" >}} ($C_1, L_1, C_2, L_2$).
- Because it stacks an additional low-pass filtering stage onto the standard pi-network—boosting 2nd-harmonic rejection by another 10–15 dB while smoothing large high-to-low impedance transformations in two gentler steps—the **pi-L network** provides the greatest harmonic suppression {{< q "3-54G6" >}} among these matching topologies.

### Matching Network Comparison Table

| Network | Schematic Shape | Reactive Component Count | Harmonic Suppression | Key Notes |
| :--- | :---: | :--- | :--- | :--- |
| **L-Network** | `L` / `Γ` | 1 inductor + 1 capacitor (2 parts) | Basic (2-pole) | Simplest; fixed $Q$; common in auto-tuners |
| **Pi-Network** | `π` | 1 L + 2 C (or 2 L + 1 C) (3 parts) | Strong (3-pole) | Classic transmitter output tank; adjustable $Q$ |
| **Pi-L Network** | `π` + `L` | 2 inductors + 2 capacitors (4 parts) | Greatest (4-pole) | Extra series $L_2$ strongly attenuates 2nd/3rd harmonics |

{{< diagram src="diagrams/e3-kt54/l-pi-pil-matching-networks.svg" caption="Comparison of L-network (2 parts), Pi-network (3 parts), and Pi-L network (4 parts — greatest harmonic suppression) (3-54G1–3-54G6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| L-network parts | 2 reactive parts: 1 inductor + 1 capacitor | {{< q "3-54G1" >}} |
| Pi-network parts | 3 reactive parts: 1 L + 2 C (or 2 L + 1 C) | {{< q "3-54G2" >}} |
| Resonance condition | Capacitive and inductive reactances cancel ($X_C = X_L$) | {{< q "3-54G3" >}} |
| Classic matching trio | L, pi, and pi-L reactive networks | {{< q "3-54G4" >}} |
| Pi-L network parts | 4 reactive parts: 2 inductors + 2 capacitors | {{< q "3-54G5" >}} |
| Best harmonic suppression | 4-pole pi-L network adds an extra series inductor | {{< q "3-54G6" >}} |

{{< pool-quiz >}}
