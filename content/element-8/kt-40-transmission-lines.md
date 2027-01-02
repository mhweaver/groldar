---
title: "Transmission Lines"
element: 8
subelement: "E"
subelement_title: "Antenna Systems"
key_topic: 40
weight: 40
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 10 — Introduction to Wave Propagation, Transmission Lines, and Antennas (NAVEDTRA 14182)"
  - "U.S. Navy NEETS Module 11 — Microwave Principles (NAVEDTRA 14183)"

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

## Standing Waves, Shielding, and Waveguide Drainage

Once a feedline's characteristic impedance is matched to its load, field integrity comes down to preventing reflections, radiation leakage, and trapped moisture. Whenever load impedance ($Z_L$) fails to match $Z_0$, part of the forward RF wave reflects back toward the transmitter and interferes with the outgoing wave—so **standing waves** indicate that some energy is not absorbed by the load {{< q "8-40E5" >}}. At 3–9.4 GHz microwave frequencies, ordinary VHF/UHF SWR bridges lose accuracy, so technicians measure VSWR with a **dual directional coupler**, a **power meter** (comparing forward and reflected power), or a **network analyzer** {{< q "8-40E1" >}}.

Preventing unwanted energy loss also extends outside the waveguide walls. Long radar trigger, video, and RF cables routed near the radio room radiate harmonic and pulse energy if shields degrade or ends are poorly terminated, causing **communications receiver interference** {{< q "8-40E3" >}}. Meanwhile, reflections inside hollow [waveguides]({{< relref "/element-8/kt-42-waveguides-1.md" >}}) often originate not from loose flanges but from water: warm, humid shipboard air contacting a cold masthead flange condenses inside the pipe, where even a small puddle triggers severe attenuation and arcing (producing the ring artifacts covered in [Maintenance]({{< relref "/element-8/kt-48-maintenance.md" >}})). Horizontal waveguide runs should therefore be sloped slightly downward toward an elbow fitted with a **small drain hole** {{< q "8-40E6" >}}—much smaller than $\lambda/2$ so condensation escapes without leaking microwave energy.

{{< diagram src="diagrams/e8-kt40/tx-line-z0-vswr-and-drain.svg" caption="Transmission line engineering: Z₀ = √(L/C) and length independence (8-40E2, E4), standing waves and microwave VSWR tools (8-40E1, E5), shielding (8-40E3), and waveguide elbow drain hole (8-40E6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Microwave VSWR tools | Dual directional coupler, power meter, or network analyzer | {{< q "8-40E1" >}} |
| $Z_0$ calculation | $\sqrt{250\ \mu\text{H} / 1{,}000\text{ pF}} = \sqrt{250{,}000} = 500\ \Omega$ | {{< q "8-40E2" >}} |
| Shielding & termination | Poorly shielded long lines cause communications receiver interference | {{< q "8-40E3" >}} |
| Length independence | Cutting a 72-ohm line in half leaves each half at 72 ohms | {{< q "8-40E4" >}} |
| Standing waves meaning | Indicate that some energy is not absorbed by the load | {{< q "8-40E5" >}} |
| Horizontal elbow drain | Slope slightly downward to an elbow with a small drain hole | {{< q "8-40E6" >}} |

{{< pool-quiz >}}
