---
title: "Transformers"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 21
weight: 21
status: "draft"
summary: "Transformer turns-ratio voltage calculations, multi-secondary DC winding resistance, primary power-factor correction, and full-wave rectifier 2:1 ripple frequency."
questions:
  - "3-21C1"
  - "3-21C2"
  - "3-21C3"
  - "3-21C4"
  - "3-21C5"
  - "3-21C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 21 — 3-21C1 through 3-21C6)"
  - "Original engineering synthesis (public-domain transformer & rectifier power-supply theory)"
---

## Overview & Commercial Radio Context

Linear DC power supplies, audio impedance matchers, RF baluns, and shipboard isolation transformers all rely on **mutual magnetic induction** between wire coils wound on a shared core. An alternating current in the **primary winding** generates an expanding and collapsing magnetic flux in the iron or ferrite core; that changing flux sweeps across the **secondary winding(s)** and induces an AC voltage proportional to the number of wire turns—all without any direct electrical wire connecting primary to secondary. This Key Topic masters turns-ratio voltage calculations, multi-secondary winding diagnostics with an ohmmeter, primary power-factor correction, and full-wave rectifier ripple frequency.

---

## Turns Ratio and Voltage Transformation

In an ideal transformer (negligible core leakage and winding loss), every single turn of wire wrapped around the shared core links the exact same magnetic flux, meaning **volts per turn** is identical on both the primary and secondary windings:

$$\frac{E_s}{E_p} = \frac{N_s}{N_p} \quad \Longleftrightarrow \quad E_s = E_p \times \frac{N_s}{N_p}$$

From this direct proportion:
- **Step-Up Transformer ($E_s > E_p$):** To boost an AC input voltage to a higher output level, **the secondary winding must carry more turns of wire than the primary winding** {{< q "3-21C2" >}} ($N_s > N_p$). *(Because ideal power is conserved, $E_p I_p = E_s I_s$, stepping voltage UP steps current DOWN by the same ratio.)*
- **Step-Down Transformer ($E_s < E_p$):** Has *fewer* turns on the secondary than on the primary ($N_s < N_p$), stepping voltage down and available current capacity up (such as a 120 VAC to 13.8 VDC transceiver supply).

### Worked Turns-Ratio Calculations

1. **Step-Down Calculation ($2{,}250$ primary turns, $500$ secondary turns, $120\text{ VAC}$ input):**
   $$E_s = 120\text{ V} \times \frac{500}{2{,}250} = 120\text{ V} \times 0.2222 = 26.67\text{ V} \approx \mathbf{26.7\text{ volts}}$$ {{< q "3-21C3" >}}
   *(Quick sanity check: $500$ is slightly less than $\frac{1}{4}$ of $2{,}250$, so $E_s$ must be slightly less than $\frac{1}{4}$ of $120\text{ V} = 30\text{ V}$—immediately confirming $26.7\text{ V}$!)*

2. **Step-Up Calculation ($200$ primary turns, $500$ secondary turns, $20\text{ VAC}$ input):**
   $$E_s = 20\text{ V} \times \frac{500}{200} = 20\text{ V} \times 2.5 = \mathbf{50\text{ volts}}$$ {{< q "3-21C6" >}}
   *(Notice that both windings use #24 wire—wire gauge affects DC resistance and current capacity, not the open-circuit turns ratio voltage!)*

---

## Troubleshooting Multi-Secondary Transformers With an Ohmmeter

Suppose you pull an unmarked power transformer out of a vintage marine transceiver or test instrument and need to identify its three secondary windings—rated for $5.0\text{ V}$, $12.6\text{ V}$, and $150\text{ V}$—using only a DC ohmmeter while the unit is unplugged.

Because voltage is directly proportional to the number of turns ($N$), the **$150\text{ V}$ winding requires far more turns of wire** than either the $12.6\text{ V}$ or $5.0\text{ V}$ winding (30 times as many turns as the $5.0\text{ V}$ winding!). Assuming similar wire sizes (equal gauge / cross-sectional area), more turns means dramatically **greater total wire length** ($R = \rho L / A$). Therefore, **the 150 volt winding will have the highest measured DC resistance** {{< q "3-21C5" >}}, while the $5.0\text{ V}$ filament/logic winding will have the lowest DC resistance. *(In real-world power transformers, low-voltage high-current windings are also typically wound with thicker wire, making the DC resistance gap even wider!)*

---

## Primary Power-Factor Correction and Full-Wave Rectifier Ripple Frequency

### Power-Factor Correction on a Transformer Primary
A power transformer's primary winding is a large coil wrapped around an iron core—so under light or inductive loads, it presents significant inductive reactance ($X_L$), causing primary current to lag behind line voltage and lowering the circuit's power factor. Because capacitive reactance ($-jX_C$) opposes inductive reactance ($+jX_L$), placing a capacitor in **series with the primary winding** helps offset that inductance and **improve the power factor** {{< q "3-21C1" >}} (bringing line current closer into phase with AC line voltage and reducing wasted reactive VA draw from the ship's generator or mains).

### Output-to-Input Frequency Ratio of a Single-Phase Full-Wave Rectifier
When a power transformer feeds a **single-phase rectifier** to produce DC power:
- A **half-wave rectifier** conducts on only the positive half-cycle and blocks the negative half-cycle, creating one DC pulse per AC cycle—so its output ripple frequency equals the input frequency (**$1:1$**, e.g., $60\text{ Hz}$ in $\rightarrow 60\text{ Hz}$ ripple out).
- A **single-phase full-wave rectifier** (either a 2-diode center-tapped transformer circuit or a 4-diode full-wave bridge) flips the negative AC half-cycle upside down so *both* halves of every AC sine cycle become positive-going pulses. That produces **two pulses per input AC cycle** ($60\text{ Hz}$ mains in $\rightarrow 120\text{ Hz}$ ripple out; $400\text{ Hz}$ aircraft power in $\rightarrow 800\text{ Hz}$ ripple out).

Therefore, **the ratio of the output frequency to the input frequency of a single-phase full-wave rectifier is 2:1** {{< q "3-21C4" >}}. That doubled ripple frequency is a huge design advantage: higher-frequency ripple is twice as easy for smaller, lighter filter capacitors and chokes to smooth into hum-free DC!

{{< diagram src="diagrams/e3-kt21/transformer-turns-and-rectifier.svg" caption="Step-up turns ratio with primary power-factor capacitor (3-21C1, 3-21C2, 3-21C3, 3-21C6), multi-secondary DC resistance comparison (3-21C5), and full-wave rectifier 2:1 ripple frequency doubling (3-21C4)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Ratio Order in `3-21C4`:** Read carefully: *"ratio of the **output** frequency to the **input** frequency"* of a full-wave rectifier. Output is $120\text{ Hz}$, input is $60\text{ Hz}$, so the ratio is **2:1** (NOT `1:2`!).
- **Highest Voltage = Most Turns = Highest Resistance (`3-21C5`):** Assuming equal wire gauge, the **150 V** secondary uses the longest wire and therefore measures the highest DC resistance.
- **Step-Up vs. Step-Down Math Direction (`3-21C3`, `3-21C6`):** Always sanity-check whether $N_s$ is bigger or smaller than $N_p$ before picking an answer ($500 < 2250 \implies$ step *down* from $120\text{ V}$ to **$26.7\text{ V}$**; $500 > 200 \implies$ step *up* from $20\text{ V}$ to **$50\text{ V}$**).

{{< pool-quiz >}}
