---
title: "Transmission Lines"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 66
weight: 66
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 10 — Introduction to Wave Propagation, Transmission Lines, and Antennas (NAVEDTRA 14182)"

---

A coaxial cable or rigid waveguide behaves as a distributed-element RF structure rather than a simple wire pair. Its insulating dielectric slows wave propagation, its internal pressurization keeps coastal moisture from degrading insulation and triggering high-voltage flashover, and its quarter-wavelength impedance inversion lets a shorted stub act as a narrowband harmonic filter. Together with impedance-matching networks (see [Resonance & Tuning Networks]({{< relref "/element-3/kt-54-resonance-tuning-networks.md" >}})) and fault-locating tools such as TDRs and directional wattmeters (see [Specialized Instruments]({{< relref "/element-3/kt-77-specialized-instruments.md" >}})), these transmission-line concepts carry directly into microwave radar installations in [Element 8 Transmission Lines]({{< relref "/element-8/kt-40-transmission-lines.md" >}}).

## Velocity Factor ($VF$) and Coaxial Dielectrics

In a vacuum, electromagnetic waves travel at the speed of light ($c \approx 3 \times 10^8\text{ m/s}$). Inside a coaxial line, the electric field passes through an insulating **dielectric** (such as solid polyethylene, foamed polyethylene, or PTFE) between the center conductor and outer shield. Because any dielectric with a relative permittivity $\varepsilon_r > 1$ reduces propagation speed by $1/\sqrt{\varepsilon_r}$, RF waves travel more slowly inside coax than in free space.

1. **Definition of Velocity Factor:** The **velocity factor** of a transmission line is the velocity of the wave on the line **divided by** the velocity of light in a vacuum {{< q "3-66J1" >}} ($VF = v_{\text{line}} / c$, always a decimal below $1.0$—for example, $VF = 0.66$ for solid polyethylene RG-213, or $VF \approx 0.80\text{–}0.85$ for foam-dielectric LMR-400).
2. **What Controls Velocity Factor:** Because $VF \approx 1/\sqrt{\varepsilon_r}$, the **dielectrics in the line**—not cable length, termination impedance, or center-conductor resistivity—determine the velocity factor {{< q "3-66J2" >}}.
3. **Practical Cutting Length:** When cutting a quarter-wave phasing harness or harmonic stub out of coax, multiply the free-space electrical length by $VF$ to obtain the physical length.

## Practical Line Hardware: Dry Nitrogen Pressurization & Shorted Stubs

### Pressurizing Commercial Feedlines With Dry Nitrogen
High-power commercial VHF/UHF broadcast towers, airport radar feeds, and marine shore stations often use large-diameter air-dielectric copper hardline along exposed masts. Thermal cycling causes unsealed cables to draw in humid coastal air, where condensation coats the inner surfaces, increases dielectric loss, raises SWR, and promotes RF flashover. To keep air-dielectric lines dry, technicians seal the feedline and maintain a slight positive pressure (typically 3–10 psi) with dry, inert **nitrogen gas** (or dehydrated air). If a small leak develops, dry nitrogen escapes outward instead of humid air entering inward—preventing moisture from entering the line {{< q "3-66J3" >}}.

### Quarter-Wave Shorted Stubs for Even-Harmonic Absorption
Transmission-line impedance inversion also lets a T-connected coax stub act as a selective harmonic trap. A **quarter-wavelength ($\lambda/4$) shorted stub** transforms the $0\ \Omega$ short at its far end into an open circuit ($\infty\ \Omega$) at the junction with the main feedline, so at the fundamental frequency ($f_1$) the stub presents high impedance and passes the signal with minimal shunting. At the 2nd harmonic ($2f_1$)—and the 4th, 6th, and all other even harmonics—the wavelength is halved, so the same physical stub measures one-half wavelength ($\lambda/2$, or an integer multiple of $\lambda/2$). A half-wave stub repeats its far-end short circuit directly across the feedline, shunting even harmonics before they reach the antenna. Referred to the fundamental frequency, a shorted stub attached to absorb even harmonics therefore has a length of **1/4 wavelength** {{< q "3-66J5" >}}.

## Coaxial Power Loss and Decibel Calculations

Two calculations in this topic rely on rapid decibel-to-power-ratio conversion. Keep these benchmark values in mind:
- **$-3\text{ dB}$** $=$ half power ($\div 2$, or $\times 0.5$)
- **$-6\text{ dB}$** $=$ quarter power ($\div 4$, or $\times 0.25$)
- **$-7\text{ dB}$** $=$ one-fifth power ($\div 5$, or $\times 0.20$; exact $10^{-0.7} = 0.1995$)
- **$-10\text{ dB}$** $=$ one-tenth power ($\div 10$, or $\times 0.10$)
- **$-12\text{ dB}$** $=$ one-sixteenth power ($\div 16$, or $\times 0.0625$)

### 1. 200-Foot Transmission Line With 6 dB Loss per 100 Feet
Suppose a transmitter delivers $100\text{ watts}$ into a $200\text{-foot}$ transmission line rated at $6\text{ dB}$ loss per $100\text{ feet}$. Total feedline loss is $6\text{ dB/100 ft} \times 2 = 12\text{ dB}$. Applying $-12\text{ dB}$ (four successive $3\text{ dB}$ halvings: $100 \rightarrow 50 \rightarrow 25 \rightarrow 12.5 \rightarrow 6.25\text{ W}$, or $100 \times 10^{-1.2} = 6.31\text{ W}$) leaves approximately **6 watts** reaching the antenna feedpoint {{< q "3-66J6" >}}. Roughly 94 W dissipates as heat in the cable, illustrating why long VHF/UHF runs require low-loss coax.

### 2. 7 dB Attenuation and Power-Ratio Benchmark
Recall that $7\text{ dB}$ corresponds to a $5:1$ power ratio ($10^{7/10} = 5.012 \approx 5$). Applying a $7\text{ dB}$ reduction to a $5\text{-watt}$ input gives:

$$P = 5\text{ W} \times 10^{-7/10} = 5\text{ W} \times 0.1995 = 0.998\text{ W} \approx \mathbf{1\text{ watt}}$$ {{< q "3-66J4" >}}

> **Note:** Physically, if $1\text{ W}$ ($7\text{ dB}$ below $5\text{ W}$) reflects on a lossless line, $4\text{ W}$ remains as net forward power. The official reference key treats the $7\text{ dB}$ figure directly as a $5:1$ attenuation ratio ($5\text{ W} / 5$), yielding **1 watt**.

{{< diagram src="diagrams/e3-kt66/tx-lines-vf-stub-loss.svg" caption="Coaxial velocity factor and dry nitrogen pressurization, quarter-wave shorted harmonic stub, 200-ft coax loss, and 7 dB power ratio (3-66J1–3-66J6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Velocity factor definition | Wave velocity on the line ÷ speed of light in vacuum | {{< q "3-66J1" >}} |
| What sets velocity factor | Insulating dielectrics inside the transmission line | {{< q "3-66J2" >}} |
| Dry nitrogen pressurization | Positive pressure keeps moisture out of air-dielectric line | {{< q "3-66J3" >}} |
| 5 W with 7 dB ratio | $7\text{ dB} \approx 5:1$ attenuation → $5\text{ W} / 5 = 1\text{ W}$ | {{< q "3-66J4" >}} |
| Even-harmonic shorted stub | 1/4 wavelength at fundamental (1/2 wavelength at $2f$) | {{< q "3-66J5" >}} |
| 200 ft coax at 6 dB/100 ft | $12\text{ dB}$ total loss → $100\text{ W} / 16 \approx 6\text{ W}$ | {{< q "3-66J6" >}} |

{{< pool-quiz >}}
