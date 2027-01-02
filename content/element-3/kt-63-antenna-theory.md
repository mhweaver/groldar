---
title: "Antenna Theory"
element: 3
subelement: "J"
subelement_title: "Antennas"
key_topic: 63
weight: 63
status: "fact-checked"
summary: "Radiation resistance matching, antenna bandwidth and SWR curves, multiband trap operation, and one-way RF isolators."
questions:
  - "3-63J1"
  - "3-63J2"
  - "3-63J3"
  - "3-63J4"
  - "3-63J5"
  - "3-63J6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain antenna, transmission-line & avionics theory)"
---

An antenna acts as a transducer, converting guided RF currents along a coaxial feedline into free-space electromagnetic waves on transmit and reversing the process on receive (see [Antennas]({{< relref "/element-1/kt-19-antennas.md" >}}) for shipboard whip and dipole installations). Even a properly aligned 150 W marine HF transceiver or 50 W commercial repeater performs poorly if its antenna is mismatched, too narrow in bandwidth for its assigned channels, or feeding reflected energy back down the line. The core parameters governing that feedpoint behavior—**radiation resistance**, **standing wave ratio (SWR)**, **antenna bandwidth**, **multiband traps**, and **one-way RF isolators**—underlie both [standing-wave power relationships]({{< relref "/element-3/kt-64-voltage-current-and-power-relationships.md" >}}) and station [Effective Radiated Power]({{< relref "/element-3/kt-67-effective-radiated-power.md" >}}) calculations.

## Radiation Resistance: Turning RF Current Into Radiated Waves

When a transmitter drives 2 A of RF current into a resonant half-wave dipole, electrical energy leaves the feedpoint as propagating radio waves rather than returning to the amplifier. From the feedline's perspective, that steady departure of energy behaves mathematically like a physical resistor dissipating power.

Engineers quantify this effect with a virtual parameter called **radiation resistance ($R_r$)**. A center-fed half-wave dipole in free space, for instance, has a radiation resistance of roughly $73\ \Omega$, whereas a quarter-wave vertical over an ideal ground plane has $R_r \approx 36\ \Omega$.

1. **Definition:** **Radiation resistance** is an equivalent resistance that would dissipate the same amount of power as that radiated from the antenna {{< q "3-63J5" >}} ($P_{\text{rad}} = I_{\text{feed}}^2 \times R_r$). Unlike *ohmic loss resistance* in corroded conductors or lossy ground radials—which wastes power as heat—radiation resistance represents the *useful* energy launched into space.
2. **Impedance matching:** By the Maximum Power Transfer Theorem (introduced in [Conduction]({{< relref "/element-3/kt-08-conduction.md" >}})), a source transfers maximum power when the load impedance matches the source impedance. Knowing an antenna's radiation resistance makes it possible to match impedances—by selecting the appropriate feedline or designing a balun, gamma match, or L-network coupler—for **maximum power transfer** {{< q "3-63J2" >}}.

## High SWR, Antenna Bandwidth, Trap Antennas, and RF Isolators

### 1. What Causes a High Standing Wave Ratio (SWR)
Whenever an antenna's feedpoint impedance differs from the characteristic impedance ($Z_0$, typically $50\ \Omega$) of the coaxial cable, a fraction of the forward RF wave reflects back toward the transmitter. Forward and reflected waves interfere along the line to form stationary peaks and valleys of voltage and current, quantified by the **Standing Wave Ratio (SWR)**.

Changing transmitter output power (5 W versus 100 W) or increasing audio modulation does not change the feedpoint impedance ratio. High SWR arises strictly from a load or matching mismatch—such as a damaged connector, moisture ingress, an off-length radiator, or a **detuned antenna coupler** {{< q "3-63J1" >}}.

### 2. Antenna Bandwidth
A resonant antenna operates most efficiently near its resonant frequency ($f_r$), where inductive and capacitive reactances cancel ($X_L = X_C$) and SWR reaches its minimum. Tuning farther above or below $f_r$ introduces net reactance, causing SWR to climb until the antenna no longer transfers power efficiently or holds its intended pattern. **Antenna bandwidth** is the frequency range over which an antenna can be expected to perform well {{< q "3-63J6" >}} (commonly specified as the span where SWR remains below $2:1$ or $1.5:1$). Larger-diameter elements such as aluminum tubing or cage dipoles widen bandwidth, whereas thin wires and heavy inductive loading coils narrow it.

### 3. Trap Antennas for Multiband Operation
Commercial shore stations and cruising vessels often operate across multiple separated HF bands (such as 4 MHz, 8 MHz, and 12 MHz) without installing separate dipoles for each channel family. A common solution inserts compact parallel-resonant LC circuits called **wave traps** at calculated points along the radiator:

- At the higher frequency, the parallel LC trap resonates and presents a **high impedance**, electrically isolating the outer wire sections so only the shorter inner portion radiates.
- At the lower frequency, the trap operates below resonance as a small inductive loading coil, passing RF current along the full length of the antenna.

As a result, the key advantage of a **trap antenna** is that it supports **multiband operation** {{< q "3-63J4" >}} from a single feedline and radiator.

### 4. RF Isolators (One-Way RF Traffic Control)
Commercial repeater and marine tower sites place multiple transmitters in close proximity, where signals from adjacent antennas can couple backward into a transmitter's final amplifier and generate intermodulation products (as noted in [Technology]({{< relref "/element-3/kt-56-technology.md" >}})). To prevent reverse energy from reaching the power amplifier, technicians insert a non-reciprocal ferrite **isolator** {{< q "3-63J3" >}}—a three-port circulator with its reverse port terminated into an absorbing dummy load so forward RF passes with very little loss while reverse RF power is absorbed.

{{< diagram src="diagrams/e3-kt63/antenna-theory-fundamentals.svg" caption="Radiation resistance matching, SWR bandwidth curve, multiband trap dipole, and one-way RF isolator (3-63J1–3-63J6)." >}}

## Quick Exam Checkpoints

- **Isolator vs. circulator:** A bare circulator routes RF around three ports without absorbing it; an **isolator** (a circulator with a resistive load on its third port) passes forward energy with low loss and absorbs RF power in the opposite direction {{< q "3-63J3" >}}.
- **Radiation resistance vs. ohmic loss:** Radiation resistance is an equivalent resistance representing the power actually radiated into space, not conductor or feedline losses {{< q "3-63J5" >}}; knowing its value enables impedance matching for maximum power transfer {{< q "3-63J2" >}}.
- **Causes of high SWR:** Neither transmitter power level nor modulation alters SWR; an impedance mismatch such as a **detuned antenna coupler** raises SWR on the transmission line {{< q "3-63J1" >}}.
- **Bandwidth and multiband traps:** Antenna bandwidth is the frequency range over which an antenna can be expected to perform well {{< q "3-63J6" >}}, and parallel-LC traps allow a single antenna to be used for multiband operation {{< q "3-63J4" >}}.

{{< pool-quiz >}}
