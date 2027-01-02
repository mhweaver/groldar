---
title: "Mixers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 44
weight: 44
status: "ai-reviewed"
summary: "Superheterodyne mixing products, image frequency calculations (2 × IF), RF-stage image rejection, and mixer overdrive."
questions:
  - "3-44F1"
  - "3-44F2"
  - "3-44F3"
  - "3-44F4"
  - "3-44F5"
  - "3-44F6"
sources:
  - "FCC Commercial Element 3 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 12 — Modulation Principles (NAVEDTRA 14184)"
  - "U.S. Navy NEETS Module 17 — Radio-Frequency Communications Principles (NAVEDTRA 14189)"

---

Commercial marine, aviation, and radar receivers convert incoming radio frequencies to a fixed **Intermediate Frequency (IF)** rather than amplifying and filtering every channel directly at VHF or microwave frequencies. Building sharp, tunable bandpass filters across tens of megahertz of spectrum is impractical, whereas translating every desired station onto one fixed IF (such as $455\text{ kHz}$, $10.7\text{ MHz}$, or $45\text{ MHz}$) lets one permanently tuned crystal or ceramic filter provide uniform selectivity. That frequency translation takes place in the **mixer**, whose nonlinear operation also introduces **image frequencies** and **spurious overdrive products**.

## The Mixing Process and Mixer Output Products

In RF engineering, **mixing** (also called *heterodyning*) differs fundamentally from linear audio mixing on a studio console. A linear audio console simply adds two voltages without creating new frequencies, whereas an RF **mixer** deliberately multiplies two signals inside a nonlinear semiconductor element (such as a Schottky diode ring, JFET, or dual-gate MOSFET).

By the trigonometric product-to-sum identity ($\cos A \cdot \cos B = \frac{1}{2}[\cos(A - B) + \cos(A + B)]$):
- **Mixing** combines two signals to create **sum and difference** frequencies {{< q "3-44F2" >}}.
- As introduced in [PLLs, VCOs, and Mixers]({{< relref "/element-3/kt-31-phase-locked-loops-plls-voltage-controlled-oscillators-vcos-mixers.md" >}}), the principal outputs prior to filtering include both **original frequencies** alongside the **sum and difference** {{< q "3-44F4" >}}.

### What Happens When You Overdrive a Mixer?
Mixers are designed to accept a strong, steady Local Oscillator injection drive alongside a small linear incoming RF signal. If excessive incoming RF signal energy floods into the mixer (for instance, from an over-gained RF preamplifier or a nearby kilowatt broadcast tower), higher-order nonlinear terms ($2f_1 \pm f_2$, $3f_1 \pm 2f_2$, $2f_{\text{RF}} \pm f_{\text{LO}}$, and so on) appear across the spectrum. Overdriving the mixer generates **spurious mixer products** {{< q "3-44F6" >}}, creating false phantom stations ("birdies" and intermodulation chatter) across the receiver band.

## Understanding and Calculating Image Frequencies

A fundamental property of every superheterodyne mixer is that it cannot distinguish whether an incoming signal lies **above** the Local Oscillator by the IF or **below** the Local Oscillator by the exact same IF. Both produce the *exact same difference frequency* ($|f_{\text{signal}} - f_{\text{LO}}| = f_{\text{IF}}$) and pass straight into the IF strip.

As a result, the **desired signal ($f_{\text{RF}}$)** and the unwanted **image frequency ($f_{\text{image}}$)** sit symmetrically on opposite sides of the Local Oscillator ($f_{\text{LO}}$), separated from each other by **twice the IF ($2 \times f_{\text{IF}}$)**:

* **Low-Side Injection ($f_{\text{LO}} < f_{\text{RF}}$, i.e., $f_{\text{LO}} = f_{\text{RF}} - f_{\text{IF}}$):**
  The mirror image sits *below* the LO by one IF:
  $$f_{\text{image}} = f_{\text{LO}} - f_{\text{IF}} = f_{\text{RF}} - 2 f_{\text{IF}}$$

* **High-Side Injection ($f_{\text{LO}} > f_{\text{RF}}$, i.e., $f_{\text{LO}} = f_{\text{RF}} + f_{\text{IF}}$):**
  The mirror image sits *above* the LO by one IF:
  $$f_{\text{image}} = f_{\text{LO}} + f_{\text{IF}} = f_{\text{RF}} + 2 f_{\text{IF}}$$

### Worked Image Calculations

1. **VHF Receiver Image Calculation:**
   - Desired normal channel: $f_{\text{RF}} = 151.000\text{ MHz}$
   - Intermediate Frequency: $f_{\text{IF}} = 11.000\text{ MHz}$
   - Local Oscillator: $f_{\text{LO}} = 140.000\text{ MHz}$
   - Notice $140\text{ MHz}$ lies *below* $151\text{ MHz}$ (low-side injection: $151 - 140 = 11\text{ MHz}$). Stepping $11\text{ MHz}$ to the *opposite* side of the $140.000\text{ MHz}$ LO gives the image frequency:
     $$f_{\text{image}} = 140.000\text{ MHz} - 11.000\text{ MHz} = \mathbf{129.000\text{ MHz}}$$ {{< q "3-44F1" >}}
   - *(Check: $|140.000 - 129.000| = 11.000\text{ MHz}$ and $151 - 2(11) = 129\text{ MHz}$.)*

2. **HF Receiver Image Identification:**
   - A receiver mixes a $13.800\text{ MHz}$ VFO ($f_{\text{LO}}$) with a $14.255\text{ MHz}$ desired signal ($f_{\text{RF}}$) to produce a $455\text{ kHz}$ ($0.455\text{ MHz}$) IF ($14.255 - 13.800 = 0.455\text{ MHz}$).
   - Testing a **$13.345\text{ MHz}$** input gives:
     $$13.800\text{ MHz} - 13.345\text{ MHz} = 0.455\text{ MHz} = 455\text{ kHz}$$
   - Sitting $455\text{ kHz}$ on the opposite side of the $13.8\text{ MHz}$ VFO ($14.255 - 2 \times 0.455 = 13.345\text{ MHz}$), **13.345 MHz** produces the **image response** {{< q "3-44F5" >}}.

## Where Must the Image Frequency Be Rejected?

Once an unwanted image signal reaches the mixer, it converts onto the exact same fixed IF handed off to the [IF amplifier and filter strip]({{< relref "/element-3/kt-45-if-amplifiers.md" >}}), where no IF filter can separate the image from the desired channel.

The only place to stop an image signal is *before* the mixer, using tuned preselector and front-end filtering in the [RF stage]({{< relref "/element-3/kt-42-rf-amplifiers.md" >}})—so image rejection happens in the **RF stage** {{< q "3-44F3" >}}. Choosing a higher first IF—such as $45\text{ MHz}$ or $70\text{ MHz}$ instead of $455\text{ kHz}$—pushes the image $2 \times f_{\text{IF}}$ farther away, making it much easier for the RF stage's tuned bandpass filter to attenuate the image completely.

{{< diagram src="diagrams/e3-kt44/mixer-and-image-frequency.svg" caption="Superheterodyne mixing products, symmetric image frequency separated by 2 × IF from the desired signal, and RF-stage image rejection (3-44F1–3-44F6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Mixing process | Combines two signals to produce sum and difference frequencies | {{< q "3-44F2" >}} |
| Principal mixer outputs | Original frequencies plus sum and difference | {{< q "3-44F4" >}} |
| Mixer overdrive | Generates spurious mixer products | {{< q "3-44F6" >}} |
| VHF image calculation | $f_{\text{LO}} = 140$, $\text{IF} = 11$ → $140 - 11 = 129.000\text{ MHz}$ | {{< q "3-44F1" >}} |
| HF image identification | $13.8 - 0.455 = 13.345\text{ MHz}$ | {{< q "3-44F5" >}} |
| Image rejection stage | Rejected beforehand in the RF stage | {{< q "3-44F3" >}} |

{{< pool-quiz >}}
