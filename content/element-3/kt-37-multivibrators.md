---
title: "Multivibrators"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 37
weight: 37
status: "fact-checked"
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
  - "Original engineering synthesis (public-domain electronics & digital logic fundamentals)"
---

Multivibrators are cross-coupled switching circuits named for the harmonic-rich rectangular waveforms they produce. Built from two cross-coupled transistors or dedicated timer ICs, multivibrators fall into three classes defined by their number of **stable states**: **zero** (*astable*), **one** (*monostable*), or **two** (*bistable*). Those prefixes (*a-* = without, *mono-* = one, *bi-* = two) directly distinguish the operating behavior of each circuit.

## 1. Astable Multivibrator (0 Stable States — Free-Running Square-Wave Clock)

The prefix **"a-"** means *without*, so an **astable** multivibrator has **no stable state**. Both cross-coupled transistor stages are capacitively coupled (AC-coupled), preventing either transistor from staying permanently on or off. As each [RC timing network]({{< relref "/element-3/kt-14-rc-time-constants-1.md" >}}) charges and discharges, the two transistors alternate continuously between saturation and cutoff without requiring an external trigger pulse.

- **Definition:** **An astable multivibrator is a circuit that alternates between two unstable states** {{< q "3-37E2" >}} (often called a *free-running multivibrator* or digital *clock oscillator*).
- **Output Waveform:** Because each transistor switches rapidly between hard saturation ($V_C \approx 0\text{ V}$) and full cutoff ($V_C \approx V_{CC}$), **a square wave appears on the voltage outputs at the collectors of an astable multivibrator common-emitter stage** {{< q "3-37E6" >}}.

## 2. Monostable Multivibrator (1 Stable State — One-Shot Pulse Timer)

The prefix **"mono-"** means *one*, so a **monostable** multivibrator (commonly called a **one-shot**) rests indefinitely in **one stable state** (for example, `0`) until an external trigger pulse arrives. Once triggered, it switches momentarily into its opposite *quasi-stable (unstable)* state (`1`), holds that state for a fixed interval governed by an RC time constant ($t \approx 0.693 RC$), and then returns automatically to its original resting state (`0`).

- **Definition:** **A monostable multivibrator is a circuit that can be switched momentarily to the opposite binary state and then returns after a set time to its original state** {{< q "3-37E3" >}}.
- **Radio and Radar Uses:** Debouncing mechanical switches, stretching narrow trigger spikes into fixed-width pulses, and generating radar transmitter pulse-width gates.

## 3. Bistable Multivibrator (2 Stable States — The Flip-Flop)

The prefix **"bi-"** means *two*, so a **bistable** multivibrator uses DC cross-coupling to rest permanently in *either* of **two stable states** (`0` or `1`), changing state only when commanded by an external input or clock trigger.

This two-state memory behavior is the exact principle of the [flip-flop]({{< relref "/element-3/kt-36-flip-flops.md" >}}):
- **Common Name:** **A bistable multivibrator circuit is commonly named a flip-flop** {{< q "3-37E4" >}} {{< q "3-37E5" >}}.
- **Electronic Frequency Division:** Because a triggered bistable multivibrator toggles once per input cycle (requiring two input cycles to complete one full output cycle), **the frequency of an AC signal can be divided electronically by a bistable multivibrator** {{< q "3-37E1" >}}. By contrast, an astable (free-running) multivibrator generates its own independent clock rather than dividing an incoming signal into submultiples, a role handled by bistable stages and [digital dividers]({{< relref "/element-3/kt-40-counters-dividers-converters.md" >}}).

### The Three Multivibrators at a Glance

| Type | Stable States | Trigger Needed? | Common Name / Output | Primary Function |
| :--- | :---: | :---: | :--- | :--- |
| **Astable** | **0** (2 *unstable* states) | No (self-starting) | Free-running clock; **square wave** at collectors | Clock oscillator, tone or pulse generator |
| **Monostable** | **1** (1 stable, 1 temporary) | Yes (1 trigger → 1 timed pulse) | **One-shot** | Pulse-width timing, switch debouncing, delay |
| **Bistable** | **2** (2 stable states) | Yes (trigger per state flip) | **Flip-flop** | 1-bit memory storage, **electronic frequency divider** |

{{< diagram src="diagrams/e3-kt37/three-multivibrators.svg" caption="Comparison of the three multivibrator families by stable state count and output waveform: astable (0 stable), monostable (1 stable), and bistable (2 stable) (3-37E1–3-37E6)." >}}

## Quick Exam Checkpoints

- **Astable = Two *Unstable* States:** An astable multivibrator has zero stable states and alternates continuously between two *unstable* states (whereas a circuit with two *stable* states is a *bistable* flip-flop, *not* an astable oscillator).
- **Astable Collector Output:** The voltage output at the collectors of a common-emitter astable multivibrator is a **square wave**.
- **Frequency Divider = Bistable:** Electronic frequency division of an AC signal is performed by a **bistable multivibrator** (flip-flop), rather than a free-running astable circuit.

{{< pool-quiz >}}
