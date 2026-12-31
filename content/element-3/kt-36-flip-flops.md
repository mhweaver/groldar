---
title: "Flip-Flops"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 36
weight: 36
status: "draft"
summary: "Bistable flip-flops, 1-bit storage, shift registers, cascaded divide-by-4 frequency division, and R-S vs. J-K toggle behavior."
questions:
  - "3-36E1"
  - "3-36E2"
  - "3-36E3"
  - "3-36E4"
  - "3-36E5"
  - "3-36E6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement E, Key Topic 36 — 3-36E1 through 3-36E6)"
  - "Original engineering synthesis (public-domain electronics & digital logic fundamentals)"
---

## Overview & Commercial Radio Context

Basic combinational logic gates (`AND`, `OR`, `NAND`, `NOR`) have zero memory—the moment an input changes, the output changes immediately. To build a radio's channel-memory register, a PLL programmable frequency divider, a digital frequency counter, or a microprocessor CPU register, you need **sequential logic** elements that remember past states. The foundational building block of all sequential digital hardware is the **flip-flop**.

---

## Stable States, 1-Bit Storage, and Storage Registers

A **flip-flop** (technically a *bistable multivibrator*) uses cross-coupled feedback between two logic gates or transistors so that it locks stably in either of **two** opposite output states: **SET** ($Q = 1, \bar{Q} = 0$) or **RESET** ($Q = 0, \bar{Q} = 1$), holding that state indefinitely until a new control signal commands it to flip.

* **Number of Stable States:** **A flip-flop circuit is a binary sequential logic element with 2 stable states** {{< q "3-36E1" >}} {{< q "3-36E2" >}}.
* **Storage Capacity per Flip-Flop:** Because those two stable states encode either binary `0` or binary `1`, **1 bit of information can be stored in a single flip-flop circuit** {{< q "3-36E4" >}}.
* **Building Multi-Bit Storage Registers:** To hold an entire multi-bit binary word (such as an 8-bit byte), engineers place one flip-flop per bit side-by-side in parallel. Therefore, **8 R-S flip-flops are required to construct an 8-bit storage register** {{< q "3-36E5" >}}.

---

## Frequency Division With Cascaded Flip-Flops

When a flip-flop (such as a J-K or D flip-flop wired in toggle configuration) flips its output state once on every falling (or rising) clock edge, it takes **two** complete input clock cycles to produce **one** complete output cycle (one clock edge flips $Q$ from `0` to `1`; the next clock edge flips $Q$ back from `1` to `0`). That means **every single toggle flip-flop divides the input frequency by 2**!

Cascading $n$ flip-flops in series (feeding the $Q$ output of stage 1 into the clock input of stage 2, and so on) multiplies the division factor by powers of 2:

$$\text{Total Division Ratio} = 2^n$$

- 1 flip-flop: divides by $2^1 = 2$
- **2 flip-flops:** divides by $2^2 = \mathbf{4}$
- 3 flip-flops: divides by $2^3 = 8$
- 4 flip-flops: divides by $2^4 = 16$

Accordingly, **2 flip-flops are required to divide a signal frequency by 4** {{< q "3-36E3" >}}. *(RF Connection: Inside a marine VHF transceiver's PLL synthesizer, chains of high-speed flip-flops divide a 156 MHz VCO down to a 5 kHz or 25 kHz channel-spacing reference!)*

---

## R-S Flip-Flop Capabilities — And What It CANNOT Do

A clocked **R-S (Reset-Set) flip-flop** has two synchronous data inputs (`S` and `R`), a clock input (`CLK`), and often two overriding **asynchronous** inputs called **PRESET (`PRE`)** and **CLEAR (`CLR`)**:
1. **Synchronous Operation (`S` and `R` with `CLK`):** When `CLK` triggers, `S=1, R=0` sets $Q=1$; `S=0, R=1` resets $Q=0$; `S=0, R=0` holds the previous state.
2. **Asynchronous Override (`PRE` and `CLR`):** `PRE` (forces $Q=1$) and `CLR` (forces $Q=0$) act **immediately without waiting for `CLK`**, and they take top priority—refusing/overriding synchronous `R-S` clock data whenever an asynchronous override is active!
3. **The Forbidden State (`R=1, S=1` — NO Toggle Mode!):** What happens if you hold both `R` and `S` HIGH (`1, 1`) and pulse `CLK`? You are commanding the flip-flop to simultaneously SET and RESET—an invalid/ambiguous race condition! Unlike a **J-K flip-flop** (which resolves `J=1, K=1` cleanly into **toggle mode**, flipping $Q$ every clock pulse), **an R-S flip-flop is NOT capable of operating in toggle mode with R-S inputs held constant and CLK initiated** {{< q "3-36E6" >}}.

{{< diagram src="diagrams/e3-kt36/flipflop-divider-and-register.svg" caption="Two cascaded bistable flip-flops dividing clock frequency by 4 with aligned timing waveforms, plus R-S vs. J-K toggle behavior (3-36E1–3-36E6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Divide-by-4 Takes TWO Flip-Flops, Not Four (`3-36E3`):** Frequency division is exponential ($2^n$), NOT linear! 2 flip-flops give $2^2 = 4$ (4 flip-flops would divide by $2^4 = 16$!).
- **8-Bit Register Takes EIGHT Flip-Flops (`3-36E5`):** Storage capacity IS linear (1 bit per flip-flop $\implies$ **8** flip-flops for 8 bits!). Do not confuse storage ($1\text{ bit/FF}$) with frequency division ($2^n$)!
- **R-S vs. J-K Toggle (`3-36E6`):** Only a **J-K** (or **T**) flip-flop toggles with constant inputs on every clock; an **R-S** flip-flop **cannot** operate in toggle mode!

{{< pool-quiz >}}
