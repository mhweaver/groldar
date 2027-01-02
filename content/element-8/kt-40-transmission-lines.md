---
title: "Transmission Lines"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 40
weight: 40
status: "fact-checked"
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

Whether running low-loss coaxial hardline to an S-band scanner or bolting rectangular flanges to an X-band pedestal, shipboard feedlines follow universal impedance and standing-wave principles (see [Element 3 Transmission Lines]({{< relref "/element-3/kt-66-transmission-lines.md" >}}) for velocity factor and decibel attenuation). Key Topic 40 covers calculating characteristic impedance ($Z_0 = \sqrt{L/C}$), why cutting a cable leaves $Z_0$ unchanged, measuring microwave **VSWR**, preventing **receiver interference** from unshielded runs, and draining moisture from horizontal [waveguide]({{< relref "/element-8/kt-42-waveguides-1.md" >}}) runs.

## Characteristic Impedance ($Z_0$): Formula and Length Independence

Every uniform transmission line possesses distributed series inductance per unit length ($L$) and distributed shunt capacitance per unit length ($C$). Their ratio defines the line's **characteristic impedance ($Z_0$)**:

$$Z_0 = \sqrt{\frac{L}{C}}$$

### Worked $Z_0$ Calculation
A section of transmission line contains **$L = 250\ \mu\text{H}$** ($250 \times 10^{-6}\text{ H}$) and **$C = 1{,}000\text{ pF}$** ($1{,}000 \times 10^{-12}\text{ F} = 1 \times 10^{-9}\text{ F}$). Substituting into the characteristic impedance equation gives:

$$Z_0 = \sqrt{\frac{250 \times 10^{-6}}{1 \times 10^{-9}}} = \sqrt{250 \times 10^3} = \sqrt{250{,}000} = \mathbf{500\text{ ohms}}$$ {{< q "8-40E2" >}}

### Why Cutting a Transmission Line Leaves $Z_0$ Unchanged
If a 100-foot length of $72\text{-ohm}$ coaxial cable is cut cleanly at its center into two 50-foot pieces, the characteristic impedance does *not* drop to $36\ \Omega$. Halving the physical length reduces total inductance $L$ by half *and* reduces total capacitance $C$ by half simultaneously, so the ratio $L/C$—which depends solely on conductor diameter, spacing, and dielectric permittivity—remains identical.

Therefore, if a $72\text{-ohm}$ transmission line is cut at its center, each half still has a $Z_0$ of **72 ohms** {{< q "8-40E4" >}}.

## Standing Waves, Microwave VSWR Measurement, Interference, and Drainage

1. **What standing waves indicate:** Whenever a load impedance ($Z_L$) fails to match the line's characteristic impedance ($Z_0$), part of the forward RF wave reflects back toward the transmitter and interferes with the outgoing wave. Standing waves on a transmission line therefore indicate that **some of the energy is not absorbed by the load** {{< q "8-40E5" >}}.
2. **Measuring microwave VSWR:** At 3–9.4 GHz microwave frequencies, ordinary VHF/UHF SWR bridges are inaccurate. Technicians measure microwave transmission-line VSWR using a **dual directional coupler**, a **power meter** (to compare forward and reflected microwave power), or a **network analyzer**—all three instruments are standard tools for microwave VSWR measurement {{< q "8-40E1" >}}.
3. **Shielding and termination against radio interference:** Long radar trigger, video, and RF cables routed near the radio room radiate harmonic and pulse energy if their shields are degraded or their ends are improperly terminated. When long transmission lines lack proper shielding and termination, **communications receiver interference** may result {{< q "8-40E3" >}}.
4. **Preventing water accumulation in horizontal waveguides:** Warm, humid shipboard air contacting a cold masthead flange condenses water inside hollow waveguides, where even a small puddle causes severe attenuation and arcing (later producing ring artifacts covered in [Maintenance]({{< relref "/element-8/kt-48-maintenance.md" >}})). Horizontal waveguide runs should therefore be **sloped slightly downward at the elbow with a small drain hole drilled in the elbow** {{< q "8-40E6" >}}; a hole much smaller than $\lambda/2$ allows condensation to escape without leaking microwave energy.

{{< diagram src="diagrams/e8-kt40/tx-line-z0-vswr-and-drain.svg" caption="Transmission line engineering: Z₀ = √(L/C) and length independence (8-40E2, E4), standing waves and microwave VSWR tools (8-40E1, E5), shielding (8-40E3), and waveguide elbow drain hole (8-40E6)." >}}

## Quick Exam Checkpoints

- **Characteristic impedance and length:** Cutting a 72-ohm transmission line at its center leaves each half with **$Z_0 = 72\text{ ohms}$** {{< q "8-40E4" >}}, because $L$ and $C$ scale proportionally with length.
- **Impedance calculation:** With $L = 250\ \mu\text{H}$ and $C = 1{,}000\text{ pF}$, watch the powers of ten: $\frac{250 \times 10^{-6}}{10^{-9}} = 250{,}000$, giving $Z_0 = \sqrt{250{,}000} = 500\text{ ohms}$ {{< q "8-40E2" >}}.
- **Standing waves and microwave VSWR:** Standing waves show that **some energy is not absorbed by the load** {{< q "8-40E5" >}}; microwave VSWR is measured with a **dual directional coupler, a power meter, and a network analyzer** {{< q "8-40E1" >}}.
- **Horizontal waveguide drainage and shielding:** Slope horizontal waveguide runs **slightly downward at the elbow and drill a small drain hole in the elbow** {{< q "8-40E6" >}}, and maintain proper shielding and termination on long lines to prevent **communications receiver interference** {{< q "8-40E3" >}}.

{{< pool-quiz >}}
