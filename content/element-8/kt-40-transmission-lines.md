---
title: "Transmission Lines"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 40
weight: 40
status: "draft"
summary: "Characteristic impedance formula and length independence, standing waves, microwave VSWR tools, shielding, and horizontal waveguide elbow drainage."
questions:
  - "8-40E1"
  - "8-40E2"
  - "8-40E3"
  - "8-40E4"
  - "8-40E5"
  - "8-40E6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

## Overview & Shipboard Context

Whether running low-loss hardline coax up to an S-band scanner or bolting brass waveguide flanges to an X-band pedestal, shipboard transmission lines obey universal RF impedance and standing-wave laws. Key Topic 40 covers calculating characteristic impedance ($Z_0 = \sqrt{L/C}$), why **cutting a cable in half never changes $Z_0$**, measuring microwave **VSWR**, preventing **receiver EMI** from unshielded/unterminated runs, and sloping horizontal waveguide runs with a tiny **elbow drain hole** to purge sea condensation!

---

## Characteristic Impedance ($Z_0$): Formula & Length Independence

Every uniform transmission line possesses distributed series inductance per unit length ($L$) and distributed shunt capacitance per unit length ($C$). Their ratio defines the cable's **characteristic impedance ($Z_0$)**:

$$Z_0 = \sqrt{\frac{L}{C}}$$

### 1. Worked $Z_0$ Calculation (`8-40E2`)
A section of transmission line contains **$L = 250\ \mu\text{H}$** ($250 \times 10^{-6}\text{ H}$) and **$C = 1{,}000\text{ pF}$** ($1{,}000 \times 10^{-12}\text{ F} = 1 \times 10^{-9}\text{ F}$). Find its characteristic impedance $Z_0$:

$$Z_0 = \sqrt{\frac{250 \times 10^{-6}}{1 \times 10^{-9}}} = \sqrt{250 \times 10^3} = \sqrt{250{,}000} = \mathbf{500\text{ ohms}}$$ {{< q "8-40E2" >}}

### 2. Why Cutting a Transmission Line Never Changes $Z_0$ (`8-40E4`)
Suppose you take a 100-foot roll of $72\text{-ohm}$ coaxial cable and chop it cleanly in half into two 50-foot pieces! Does $Z_0$ drop to $36\ \Omega$? **NO!** Cutting the length in half cuts total $L$ in half *AND* cuts total $C$ in half simultaneously—so the ratio $L/C$ (which depends purely on conductor diameter, spacing, and dielectric constant!) stays **100% identical**!

Therefore, **if a 72-ohm transmission line is cut at its center, each half of the transmission line will still have a $Z_0$ of 72 ohms** {{< q "8-40E4" >}}.

---

## Standing Waves, Microwave VSWR Measurement, EMI, and Waveguide Drainage

1. **What Standing Waves Indicate (`8-40E5`):** Whenever load impedance ($Z_L$) does not match line characteristic impedance ($Z_0$), part of the forward RF wave bounces back toward the transmitter and interferes with outgoing waves to create standing waves. Formally, **standing waves along a transmission line indicate that some of the energy is not absorbed by the load** {{< q "8-40E5" >}}.
2. **Measuring Microwave VSWR (`8-40E1`):** At 3–9.4 GHz microwave frequencies, ordinary CB/VHF SWR bridges fail. Bench and field radar technicians measure microwave VSWR accurately using either a **dual directional coupler paired with a power meter** (measuring forward vs. reflected microwave power) OR a swept **network analyzer** (VNA)! Combining both legitimate options in `8-40E1`, choose **D. A dual directional coupler, a power meter, and a network analyzer** {{< q "8-40E1" >}}.
3. **Shielding & Termination Against Shipboard Radio Interference (`8-40E3`):** Long radar trigger, video, and RF transmission cables running past the radio room act like radiating antennas if shields are broken or ends are improperly terminated—spraying steady PRF pulses straight into the ship's MF/HF/VHF receivers! Therefore, **when long transmission lines lack proper shielding and termination, communications receiver interference might result** {{< q "8-40E3" >}}.
4. **Preventing Water Pools in Horizontal Waveguides (`8-40E6`):** Warm moist bridge air meeting freezing masthead metal condenses water droplets inside hollow waveguides. Even a tablespoon of water pooling inside a flat waveguide causes massive microwave attenuation and high-voltage arcing! Therefore, **precautions for horizontal waveguide runs are that they should be sloped slightly downwards at the elbow and a small drain hole drilled in the elbow** {{< q "8-40E6" >}} (small enough—much smaller than $\lambda/2$—so zero microwave RF leaks out, while condensed water drips harmlessly away!).

{{< diagram src="diagrams/e8-kt40/tx-line-z0-vswr-and-drain.svg" caption="Transmission line engineering: Z₀ = √(L/C) and length independence (8-40E2, E4), standing waves and microwave VSWR tools (8-40E1, E5), shielding (8-40E3), and waveguide elbow drain hole (8-40E6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Cutting Coax Never Halves $Z_0$ (`8-40E4`):** A 72-ohm cable cut in half is still **72 ohms** (NOT 36 ohms and NOT 144 ohms!).
- **Power-of-Ten Watch on `8-40E2`:** $\frac{250 \times 10^{-6}}{1000 \times 10^{-12}} = \frac{250 \times 10^{-6}}{10^{-9}} = 250{,}000 \implies \sqrt{250{,}000} = \mathbf{500\text{ ohms}}$!
- **Horizontal Waveguides Must NOT Be Dead Level (`8-40E6`):** Dead-level waveguides trap puddles of condensation—always **slope slightly downwards at the elbow with a small drain hole drilled in the elbow**!

{{< pool-quiz >}}
