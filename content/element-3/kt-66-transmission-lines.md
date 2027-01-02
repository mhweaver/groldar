---
title: "Transmission Lines"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 66
weight: 66
status: "fact-checked"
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

A coaxial cable or rigid waveguide behaves as a distributed-element RF structure rather than a simple wire pair. Its insulating dielectric slows wave propagation, its internal pressurization keeps coastal moisture from degrading insulation and triggering high-voltage flashover, and its quarter-wavelength impedance inversion lets a shorted stub act as a narrowband harmonic filter. Together with impedance-matching networks (see [Resonance & Tuning Networks]({{< relref "/element-3/kt-54-resonance-tuning-networks.md" >}})) and fault-locating tools such as TDRs and directional wattmeters (see [Specialized Instruments]({{< relref "/element-3/kt-77-specialized-instruments.md" >}})), these transmission-line concepts carry directly into microwave radar installations in [Element 8 Transmission Lines]({{< relref "/element-8/kt-40-transmission-lines.md" >}}).

## Velocity Factor ($VF$) and Coaxial Dielectrics

In a vacuum, electromagnetic waves travel at the speed of light ($c \approx 3 \times 10^8\text{ m/s}$). Inside a coaxial line, the electric field passes through an insulating **dielectric** (such as solid polyethylene, foamed polyethylene, or PTFE) between the center conductor and outer shield. Because any dielectric with a relative permittivity $\varepsilon_r > 1$ reduces propagation speed by $1/\sqrt{\varepsilon_r}$, RF waves travel more slowly inside coax than in free space.

1. **Definition of Velocity Factor:** The **velocity factor** of a transmission line is the velocity of the wave on the line **divided by** the velocity of light in a vacuum {{< q "3-66J1" >}} ($VF = v_{\text{line}} / c$, always a decimal below $1.0$—for example, $VF = 0.66$ for solid polyethylene RG-213, or $VF \approx 0.80\text{–}0.85$ for foam-dielectric LMR-400).
2. **What Controls Velocity Factor:** Because $VF \approx 1/\sqrt{\varepsilon_r}$, the **dielectrics in the line**—not cable length, termination impedance, or center-conductor resistivity—determine the velocity factor {{< q "3-66J2" >}}.
3. **Practical Cutting Length:** When cutting a quarter-wave phasing harness or harmonic stub out of coax, multiply the free-space electrical length by $VF$ to obtain the physical length.

## Pressurizing Commercial Feedlines With Dry Nitrogen

High-power commercial VHF/UHF broadcast towers, airport radar feeds, and marine shore stations often use large-diameter air-dielectric copper hardline along exposed masts. Thermal cycling causes unsealed cables to draw in humid coastal air, where condensation coats the inner surfaces, increases dielectric loss, raises SWR, and promotes RF flashover.

To keep air-dielectric lines dry, technicians seal the feedline and maintain a slight positive pressure (typically 3–10 psi) with dry, inert **nitrogen gas** (or dehydrated air). If a small seal leak develops, dry nitrogen escapes outward instead of humid air entering inward—its purpose is strictly to **prevent moisture from entering the line** {{< q "3-66J3" >}}.

## Quarter-Wave Shorted Stubs for Even-Harmonic Absorption

The impedance-inversion property of transmission lines allows a T-connected stub of coax to act as a selective harmonic trap:
- A **quarter-wavelength ($\lambda/4$) shorted stub** transforms the $0\ \Omega$ short at its far end into an **open circuit ($\infty\ \Omega$)** at the junction with the main feedline. At the **fundamental frequency ($f_1$)**, the stub presents high impedance and passes the desired signal along the line with minimal shunting.
- At the **2nd harmonic ($2f_1$)** (and 4th, 6th, and all other **even harmonics**), the wavelength is halved, so the same physical stub measures **one-half wavelength ($\lambda/2$)** (or an integer multiple of $\lambda/2$). A half-wave stub repeats its far-end termination, placing a **short circuit ($0\ \Omega$)** across the feedline at every even harmonic ($2f, 4f, 6f, \dots$) and shunting them before they reach the antenna.

Referred to the fundamental frequency, therefore, a shorted stub attached to absorb even harmonics has a length of **1/4 wavelength** {{< q "3-66J5" >}}.

## Coaxial Power Loss and Decibel Calculations

Two calculations in this topic rely on rapid decibel-to-power-ratio conversion. Keep these benchmark values in mind:
- **$-3\text{ dB}$** $=$ half power ($\div 2$, or $\times 0.5$)
- **$-6\text{ dB}$** $=$ quarter power ($\div 4$, or $\times 0.25$)
- **$-7\text{ dB}$** $=$ one-fifth power ($\div 5$, or $\times 0.20$; exact $10^{-0.7} = 0.1995$)
- **$-10\text{ dB}$** $=$ one-tenth power ($\div 10$, or $\times 0.10$)
- **$-12\text{ dB}$** $=$ one-sixteenth power ($\div 16$, or $\times 0.0625$)

### 1. 200-Foot Transmission Line With 6 dB Loss per 100 Feet
Suppose a transmitter delivers **$100\text{ watts}$** into a **$200\text{-foot}$** transmission line rated at **$6\text{ dB}$ loss per $100\text{ feet}$**. To find the power reaching the antenna feedpoint:
1. Find total feedline loss over 200 feet:
   $$\text{Total Loss} = 6\text{ dB/100 ft} \times 2 = 12\text{ dB}$$
2. Apply $-12\text{ dB}$ (four successive $3\text{ dB}$ halvings, i.e., dividing by $2^4 = 16$, or using $10^{-1.2} = 0.0631$):
   - By halving steps: $100 \xrightarrow{-3\text{ dB}} 50 \xrightarrow{-6\text{ dB}} 25 \xrightarrow{-9\text{ dB}} 12.5 \xrightarrow{-12\text{ dB}} 6.25\text{ W}$
   - By exact formula: $100\text{ W} \times 10^{-12/10} = 6.31\text{ W}$
   - Nearest standard value: **6 watts** {{< q "3-66J6" >}}. Over a 200-foot run at that loss rate, roughly 94 W dissipates as heat in the cable, illustrating why long VHF/UHF runs require low-loss coax.

### 2. 7 dB Attenuation and Reflected-Power Benchmark
For the $5\text{ W}$ input / $7\text{ dB}$ problem in the pool, recall that **$7\text{ dB}$ corresponds to a $5:1$ power ratio** ($10^{7/10} = 5.012 \approx 5$). Dividing the $5\text{-watt}$ input by that factor gives:
$$P = 5\text{ W} \times 10^{-7/10} = 5\text{ W} \times 0.1995 = 0.998\text{ W} \approx \mathbf{1\text{ watt}}$$ {{< q "3-66J4" >}}
*Pool note:* Physically, in a lossless line where $1\text{ W}$ reflects out of a $5\text{ W}$ input ($7\text{ dB}$ below input), $4\text{ W}$ would remain as net forward power; however, the 2009 FCC Element 3 pool evaluates $7\text{ dB}$ directly as a $5:1$ attenuation ($5\text{ W} / 5$), keying **1 watt** as the output.

{{< diagram src="diagrams/e3-kt66/tx-lines-vf-stub-loss.svg" caption="Coaxial velocity factor and dry nitrogen pressurization, quarter-wave shorted harmonic stub, 200-ft coax loss, and 7 dB power ratio (3-66J1–3-66J6)." >}}

## Quick Exam Checkpoints

- **Velocity factor definition and cause:** Wave speed on the line **divided by** the speed of light in a vacuum (always $< 1.0$) {{< q "3-66J1" >}}, determined by the **dielectrics in the line** {{< q "3-66J2" >}}.
- **Nitrogen pressurization:** Used in transmission lines to **prevent moisture from entering the line** {{< q "3-66J3" >}}.
- **Shorted stub length:** Referred to the fundamental frequency, a shorted stub absorbing even harmonics is **1/4 wavelength** (a 1/2-wave shorted stub would short out the fundamental as well) {{< q "3-66J5" >}}.
- **Decibel attenuation math:** Multiply loss per 100 ft by line length ($6\text{ dB/100 ft} \times 2 = 12\text{ dB} \implies 100\text{ W} / 16 \approx 6\text{ W}$) {{< q "3-66J6" >}}, and keep the $7\text{ dB} \approx 5:1$ ratio in mind ($5\text{ W} / 5 = 1\text{ W}$) {{< q "3-66J4" >}}.

{{< pool-quiz >}}
