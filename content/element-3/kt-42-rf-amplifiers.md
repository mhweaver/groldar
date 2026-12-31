---
title: "RF Amplifiers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 42
weight: 42
status: "draft"
summary: "Preselector front-end selectivity, low-noise GaAsFET RF amplifiers, and balancing RF gain against mixer IMD."
questions:
  - "3-42F1"
  - "3-42F2"
  - "3-42F3"
  - "3-42F4"
  - "3-42F5"
  - "3-42F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "Original engineering synthesis (public-domain VHF/UHF low-noise RF front-end design)"
---

## Overview & Commercial Radio Context

The **front-end RF amplifier** is the very first active electronic stage an incoming radio wave touches after leaving the antenna feedline. Beginners often assume an RF amplifier's job is to pile on as much raw amplification as possible so the speaker gets louder. In reality, modern superheterodyne receivers get almost all of their massive voltage gain later in the IF strip! A well-engineered VHF/UHF RF amplifier has a far subtler mission: **setting a razor-low noise figure** so faint signals clear the noisy first mixer, **pairing with a preselector** for front-end selectivity and image rejection, and **avoiding excessive gain** that would invite crippling intermodulation interference from nearby transmitters.

---

## Primary Purpose of the Front-End RF Amplifier and LNA Placement

First mixers (such as diode-ring mixers or bipolar mixers) are inherently lossy and noisy—often introducing $6\text{ dB}$ to $10\text{ dB}$ of conversion loss and noise. If a weak microvolt VHF marine or aviation signal went straight from the antenna into a noisy first mixer, it could sink right below the mixer's noise floor.

Placing a quiet RF amplifier ahead of the first mixer boosts the weak signal cleanly before it ever hits that noisy mixer! Therefore:
- **The primary purpose of an RF amplifier in a receiver is to improve the receiver's noise figure** {{< q "3-42F2" >}} (NOT to provide most of the receiver's total gain—that belongs to the IF amplifier stages!).
- Likewise, **in a VHF receiver, a Low-Noise Amplifier (LNA) is most advantageous in the front-end RF stage** {{< q "3-42F6" >}}, right where the signal is weakest and where Friis's formula makes low internal noise count most.

### Modern VHF Preamplifier Technology: GaAsFETs
At VHF, UHF, and microwave frequencies (such as 156 MHz marine VHF, 118–137 MHz aviation VHF, 406 MHz EPIRB/satellite links, and GPS at 1,575 MHz), electrons travel far faster through **Gallium Arsenide (GaAs)** crystal lattices than through ordinary silicon, generating dramatically less thermal/channel noise while amplifying strongly. Consequently, **the advantage of a GaAsFET preamplifier in a modern VHF radio receiver is high gain and a low noise floor** {{< q "3-42F5" >}}.

---

## Front-End Selectivity: The Preselector

A single broadband RF amplifier passes a wide swath of spectrum—sometimes dozens of megahertz wide—allowing strong out-of-band broadcast towers, pagers, and image-frequency signals straight toward the first mixer. To narrow that front-end window *before* mixing occurs, engineers insert a narrow tuned bandpass filter network (LC tuned circuits, helical resonators, or cavity filters) ahead of or tuned with the RF stage, called a **preselector**.

Formally, **selectivity can be achieved in the front-end circuitry of a communications receiver by using a preselector** {{< q "3-42F1" >}}. *(Note why the distractors miss: audio filters and extra IF stages sit far downstream of the front end, and adding another RF stage without narrow filtering only raises overload risk!)*

---

## The "Goldilocks" Rule for RF Amplifier Gain

If some RF front-end gain improves noise figure, why not crank the front-end RF amplifier up to $30\text{ dB}$ or $40\text{ dB}$? Because **too much front-end gain is one of the fastest ways to ruin a VHF receiver!**

1. **How Much Gain Should Be Used?** Just enough—and no more! Specifically, **the RF amplifier stage of a receiver should use sufficient gain to allow weak signals to overcome noise generated in the first mixer stage** {{< q "3-42F3" >}} (typically $10\text{ dB}$ to $15\text{ dB}$ at VHF/UHF, and sometimes $0\text{ dB}$—switched OFF—on noisy HF bands where atmospheric static already dwarfs receiver noise!).
2. **What Goes Wrong With Too Much Front-End Gain?** Every decibel of extra front-end gain amplifies *every* nearby off-channel signal right alongside your desired weak station. Those amplified strong signals slam into the first mixer (or later RF stage), driving it out of its linear region where two strong transmitters mix together internally ($2f_1 - f_2$, $2f_2 - f_1$) and manufacture phantom interfering signals right on top of your operating channel! Therefore, **too much gain in a VHF receiver front end could result in susceptibility to intermodulation interference from nearby transmitters** {{< q "3-42F4" >}}.

{{< diagram src="diagrams/e3-kt42/receiver-frontend-rf-stage.svg" caption="VHF receiver front-end signal chain from preselector through GaAsFET LNA to first mixer, with the optimal RF gain balance bar (3-42F1–3-42F6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **RF Stage vs. IF Stage Roles (`3-42F2` vs. `3-46F1`):** Do *not* pick "To provide most of the receiver gain" for the RF amplifier! The **RF amplifier** primarily **improves the receiver's noise figure** (`3-42F2`), while the **IF amplifier** provides most of the overall gain and narrow channel selectivity!
- **Never "As Much Gain As Possible" (`3-42F3`, `3-42F4`):** Maximum RF front-end gain causes **intermodulation interference** (`3-42F4`). Use only **sufficient gain to overcome noise generated in the first mixer stage** (`3-42F3`).
- **GaAsFET Advantage (`3-42F5`):** **High gain and low noise floor** (watch out for the inverted distractor *"high noise floor"*!).

{{< pool-quiz >}}
