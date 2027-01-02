---
title: "SCRs, Triacs"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 23
weight: 23
status: "fact-checked"
summary: "Thyristor fundamentals: SCR terminals and applications, inverse-parallel SCR AC load sharing, and TRIAC bidirectional AC control."
questions:
  - "3-23C1"
  - "3-23C2"
  - "3-23C3"
  - "3-23C4"
  - "3-23C5"
  - "3-23C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 23 — 3-23C1 through 3-23C6)"
  - "Original engineering synthesis (public-domain thyristor power-control theory)"
---

When a shipboard battery charger, bridge instrument-panel dimmer, AC motor controller, or DC power-supply overvoltage "crowbar" circuit must switch tens or hundreds of amperes without mechanical relay contacts burning out, designers use **thyristors**—specifically **Silicon Controlled Rectifiers (SCRs)** and **TRIACs**. Unlike a [bipolar transistor]({{< relref "/element-3/kt-25-transistors-1.md" >}}) that needs continuous base current to stay conducting, a thyristor latches on from a brief trigger pulse at its gate and remains latched until main current drops to zero.

## The Silicon Controlled Rectifier (SCR)

An **SCR** is a four-layer (`P-N-P-N`), three-junction solid-state latch that behaves like a gated one-way [diode]({{< relref "/element-3/kt-24-diodes.md" >}}). The **three terminals of an SCR** are the **anode, cathode, and gate** {{< q "3-23C2" >}}:
- **Anode (A):** Positive main power terminal (as on a standard diode).
- **Cathode (K):** Negative main power terminal.
- **Gate (G):** Control trigger terminal.

### Latching Behavior and Common Applications
Even when the anode is positive relative to the cathode (forward-biased), an SCR blocks current until a brief positive trigger pulse is applied to the **gate**. Once triggered, internal regenerative feedback latches the SCR on with a low forward drop (~1 V). Removing the gate signal does *not* turn the SCR off; it remains latched on until anode-to-cathode current falls below its holding current (which occurs naturally each time an AC waveform crosses zero).

Because the gate trigger pulse can be delayed inside each AC half-cycle ("phase-angle control"), a **light-dimming circuit** is a common circuit that uses an SCR {{< q "3-23C6" >}}, alongside DC motor speed controls, battery chargers, and **crowbar** overvoltage protectors on 13.8 V transceiver supplies (which deliberately short the rail and blow the fuse before an overvoltage damages the radio).

### Connecting Two SCRs to Share AC Power Load
Because a single SCR conducts in only *one* direction (rectifying half of an AC sine wave), wiring two SCRs in parallel with the *same* polarity leaves whichever device triggers microseconds earlier carrying the entire current once the voltage across the pair collapses.

Instead, two similar SCRs are connected in **parallel, reverse polarity** (inverse-parallel) to distribute the power load of an AC circuit {{< q "3-23C1" >}}. In this back-to-back arrangement:
- SCR 1 conducts during the **positive** AC half-cycle while SCR 2 remains reverse-biased.
- SCR 2 conducts during the **negative** AC half-cycle while SCR 1 remains reverse-biased.
Each SCR handles half of the power cycle, providing full-wave bidirectional AC control while splitting thermal dissipation across both devices.

## The TRIAC: Bidirectional AC Power Control in One Package

Wiring two discrete inverse-parallel SCRs works well for heavy industrial loads, but requires two isolated gate trigger circuits. For everyday AC control, manufacturers integrate both opposing SCRs onto a single silicon die controlled by one shared gate, forming a **TRIAC** (*Triode for Alternating Current*):

- A **TRIAC** acts like **two SCRs connected back to back, facing in opposite directions and sharing a common gate** {{< q "3-23C3" >}}.
- Equivalently, a TRIAC is fabricated as **two complementary SCRs in parallel with a common gate terminal** {{< q "3-23C4" >}}.

Because a TRIAC conducts symmetrically in *both* directions during positive and negative AC half-cycles, neither main power terminal is exclusively an anode or a cathode. Consequently, the **three terminals of a TRIAC** are **Gate, Anode 1, and Anode 2** {{< q "3-23C5" >}} (datasheets also label Anode 1 and Anode 2 as **MT1** and **MT2**, for Main Terminal 1 and Main Terminal 2).

### SCR vs. TRIAC Quick Comparison

| Property | SCR (Silicon Controlled Rectifier) | TRIAC (Triode for Alternating Current) |
| :--- | :--- | :--- |
| **Conduction Direction** | **Unidirectional** (one half-cycle only) | **Bidirectional** (both positive & negative AC half-cycles) |
| **Three Terminals** | **Anode, Cathode, Gate** | **Gate, Anode 1, Anode 2** (MT1, MT2) |
| **Equivalent Structure** | Single `P-N-P-N` latching switch | Two inverse-parallel SCRs sharing a common gate |
| **Typical Uses** | Light dimmers, DC crowbars, inverse-parallel AC pairs | AC lamp dimmers, AC fan/motor speed control, solid-state AC relays |

{{< diagram src="diagrams/e3-kt23/scr-and-triac-architecture.svg" caption="Single SCR terminals and half-wave phase control (3-23C2, 3-23C6), inverse-parallel SCR pair sharing an AC load (3-23C1), and TRIAC equivalent symbol with Gate, Anode 1, and Anode 2 (3-23C3–3-23C5)." >}}

## Quick Exam Checkpoints

- **SCR vs. TRIAC terminal names:** An **SCR** has **Anode, Cathode, and Gate** (unidirectional, with a distinct cathode) {{< q "3-23C2" >}}, whereas a **TRIAC** has **Gate, Anode 1, and Anode 2** (bidirectional, with no single cathode) {{< q "3-23C5" >}}. Contrast both with [transistor terminals]({{< relref "/element-3/kt-25-transistors-1.md" >}}) (*Base, Collector, Emitter* for BJTs; *Base 1, Base 2, Emitter* for UJTs).
- **Sharing an AC load with two SCRs:** Two SCRs share AC power safely only when wired in **parallel, reverse polarity**—not parallel same polarity or series {{< q "3-23C1" >}}.
- **TRIAC internal structure:** A TRIAC combines **two back-to-back (complementary) SCRs in parallel with a common gate** {{< q "3-23C3" >}} {{< q "3-23C4" >}}—unlike a *DIAC*, which is a two-terminal trigger diode with no gate.
- **Classic SCR application:** Phase-angle **light-dimming circuits** are a classic SCR application {{< q "3-23C6" >}}.

{{< pool-quiz >}}
