---
title: "Transformers"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 21
weight: 21
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 7 — Introduction to Solid-State Devices and Power Supplies (NAVEDTRA 14179)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"

---

Linear DC power supplies, audio impedance matchers, RF baluns, and shipboard isolation transformers all rely on mutual [magnetic induction]({{< relref "/element-3/kt-02-magnetism.md" >}}) between wire coils wound on a shared core. An alternating current in the **primary winding** generates an expanding and collapsing magnetic flux in the iron or ferrite core; that changing flux sweeps across the **secondary winding(s)** and induces an AC voltage proportional to the number of wire turns, with no direct electrical connection between primary and secondary.

## Turns Ratio and Voltage Transformation

In an ideal transformer (negligible core leakage and winding loss), every turn of wire wrapped around the shared core links the same magnetic flux, so **volts per turn** is identical on both the primary and secondary windings:

$$\frac{E_s}{E_p} = \frac{N_s}{N_p} \quad \Longleftrightarrow \quad E_s = E_p \times \frac{N_s}{N_p}$$

From this direct proportion:
- **Step-Up Transformer ($E_s > E_p$):** To boost an AC input voltage to a higher output level, the secondary winding must carry more turns of wire than the primary winding {{< q "3-21C2" >}} ($N_s > N_p$). Because ideal power is conserved ($E_p I_p = E_s I_s$), stepping voltage *up* steps current *down* by the same ratio.
- **Step-Down Transformer ($E_s < E_p$):** Has *fewer* turns on the secondary than on the primary ($N_s < N_p$), stepping voltage down and available current capacity up (such as a 120 VAC to 13.8 VDC transceiver supply).

*(The square of the turns ratio also governs impedance matching, $\frac{N_p}{N_s} = \sqrt{\frac{Z_p}{Z_s}}$, as worked in [Calculations]({{< relref "/element-3/kt-18-calculations.md" >}}).)*

### Worked Turns-Ratio Calculations

1. **Step-Down Calculation ($2{,}250$ primary turns, $500$ secondary turns, $120\text{ VAC}$ input):**
   $$E_s = 120\text{ V} \times \frac{500}{2{,}250} = 120\text{ V} \times 0.2222 = 26.67\text{ V} \approx \mathbf{26.7\text{ volts}}$$ {{< q "3-21C3" >}}
   *(Sanity check: $500$ is slightly less than $\frac{1}{4}$ of $2{,}250$, so $E_s$ must be slightly less than $\frac{1}{4}$ of $120\text{ V} = 30\text{ V}$, confirming $26.7\text{ V}$.)*

2. **Step-Up Calculation ($200$ primary turns, $500$ secondary turns, $20\text{ VAC}$ input):**
   $$E_s = 20\text{ V} \times \frac{500}{200} = 20\text{ V} \times 2.5 = \mathbf{50\text{ volts}}$$ {{< q "3-21C6" >}}
   *(Both windings use #24 wire; wire gauge affects DC resistance and current capacity rather than open-circuit turns-ratio voltage.)*

## Core Magnetizing, Winding Resistance & Primary Power-Factor Correction

### Primary Power-Factor Correction
Because a power transformer's primary winding is a large coil wrapped around an iron core, light or inductive loads present significant inductive reactance ($X_L$), lagging primary current behind line voltage and lowering the circuit's [power factor]({{< relref "/element-3/kt-13-power-relationships.md" >}}). Because capacitive reactance ($-jX_C$) opposes inductive reactance ($+jX_L$), the legacy FCC question frames placing a capacitor in **series with the primary winding** to offset that inductance and **improve the power factor** {{< q "3-21C1" >}}, bringing current closer into phase with line voltage and cutting wasted reactive VA draw from the ship's [AC generator]({{< relref "/element-3/kt-62-motors-generators.md" >}}) or mains. *(Engineering note: In actual AC power systems, power-factor correction capacitors are almost always wired in **parallel / shunt** across the line, because a series capacitor can produce dangerous resonant voltage rise under changing loads.)*

### Troubleshooting Multi-Secondary Transformers With an Ohmmeter
Suppose you remove an unmarked power transformer from a marine transceiver or test instrument and need to identify its three secondary windings—rated for $5.0\text{ V}$, $12.6\text{ V}$, and $150\text{ V}$—using only a DC ohmmeter while the unit is unplugged.

Because voltage is directly proportional to the number of turns ($N$), the **$150\text{ V}$ winding requires far more turns of wire** than either the $12.6\text{ V}$ or $5.0\text{ V}$ winding (30 times as many turns as the $5.0\text{ V}$ winding). Assuming similar wire gauge (equal cross-sectional area), more turns mean **greater total wire length** ($R = \rho L / A$). The $150\text{ V}$ winding therefore measures the **highest DC resistance** {{< q "3-21C5" >}}, while the $5.0\text{ V}$ filament or logic winding measures the lowest DC resistance. In practical power transformers, low-voltage high-current windings are also often wound with thicker wire, widening the DC resistance gap further.

## Full-Wave Rectification & Ripple Frequency

Once a power transformer has stepped AC mains down to the right secondary voltage, the next stage in a DC power supply is rectification—converting alternating sine waves into pulsating DC:
- A **half-wave rectifier** conducts on only one half-cycle and blocks the opposite half-cycle, creating one DC pulse per AC cycle—so its output ripple frequency equals the input frequency (**$1:1$**, e.g., $60\text{ Hz}$ in $\rightarrow 60\text{ Hz}$ ripple out).
- A **single-phase full-wave rectifier** (either a 2-diode center-tapped transformer circuit or a 4-diode full-wave bridge) inverts the negative AC half-cycle so *both* halves of every AC sine cycle become positive-going pulses. That produces **two pulses per input AC cycle** ($60\text{ Hz}$ mains in $\rightarrow 120\text{ Hz}$ ripple out; $400\text{ Hz}$ aircraft power in $\rightarrow 800\text{ Hz}$ ripple out).

The output-to-input frequency ratio of a single-phase full-wave rectifier is **2:1** {{< q "3-21C4" >}}. Doubling the ripple frequency makes pulsating DC far easier for smaller filter capacitors and chokes to smooth—yet even well-filtered DC still sags under transmit load peaks and drifts with shore-power swings, which is why the next stage in the power supply is electronic stabilization in [Voltage Regulators, Zener Diodes]({{< relref "/element-3/kt-22-voltage-regulators-zener-diodes.md" >}}).

{{< diagram src="diagrams/e3-kt21/transformer-turns-and-rectifier.svg" caption="Step-up turns ratio with primary power-factor capacitor (3-21C1, 3-21C2, 3-21C3, 3-21C6), multi-secondary DC resistance comparison (3-21C5), and full-wave rectifier 2:1 ripple frequency doubling (3-21C4)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Series capacitor on primary | Offsets $X_L$ to **improve power factor** | {{< q "3-21C1" >}} |
| Step-up transformer turns | Secondary has **more turns** than primary ($N_s > N_p$) | {{< q "3-21C2" >}} |
| Step-down (2,250 → 500, 120 V) | $120 \times (500 / 2{,}250) \approx \mathbf{26.7\text{ V}}$ | {{< q "3-21C3" >}} |
| Full-wave ripple ratio | Output-to-input frequency ratio is **2:1** | {{< q "3-21C4" >}} |
| Multi-secondary DC resistance | Highest voltage (**150 V**) = most turns = highest $R$ | {{< q "3-21C5" >}} |
| Step-up (200 → 500, 20 V) | $20 \times (500 / 200) = \mathbf{50\text{ V}}$ | {{< q "3-21C6" >}} |

{{< pool-quiz >}}
