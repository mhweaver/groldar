---
title: "Multivibrators"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 37
weight: 37
status: "ai-reviewed"
summary: "Astable (0 stable states), monostable (1 stable state), and bistable (2 stable states) multivibrator operation and output waveforms."
questions:
  - "3-37E1"
  - "3-37E2"
  - "3-37E3"
  - "3-37E4"
  - "3-37E5"
  - "3-37E6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement E, Key Topic 37 — 3-37E1 through 3-37E6)"
  - "U.S. Navy NEETS Module 13 — Introduction to Number Systems and Logic (NAVEDTRA 14185)"
  - "U.S. Navy NEETS Module 22 — Introduction to Digital Computers (NAVEDTRA 14194)"

---

Multivibrators are cross-coupled switching circuits named for the harmonic-rich rectangular waveforms they produce. Built from two cross-coupled transistors or dedicated timer ICs, multivibrators fall into three classes defined by their number of **stable states**: **zero** (*astable*), **one** (*monostable*), or **two** (*bistable*). Those prefixes (*a-* = without, *mono-* = one, *bi-* = two) directly distinguish the operating behavior of each circuit.

## 1. Astable Multivibrator (0 Stable States — Free-Running Clock)

The prefix **"a-"** means *without*, so an **astable** multivibrator has **no stable state**. Both cross-coupled transistor stages are capacitively coupled (AC-coupled), preventing either transistor from staying permanently on or off. As each [RC timing network]({{< relref "/element-3/kt-14-rc-time-constants-1.md" >}}) charges and discharges, the circuit alternates continuously between **two unstable states** {{< q "3-37E2" >}} with no external trigger required—making it a free-running digital clock oscillator. Because each transistor snaps rapidly between hard saturation ($V_C \approx 0\text{ V}$) and full cutoff ($V_C \approx V_{CC}$), the voltage output at the collectors of a common-emitter astable stage is a **square wave** {{< q "3-37E6" >}}.

## 2. Monostable Multivibrator (1 Stable State — One-Shot Timer)

The prefix **"mono-"** means *one*, so a **monostable** multivibrator (commonly called a **one-shot**) rests indefinitely in **one stable state** (for example, `0`) until an external trigger pulse arrives. Once triggered, it flips momentarily into its opposite *quasi-stable* state (`1`) for an RC-timed interval ($t \approx 0.693\,RC$ for a classic two-transistor BJT monostable, or $1.1\,RC$ for a 555 timer IC one-shot) and then returns automatically to its **original state** {{< q "3-37E3" >}}. Practical radio and radar uses include debouncing mechanical switches, stretching narrow trigger spikes into fixed-width pulses, and generating radar transmitter pulse-width gates.

## 3. Bistable Multivibrator (2 Stable States — The Flip-Flop)

The prefix **"bi-"** means *two*, so a **bistable** multivibrator uses DC cross-coupling to rest permanently in either of **two stable states** until triggered—the exact sequential circuit introduced as a **flip-flop** in [Flip-Flops]({{< relref "/element-3/kt-36-flip-flops.md" >}}) {{< q "3-37E4" >}} {{< q "3-37E5" >}}. Because toggling once per input cycle requires two input cycles to complete one full output cycle, a **bistable multivibrator** performs electronic **frequency division** of an AC signal {{< q "3-37E1" >}} (unlike a free-running astable clock, which generates its own independent pulse train). Downstream, chains of these stages power the [digital dividers]({{< relref "/element-3/kt-40-counters-dividers-converters.md" >}}) inside PLL synthesizers.

### The Three Multivibrators at a Glance

| Type | Stable States | Trigger Needed? | Common Name / Output | Primary Function |
| :--- | :---: | :---: | :--- | :--- |
| **Astable** | **0** (2 *unstable* states) | No (self-starting) | Free-running clock; **square wave** at collectors | Clock oscillator, tone or pulse generator |
| **Monostable** | **1** (1 stable, 1 temporary) | Yes (1 trigger → 1 timed pulse) | **One-shot** | Pulse-width timing, switch debouncing, delay |
| **Bistable** | **2** (2 stable states) | Yes (trigger per state flip) | **Flip-flop** | 1-bit memory storage, **electronic frequency divider** |

{{< diagram src="diagrams/e3-kt37/three-multivibrators.svg" caption="Comparison of the three multivibrator families by stable state count and output waveform: astable (0 stable), monostable (1 stable), and bistable (2 stable) (3-37E1–3-37E6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Astable multivibrator | Zero stable states; alternates between two unstable states | {{< q "3-37E2" >}} |
| Astable collector output | Square wave from switching saturation to cutoff | {{< q "3-37E6" >}} |
| Monostable (one-shot) | Switches momentarily, returns after set time to original state | {{< q "3-37E3" >}} |
| Bistable common name | Commonly named a flip-flop | {{< q "3-37E4" >}}, {{< q "3-37E5" >}} |
| Electronic frequency division | Performed by a bistable multivibrator (not astable) | {{< q "3-37E1" >}} |

{{< pool-quiz >}}
