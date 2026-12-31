---
title: "Multivibrators"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 37
weight: 37
status: "draft"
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

## Overview & Commercial Radio Context

The term **multivibrator** sounds mechanical, yet it is a classic electronics name coined in the early 20th century because its sharp rectangular output waveforms are rich in *multiple harmonic vibrations*. Built from two cross-coupled transistors (or logic/timer ICs like the famous 555 timer), multivibrators come in exactly **three** varieties classified by how many **stable states** they possess: **zero** (*astable*), **one** (*monostable*), or **two** (*bistable*). Recognizing those three Greek/Latin prefixes (*a-* = none, *mono-* = one, *bi-* = two) makes every question in Key Topic 37 practically automatic!

---

## 1. Astable Multivibrator (0 Stable States — Free-Running Square-Wave Clock)

The prefix **"a-"** means *without*—so an **astable** multivibrator has **no stable state at all**. Both cross-coupled transistor stages are coupled via capacitors (AC-coupled), so neither transistor can stay ON or OFF permanently; as each RC capacitor charges and discharges, the two transistors endlessly take turns snapping between saturation and cutoff on their own without needing any external trigger pulse!

- **Definition:** **An astable multivibrator is a circuit that alternates between two unstable states** {{< q "3-37E2" >}} (often called a *free-running multivibrator* or digital *clock oscillator*).
- **Output Waveform:** Because each transistor snaps rapidly between hard saturation ($V_C \approx 0\text{ V}$) and full cutoff ($V_C \approx V_{CC}$), **a square wave appears on the voltage outputs at the collectors of an astable multivibrator common-emitter stage** {{< q "3-37E6" >}}.

---

## 2. Monostable Multivibrator (1 Stable State — "One-Shot" Pulse Timer)

The prefix **"mono-"** means *one*—so a **monostable** multivibrator (universally nicknamed a **one-shot**) rests indefinitely in **one stable state** (say `0`) until an external trigger pulse arrives. When triggered, it flips momentarily into its opposite *quasi-stable (unstable)* state (`1`), stays there for a precise duration set by an RC time constant ($t \approx 0.693 RC$), and then snaps automatically back to its original resting state (`0`)!

- **Definition:** **A monostable multivibrator is a circuit that can be switched momentarily to the opposite binary state and then returns after a set time to its original state** {{< q "3-37E3" >}}.
- **Radio/Radar Uses:** Debouncing noisy mechanical switches, stretching narrow trigger spikes into clean fixed-width pulses, and generating precise radar transmitter pulse-width gates.

---

## 3. Bistable Multivibrator (2 Stable States — The Flip-Flop!)

The prefix **"bi-"** means *two*—so a **bistable** multivibrator uses DC cross-coupling so it can rest permanently in *either* of **two stable states** (`0` or `1`), changing state only when commanded by an external input or clock trigger.

That should sound instantly familiar from Key Topic 36!
- **Common Name:** **A bistable multivibrator circuit is commonly named a flip-flop** {{< q "3-37E4" >}} {{< q "3-37E5" >}}.
- **Electronic Frequency Division:** Because a triggered bistable multivibrator toggles once per input cycle (requiring two input cycles to complete one full output cycle), **the frequency of an AC signal can be divided electronically by a bistable multivibrator** {{< q "3-37E1" >}}. *(Whereas an astable/free-running multivibrator generates its own independent clock rather than dividing an incoming frequency cleanly in half!)*

### The Three Multivibrators at a Glance

| Type | Stable States | Trigger Needed? | Nickname / Output | Primary Function |
| :--- | :---: | :---: | :--- | :--- |
| **Astable** | **0** (2 *unstable* states, `3-37E2`) | No (self-starting) | Free-running clock; **square wave** at collectors (`3-37E6`) | Clock oscillator, tone/pulse generator |
| **Monostable** | **1** (1 stable, 1 temporary) | Yes (1 trigger → 1 timed pulse) | **One-shot** (`3-37E3`) | Pulse-width timing, switch debouncing, delay |
| **Bistable** | **2** (2 stable states) | Yes (trigger per state flip) | **Flip-flop** (`3-37E4`, `3-37E5`) | 1-bit memory storage, **electronic frequency divider** (`3-37E1`) |

{{< diagram src="diagrams/e3-kt37/three-multivibrators.svg" caption="Comparison of the three multivibrator families by stable state count and output waveform: astable (0 stable), monostable (1 stable), and bistable (2 stable) (3-37E1–3-37E6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Astable = Two *UNSTABLE* States (`3-37E2`):** Watch choice A (*"alternates between two stable states"*) vs. choice D (**"alternates between two unstable states"**)! A circuit with two *stable* states sits still unless triggered—that's a *bistable* flip-flop, NOT an astable oscillator!
- **Frequency Divider = Bistable (`3-37E1`):** Do not pick astable or free-running multivibrator—frequency division is performed by a **bistable multivibrator** (flip-flop).

{{< pool-quiz >}}
