---
title: "Voltage, Current and Power Relationships"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 64
weight: 64
status: "draft"
summary: "Half-wave dipole voltage and current standing waves, SWR and net radiated power, line current math, and harmonic attenuation in dB."
questions:
  - "3-64J1"
  - "3-64J2"
  - "3-64J3"
  - "3-64J4"
  - "3-64J5"
  - "3-64J6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

## Overview & Commercial Radio Context

When an RF transmitter excites a resonant half-wave wire antenna, voltage and current are *not* uniform from end to end—they form dramatic spatial standing waves along the conductor that dictate where high-voltage porcelain end insulators must be placed so RF arcs don't burn through fiberglass masts or shock crew members! Meanwhile, field technicians use directional wattmeters (like a Bird Model 43) to verify SWR, subtract reflected power from forward power to find true radiated power, calculate transmission-line RF currents, and verify harmonic suppression in decibels (dB).

---

## Voltage and Current Distribution Along a Half-Wave Antenna

Picture a center-fed **half-wave ($\lambda/2$) dipole antenna** suspended in air. Because the two outer tips of the wire end abruptly in insulating open air, RF current physically has nowhere left to go at the tips—so **current MUST drop to zero (minimum) at the ends** and peak right in the center!

Because electric charge piles up tightly at those open dead-ends every half-cycle, **voltage reaches its maximum at the ends** (hundreds or thousands of volts on a high-power HF dipole—never touch the tips of a transmitting antenna!) and drops to a minimum right at the center feedpoint!

| Location on Half-Wave Dipole | RF Current ($I$) | RF Voltage ($E$) | Impedance ($Z = E / I$) |
| :--- | :---: | :---: | :--- |
| **Center Feedpoint** | **Maximum** | **Minimum** | Low (~73 $\Omega$ in free space) |
| **Outer Wire Ends (Tips)** | **Minimum** (near zero) | **Maximum** (RF burn hazard!) | Very High (~2,000–4,000 $\Omega$) |

Therefore, **at the ends of a half-wave antenna, maximum voltage and minimum current exist compared to the remainder of the antenna** {{< q "3-64J4" >}}.

### Receiving Antenna Induced Voltage
On receive, a passing electromagnetic wave's electric field ($E$, measured in microvolts per meter, $\mu\text{V/m}$) pushes free electrons back and forth along the metal antenna element. Double the field strength of the passing radio wave, and the induced voltage across the antenna terminals doubles right alongside it—terminal voltage tracks **received field strength** directly in proportion {{< q "3-64J2" >}}.

---

## Standing Wave Ratio (SWR), Forward/Reflected Power, and Bench Calculations

### 1. Best Possible Standing Wave Ratio (SWR)
When a load impedance matches the transmission line's characteristic impedance perfectly ($Z_L = Z_0$, e.g., a $50\ \Omega$ antenna on $50\ \Omega$ coax), zero power reflects back toward the transmitter and voltage/current amplitude stay completely flat along the cable. That ideal match corresponds to an SWR of **$1:1$**—therefore, **1:1 represents the best standing wave ratio (SWR)** {{< q "3-64J3" >}} (higher ratios like `1.5:1`, `3:1`, or `4:1` indicate progressively worse mismatches!).

### 2. Net Radiated Power With Reflected Power (`3-64J6`)
When an impedance mismatch exists between a transmitter and an antenna, a directional RF wattmeter measures both **forward power ($P_{\text{fwd}}$)** heading toward the antenna and **reflected power ($P_{\text{ref}}$)** bouncing back toward the transmitter. Neglecting feedline losses, the net RF power actually accepted and radiated by the antenna is simply the difference between the two:

$$P_{\text{radiated}} = P_{\text{forward}} - P_{\text{reflected}}$$

**Worked Exam Problem (`3-64J6`):** With a $30\text{-watt}$ transmitter and $5\text{ watts}$ reflected due to an improper impedance match, how much power is actually radiated?
$$P_{\text{radiated}} = 30\text{ W} - 5\text{ W} = \mathbf{25\text{ watts}}$$ {{< q "3-64J6" >}}

### 3. RF Current on a Transmission Line (`3-64J1`)
Just like DC Ohm's Law ($P = I^2 R$), the RMS RF current flowing on a matched transmission line of characteristic impedance $Z_0$ carrying RF power $P$ is:

$$I = \sqrt{\frac{P}{Z_0}}$$

**Worked Exam Problem (`3-64J1`):** What is the current flowing through a **$52\text{-ohm}$** coaxial line with an input of **$1{,}872\text{ watts}$**?
$$I = \sqrt{\frac{1{,}872\text{ W}}{52\ \Omega}} = \sqrt{36} = \mathbf{6\text{ amps}}$$ {{< q "3-64J1" >}}

### 4. Harmonic Attenuation in Decibels (`3-64J5`)
Decibels express power ratios logarithmically via $\text{dB} = 10 \log_{10}(P_1 / P_2)$. Memorize the power-of-10 landmarks—they require zero calculator:
- Ratio of $10:1$ ($10^1$) $= \mathbf{10\text{ dB}}$
- Ratio of $100:1$ ($10^2$) $= \mathbf{20\text{ dB}}$
- Ratio of $1{,}000:1$ ($10^3$) $= \mathbf{30\text{ dB}}$
- Ratio of $10{,}000:1$ ($10^4$) $= \mathbf{40\text{ dB}}$

**Worked Exam Problem (`3-64J5`):** An antenna radiates a primary signal of **$500\text{ watts}$** and a 2nd harmonic output of **$0.5\text{ watt}$**. What attenuation of the 2nd harmonic has occurred?
1. Compute the power ratio:
   $$\frac{P_{\text{primary}}}{P_{\text{2nd}}} = \frac{500\text{ W}}{0.5\text{ W}} = 1{,}000 = 10^3$$
2. Convert to decibels:
   $$\text{Attenuation} = 10 \log_{10}(1{,}000) = 10 \times 3 = \mathbf{30\text{ dB}}$$ {{< q "3-64J5" >}}

{{< diagram src="diagrams/e3-kt64/halfwave-vi-and-swr-power.svg" caption="Half-wave dipole voltage and current standing-wave curves alongside worked line current, SWR/net power, and harmonic attenuation examples (3-64J1–3-64J6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Ends vs. Center of a Half-Wave Dipole (`3-64J4`):** Never mix up the center with the ends! At the **ends** (dead-end open wire), current has nowhere to flow $\implies$ **minimum current** and **maximum voltage**.
- **Subtracting Reflected Power (`3-64J6`):** $30\text{ W} - 5\text{ W} = \mathbf{25\text{ W}}$ (don't add them to get 35 W!).
- **Power Ratio of 1,000 (`3-64J5`):** Count the zeros in `1,000` (three zeros $\implies 3 \times 10 = \mathbf{30\text{ dB}}$).

{{< pool-quiz >}}
