---
title: "Transmission Lines"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 66
weight: 66
status: "draft"
summary: "Coaxial velocity factor, dry nitrogen pressurization to block moisture, quarter-wave shorted harmonic stubs, and feedline attenuation math."
questions:
  - "3-66J1"
  - "3-66J2"
  - "3-66J3"
  - "3-66J4"
  - "3-66J5"
  - "3-66J6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

## Overview & Commercial Radio Context

A coaxial cable or rigid waveguide is far more than a simple extension cord—it is a precision distributed-element RF waveguide whose insulating dielectric slows down radio waves, whose internal moisture protection determines whether a multi-kilowatt broadcast or marine feedline survives salty coastal weather, and whose exact quarter-wavelength electrical properties let technicians turn a scrap of shorted coax into a surgical harmonic filter! This Key Topic covers **velocity factor**, **dry nitrogen pressurization**, **quarter-wave shorted harmonic stubs**, and **coaxial decibel attenuation calculations**.

---

## Velocity Factor ($VF$) and Coaxial Dielectrics

In a vacuum (free space), electromagnetic waves sprint at the speed of light ($c \approx 3 \times 10^8\text{ m/s}$). Inside a coaxial transmission line, however, the electric field travels through a solid or foamed insulating material (**dielectric**, such as solid polyethylene, foamed polyethylene, or PTFE/Teflon) separating the center conductor from the outer shield. Because any dielectric with a relative dielectric constant $\varepsilon_r > 1$ slows electromagnetic waves down by a factor of $1 / \sqrt{\varepsilon_r}$, RF signals travel *slower* inside coax than in free space!

1. **Definition of Velocity Factor:** **The velocity factor of a transmission line is the velocity of the wave on the transmission line divided by the velocity of light in a vacuum** {{< q "3-66J1" >}} ($VF = v_{\text{line}} / c$, always a decimal less than $1.0$—for example, $VF = 0.66$ for solid polyethylene RG-213, or $VF \approx 0.80\text{–}0.85$ for foam-dielectric LMR-400!).
2. **What Controls Velocity Factor:** Because $VF \approx \frac{1}{\sqrt{\varepsilon_r}}$, **the dielectrics in the line determine the velocity factor in a transmission line** {{< q "3-66J2" >}} (NOT the line length, termination impedance, or center conductor resistivity!).
3. **Why Field Techs Care:** When cutting a quarter-wave phasing harness or harmonic filter stub out of coax, you must multiply the free-space electrical length by $VF$ to get the true physical cut length!

---

## Pressurizing Commercial Feedlines With Dry Nitrogen

High-power commercial VHF/UHF broadcast towers, airport radar waveguides, and marine shore stations often run large-diameter hollow air-dielectric copper hardline (Heliax) hundreds of feet up an exposed mast. Daily heating and cooling makes unsealed cables "breathe"—sucking humid salt air inside, where condensation coats the interior walls, spikes dielectric loss, raises SWR, and triggers high-voltage RF flashover!

To keep air-dielectric coax and waveguides bone-dry year-round, technicians seal the line and keep it under gentle positive pressure (typically 3–10 psi) with dry, inert **nitrogen gas** (or dehydrated air). If a tiny pinhole ever develops in a gasket, dry nitrogen leaks *out* rather than moist outside air leaking *in*—its sole job is **keeping moisture out of the line** {{< q "3-66J3" >}}.

---

## Quarter-Wave Shorted Stubs for Even-Harmonic Absorption

A remarkable impedance-inversion property of transmission lines turns a simple T-connected piece of coax into a narrowband filter:
- A **quarter-wavelength ($\lambda/4$) shorted stub** transforms the dead short ($0\ \Omega$) at its far tip into an **open circuit ($\infty\ \Omega$)** at its connection point to the main feedline! So at the **fundamental frequency ($f_1$)**, a $\lambda/4$ shorted stub is completely invisible and lets 100% of your desired signal sail straight to the antenna!
- Now look at what happens to the **2nd harmonic ($2f_1$)** (and 4th, 6th, all **even harmonics**): because the wavelength at $2f_1$ is *half* as long, that exact same physical piece of coax is now a **half-wavelength ($\lambda/2$) shorted stub**! A half-wave stub repeats its far-end termination verbatim—presenting a **dead short ($0\ \Omega$)** straight across the transmission line at every even harmonic ($2f, 4f, 6f, \dots$), shunting and absorbing them harmlessly before they ever reach the antenna!

Therefore, **referred to the fundamental frequency, a shorted stub line attached to the transmission line to absorb even harmonics should have a length of 1/4 wavelength** {{< q "3-66J5" >}}.

---

## Coaxial Power Loss and Decibel Calculations

Two numerical questions in Key Topic 66 drill fast decibel-to-power-ratio conversion—remember these four universal dB landmarks:
- **$-3\text{ dB}$** $=$ half power ($\div 2$, or $\times 0.5$)
- **$-6\text{ dB}$** $=$ quarter power ($\div 4$, or $\times 0.25$)
- **$-7\text{ dB}$** $=$ one-fifth power ($\div 5$, or $\times 0.20$; exact $10^{-0.7} = 0.1995$)
- **$-10\text{ dB}$** $=$ one-tenth power ($\div 10$, or $\times 0.10$)
- **$-12\text{ dB}$** $=$ one-sixteenth power ($\div 16$, or $\times 0.0625$)

### 1. 200-Foot Transmission Line With 6 dB Loss per 100 Feet (`3-66J6`)
A transmitter puts **$100\text{ watts}$** into a **$200\text{-foot}$** transmission line rated at **$6\text{ dB}$ loss per $100\text{ feet}$**. How much RF power actually reaches the antenna feedpoint?
1. Total feedline loss over 200 feet:
   $$\text{Total Loss} = 6\text{ dB/100 ft} \times 2 = 12\text{ dB}$$
2. Apply $-12\text{ dB}$ (four halvings of $-3\text{ dB}$, i.e., divide by $2^4 = 16$, or exact $10^{-1.2} = 0.0631$):
   - By halving steps: $100 \xrightarrow{-3\text{ dB}} 50 \xrightarrow{-6\text{ dB}} 25 \xrightarrow{-9\text{ dB}} 12.5 \xrightarrow{-12\text{ dB}} 6.25\text{ W}$
   - Exact formula: $100\text{ W} \times 10^{-12/10} = 6.31\text{ W}$
   - Closest exam choice: **6 watts** {{< q "3-66J6" >}}! *(Dramatic real-world lesson: 94 watts out of 100 turned straight into cable warmth—always use low-loss coax on long VHF/UHF runs!)*

### 2. 7 dB Attenuation / Reflected-Power Benchmark (`3-66J4`)
For the classic $5\text{ W}$ input / $7\text{ dB}$ reflected-power problem in the pool, remember that **$7\text{ dB}$ is a $5:1$ power ratio** ($10^{7/10} = 5.012 \approx 5$). Dividing the $5\text{-watt}$ input by that $5:1$ ($7\text{ dB}$) factor gives:
  $$P = 5\text{ W} \times 10^{-7/10} = 5\text{ W} \times 0.1995 = 0.998\text{ W} \approx \mathbf{1\text{ watt}}$$ {{< q "3-66J4" >}}
- *(Note for keen RF engineers: Physically, in a lossless cable with a $7\text{ dB}$ return loss, $1\text{ W}$ would be the reflected power leaving $4\text{ W}$ forward—yet the official 2009 FCC Element 3 exam pool directly evaluates $5\text{ W} - 7\text{ dB} = \mathbf{1\text{ watt}}$ as its answer key! Keep that exact $7\text{ dB} = 5:1$ ratio in mind on exam day!)*

{{< diagram src="diagrams/e3-kt66/tx-lines-vf-stub-loss.svg" caption="Coaxial velocity factor and dry nitrogen pressurization, quarter-wave shorted harmonic stub, 200-ft coax loss, and 7 dB power ratio (3-66J1–3-66J6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Velocity Factor Formula Direction (`3-66J1`):** Wave speed on the line **divided by** speed of light in a vacuum (always $< 1.0$, never multiplied!). Determined by **dielectrics in the line** (`3-66J2`).
- **Nitrogen Purpose (`3-66J3`):** Strictly to **prevent moisture from entering the line** (moisture causes loss and arcing, so keeping moisture out is the root goal!).
- **Stub Length (`3-66J5`):** Referred to the *fundamental* frequency, a shorted stub absorbing even harmonics is **1/4 wavelength** (NOT 1/2 wavelength—a 1/2-wave shorted stub would short out your fundamental signal too!).
- **200 Feet = TWICE the 100-Foot Loss (`3-66J6`):** $6\text{ dB/100 ft} \times 2 = 12\text{ dB}$ loss $\implies 100\text{ W} / 16 \approx \mathbf{6\text{ watts}}$ (don't stop at 6 dB = 25 W!).

{{< pool-quiz >}}
