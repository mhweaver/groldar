---
title: "SCRs, Triacs"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 23
weight: 23
status: "draft"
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

## Overview & Commercial Radio Context

When a shipboard battery charger, bridge instrument-panel dimmer, AC motor controller, or DC power-supply overvoltage "crowbar" circuit needs to switch tens or hundreds of amperes cleanly without mechanical relay contacts burning out, engineers reach for the **thyristor** family—specifically **Silicon Controlled Rectifiers (SCRs)** and **TRIACs**. Unlike a bipolar transistor that needs continuous base current to stay on, a thyristor latches ON from a tiny brief trigger pulse at its gate and stays latched until the main current drops to zero! This Key Topic covers SCR terminals and applications, how pairs of SCRs share AC power loads, and how a TRIAC integrates two complementary SCRs into a single bidirectional AC switch.

---

## The Silicon Controlled Rectifier (SCR)

An **SCR** is a four-layer (`P-N-P-N`), three-junction solid-state latch that behaves like a gated one-way diode. **The three terminals of an SCR are the anode, cathode, and gate** {{< q "3-23C2" >}}:
- **Anode (A):** Positive main power terminal (just like a standard diode).
- **Cathode (K):** Negative main power terminal.
- **Gate (G):** Control trigger terminal.

### Latching Behavior and Common Applications
Even when the anode is positive relative to the cathode (forward-biased), an SCR blocks current completely until a brief positive trigger pulse is applied to the **gate**. The instant the gate triggers it, internal regenerative feedback latches the SCR hard ON with a low forward voltage drop (~1 V). Removing the gate signal does *not* turn the SCR off—it stays latched ON until anode-to-cathode current falls below its holding current (which happens automatically every time an AC waveform crosses zero!).

Because you can delay the gate trigger pulse to fire early or late inside each AC half-cycle ("phase-angle control"), **a light-dimming circuit is a classic circuit that might contain an SCR** {{< q "3-23C6" >}} (alongside DC motor speed controls, battery chargers, and **crowbar** overvoltage protectors on 13.8 V transceiver power supplies that deliberately short the supply rail and blow the fuse before an overvoltage destroys the radio!).

### Connecting Two SCRs to Share AC Power Load
Because a single SCR conducts in only *one* direction (rectifying only half of an AC sine wave), what happens if you wire two SCRs in parallel facing the *same* polarity? Tiny manufacturing differences cause whichever SCR fires a microsecond earlier to latch first, collapsing the voltage across the pair so the second SCR never fires—leaving one SCR hogging 100% of the load!

Instead, **two similar SCRs are connected in parallel, reverse polarity (inverse-parallel / anti-parallel) to safely distribute the power load of an AC circuit** {{< q "3-23C1" >}}. In this back-to-back arrangement:
- SCR 1 conducts during the **positive** AC half-cycle while SCR 2 rests reverse-biased.
- SCR 2 conducts during the **negative** AC half-cycle while SCR 1 rests reverse-biased.
Each SCR handles exactly 50% of the power cycle, giving full-wave bidirectional AC control while neatly splitting thermal dissipation across both devices.

---

## The TRIAC: Bidirectional AC Power Control in One Package

Wiring two discrete inverse-parallel SCRs works great for heavy industrial loads, but requires two separate isolated gate trigger circuits. Engineers solved that for everyday AC control by fabricating both opposing SCRs onto a single silicon chip controlled by one shared gate—creating the **TRIAC** (*Triode for Alternating Current*):

- **A TRIAC acts as two SCRs connected back to back, facing in opposite directions and sharing a common gate** {{< q "3-23C3" >}}.
- Equivalently, **a TRIAC is the semiconductor switch fabricated as two complementary SCRs in parallel with a common gate terminal** {{< q "3-23C4" >}}.

Because a TRIAC conducts symmetrically in *both* directions during positive and negative AC half-cycles, neither main power terminal is exclusively an anode or exclusively a cathode! Consequently, **the three terminals of a TRIAC are Gate, Anode 1, and Anode 2** {{< q "3-23C5" >}} (modern datasheets often label Anode 1 and Anode 2 as **MT1** and **MT2**—Main Terminal 1 and Main Terminal 2—so keep both names in mind, with *Gate, anode 1, and anode 2* being the exact FCC exam wording).

### SCR vs. TRIAC Quick Comparison

| Property | SCR (Silicon Controlled Rectifier) | TRIAC (Triode for Alternating Current) |
| :--- | :--- | :--- |
| **Conduction Direction** | **Unidirectional** (one half-cycle only) | **Bidirectional** (both positive & negative AC half-cycles) |
| **Three Terminals** | **Anode, Cathode, Gate** (`3-23C2`) | **Gate, Anode 1, Anode 2** (MT1, MT2) (`3-23C5`) |
| **Equivalent Structure** | Single `P-N-P-N` latching switch | Two inverse-parallel SCRs sharing a common gate (`3-23C3`, `3-23C4`) |
| **Typical Uses** | Light dimmers (`3-23C6`), DC crowbars, high-power inverse-parallel AC pairs (`3-23C1`) | AC lamp dimmers, AC fan/motor speed control, solid-state AC relays |

{{< diagram src="diagrams/e3-kt23/scr-and-triac-architecture.svg" caption="Single SCR terminals and half-wave phase control (3-23C2, 3-23C6), inverse-parallel SCR pair sharing an AC load (3-23C1), and TRIAC equivalent symbol with Gate, Anode 1, and Anode 2 (3-23C3–3-23C5)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **SCR vs. TRIAC Terminal Names (`3-23C2` vs. `3-23C5`):**
  - **SCR:** **Anode, Cathode, and Gate** (unidirectional—has a distinct cathode!).
  - **TRIAC:** **Gate, Anode 1, and Anode 2** (bidirectional—no single cathode!).
  - Do NOT confuse either with UJT (*Base 1, Base 2, Emitter*), BJT (*Base, Collector, Emitter*), or FET (*Gate, Source, Drain*).
- **Parallel Reverse Polarity (`3-23C1`):** Do NOT pick "parallel, same polarity" or "series"—two SCRs share AC power safely in **parallel, reverse polarity**.
- **TRIAC vs. DIAC (`3-23C3`):** A *DIAC* is a 2-terminal bidirectional trigger diode with **no gate**; a **TRIAC** has the **common gate** terminal.

{{< pool-quiz >}}
