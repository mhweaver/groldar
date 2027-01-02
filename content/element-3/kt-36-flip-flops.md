---
title: "Flip-Flops"
element: 3
subelement: "E"
subelement_title: "Digital Logic"
key_topic: 36
weight: 36
status: "ai-reviewed"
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
  - "U.S. Navy NEETS Module 13 — Introduction to Number Systems and Logic (NAVEDTRA 14185)"
  - "U.S. Navy NEETS Module 22 — Introduction to Digital Computers (NAVEDTRA 14194)"

---

Combinational [logic gates]({{< relref "/element-3/kt-34-logic-gates.md" >}}) (`AND`, `OR`, `NAND`, `NOR`) have no memory—the moment an input changes, the output responds immediately. Building a radio's channel-memory register, a programmable frequency divider, a digital frequency counter, or a microprocessor CPU register requires **sequential logic** elements capable of retaining past states. The foundational building block of sequential digital hardware is the **flip-flop**.

## Stable States, 1-Bit Storage, and Storage Registers

A **flip-flop**—a *bistable [multivibrator]({{< relref "/element-3/kt-37-multivibrators.md" >}})*, meaning a switching circuit that rests indefinitely in either of two stable states—uses cross-coupled feedback between two logic gates or transistors to lock into **SET** ($Q = 1, \bar{Q} = 0$) or **RESET** ($Q = 0, \bar{Q} = 1$) until a control signal commands it to switch.

* **Stable States:** A flip-flop is a binary sequential logic element with **2 stable states** {{< q "3-36E1" >}} {{< q "3-36E2" >}}.
* **Storage Capacity:** Because those two states encode binary `0` or `1`, a single flip-flop stores **1 bit** of information {{< q "3-36E4" >}}.
* **Storage Registers:** Wiring one flip-flop per bit in parallel builds multi-bit words—so an 8-bit storage register requires **8 R-S flip-flops** {{< q "3-36E5" >}}.

## Frequency Division With Cascaded Flip-Flops

When a flip-flop (such as a J-K or D flip-flop wired to toggle) reverses its output state once on every falling (or rising) clock edge, it takes **two** complete input clock cycles to produce **one** complete output cycle (one clock edge flips $Q$ from `0` to `1`; the next clock edge flips $Q$ back from `1` to `0`). Each toggle flip-flop therefore divides the input frequency by 2.

Cascading $n$ flip-flops in series (feeding the $Q$ output of stage 1 into the clock input of stage 2, and so on) multiplies the division factor by powers of 2:

$$\text{Total Division Ratio} = 2^n$$

- 1 flip-flop: divides by $2^1 = 2$
- **2 flip-flops:** divides by $2^2 = \mathbf{4}$
- 3 flip-flops: divides by $2^3 = 8$
- 4 flip-flops: divides by $2^4 = 16$

Dividing a signal frequency by 4 takes **2 flip-flops** {{< q "3-36E3" >}}. Inside a marine VHF transceiver's [PLL synthesizer]({{< relref "/element-3/kt-31-phase-locked-loops-plls-voltage-controlled-oscillators-vcos-mixers.md" >}}), cascaded flip-flops form the [prescalers and programmable dividers]({{< relref "/element-3/kt-40-counters-dividers-converters.md" >}}) that step a 156 MHz VCO down to a 5 kHz or 25 kHz channel-spacing reference. Wired instead with one stage's data output (`Q`) driving the next stage's data input (`D`) under a *shared* clock, cascaded D flip-flops form a **shift register**, stepping binary bits one stage per clock pulse for serial-to-parallel or parallel-to-serial conversion (as in UARTs and radar range-marker delay lines).

## R-S Flip-Flop Behavior and the Missing Toggle Mode

A clocked **R-S (Reset-Set) flip-flop** has two synchronous data inputs (`S` and `R`), a clock input (`CLK`), and often two overriding **asynchronous** inputs called **Preset (`PRE`)** and **Clear (`CLR`)**:
1. **Synchronous Operation (`S` and `R` with `CLK`):** When `CLK` triggers, `S=1, R=0` sets $Q=1$; `S=0, R=1` resets $Q=0$; `S=0, R=0` holds the previous state.
2. **Asynchronous Override (`PRE` and `CLR`):** `PRE` (which forces $Q=1$) and `CLR` (which forces $Q=0$) act immediately without waiting for `CLK`, overriding synchronous `R-S` clock data whenever an asynchronous override is active.
3. **The Forbidden State (`R=1, S=1` — No Toggle Mode):** Holding both `R` and `S` HIGH (`1, 1`) while pulsing `CLK` commands the flip-flop to set and reset simultaneously, creating an invalid race condition. Unlike a **J-K flip-flop** (which resolves `J=1, K=1` cleanly into **toggle mode**, flipping $Q$ on every clock pulse), an **R-S flip-flop** cannot operate in **toggle mode** with constant R-S inputs and clock pulses {{< q "3-36E6" >}}.

{{< diagram src="diagrams/e3-kt36/flipflop-divider-and-register.svg" caption="Two cascaded bistable flip-flops dividing clock frequency by 4 with aligned timing waveforms, plus R-S vs. J-K toggle behavior (3-36E1–3-36E6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Flip-flop stable states | Binary sequential element with 2 stable states | {{< q "3-36E1" >}}, {{< q "3-36E2" >}} |
| Capacity per flip-flop | Stores 1 bit of information | {{< q "3-36E4" >}} |
| 8-bit storage register | Parallel storage scales linearly: 8 R-S flip-flops | {{< q "3-36E5" >}} |
| Divide-by-4 chain | Division scales as $2^n$: 2 flip-flops divide by 4 | {{< q "3-36E3" >}} |
| Missing toggle mode | R-S flip-flop cannot toggle on constant inputs + clock | {{< q "3-36E6" >}} |

{{< pool-quiz >}}
