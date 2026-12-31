---
title: "Mixers"
element: 3
subelement: "F"
subelement_title: "Receivers"
key_topic: 44
weight: 44
status: "draft"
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
  - "Original engineering synthesis (public-domain superheterodyne heterodyning & image-frequency math)"
---

## Overview & Commercial Radio Context

Why do virtually all commercial marine, aviation, and radar receivers convert incoming radio frequencies to a fixed **Intermediate Frequency (IF)** instead of amplifying and filtering every channel directly at its original VHF or microwave frequency? Because building razor-sharp, tunable bandpass filters across 100 MHz of spectrum is mechanically impossible—whereas shifting every desired station onto one fixed IF (such as $455\text{ kHz}$, $10.7\text{ MHz}$, or $45\text{ MHz}$) lets one permanently tuned crystal or ceramic filter do all the heavy selectivity work! The circuit that performs this frequency shift is the **mixer**—and along with its enormous power comes its classic Achilles' heel: the **image frequency** and **spurious mixer overdrive products**.

---

## The Mixing Process and Mixer Output Products

In RF engineering, **mixing** (also called *heterodyning*) is fundamentally different from linear audio mixing on a studio console! A linear audio console simply adds two voltages without creating new frequencies. An RF **mixer** deliberately multiplies two signals together inside a nonlinear semiconductor element (such as a Schottky diode ring, JFET, or dual-gate MOSFET).

By the trigonometric product-to-sum identity ($\cos A \cdot \cos B = \frac{1}{2}[\cos(A - B) + \cos(A + B)]$):
- **Definition of Mixing:** **The mixing process in a radio receiver is the combination of two signals to produce sum and difference frequencies** {{< q "3-44F2" >}}.
- **Principal Frequencies at a Mixer Output:** As you saw numerically in Key Topic 31 (`3-31D3`), **the principal frequencies that appear at the output of a mixer circuit are the original frequencies and the sum and difference frequencies** {{< q "3-44F4" >}}:
  $$f_{\text{RF}}, \quad f_{\text{LO}}, \quad (f_{\text{RF}} + f_{\text{LO}}), \quad \text{and} \quad |f_{\text{RF}} - f_{\text{LO}}|$$

### What Happens When You Overdrive a Mixer?
Mixers are calibrated to accept a strong, steady Local Oscillator injection drive alongside a *small* linear incoming RF signal. If excessive incoming RF signal energy floods into the mixer (for instance, from an over-gained RF preamplifier or a nearby kilowatt broadcast tower), higher-order nonlinear terms ($2f_1 \pm f_2$, $3f_1 \pm 2f_2$, $2f_{\text{RF}} \pm f_{\text{LO}}$, etc.) explode across the spectrum! Consequently, **if excessive amounts of signal energy overdrive the mixer circuit, spurious mixer products are generated** {{< q "3-44F6" >}}, creating false phantom stations ("birdies" and intermodulation chatter) across the receiver band.

---

## Understanding and Calculating Image Frequencies

Here is the single most important quirk of every superheterodyne receiver: a mixer cannot tell whether an incoming signal is **above** the Local Oscillator by the IF, or **below** the Local Oscillator by the exact same IF! Both produce the *exact same difference frequency* ($|f_{\text{signal}} - f_{\text{LO}}| = f_{\text{IF}}$) and sail straight through the IF filter!

Look at how the **desired signal ($f_{\text{RF}}$)** and the unwanted **image frequency ($f_{\text{image}}$)** sit symmetrically on opposite sides of the Local Oscillator ($f_{\text{LO}}$), separated from each other by **twice the IF ($2 \times f_{\text{IF}}$)**:

* **Low-Side Injection ($f_{\text{LO}} < f_{\text{RF}}$, i.e., $f_{\text{LO}} = f_{\text{RF}} - f_{\text{IF}}$):**
  The mirror image sits *below* the LO by one IF:
  $$f_{\text{image}} = f_{\text{LO}} - f_{\text{IF}} = f_{\text{RF}} - 2 f_{\text{IF}}$$

* **High-Side Injection ($f_{\text{LO}} > f_{\text{RF}}$, i.e., $f_{\text{LO}} = f_{\text{RF}} + f_{\text{IF}}$):**
  The mirror image sits *above* the LO by one IF:
  $$f_{\text{image}} = f_{\text{LO}} + f_{\text{IF}} = f_{\text{RF}} + 2 f_{\text{IF}}$$

### Worked Exam Image Calculations

1. **VHF Receiver Image Calculation (`3-44F1`):**
   - Desired normal channel: $f_{\text{RF}} = 151.000\text{ MHz}$
   - Intermediate Frequency: $f_{\text{IF}} = 11.000\text{ MHz}$
   - Local Oscillator: $f_{\text{LO}} = 140.000\text{ MHz}$
   - Notice $140\text{ MHz}$ is *below* $151\text{ MHz}$ (low-side injection: $151 - 140 = 11\text{ MHz}$). What *other* frequency is also exactly $11.000\text{ MHz}$ away from the $140.000\text{ MHz}$ LO? Go $11\text{ MHz}$ to the *other* side of the LO:
     $$f_{\text{image}} = 140.000\text{ MHz} - 11.000\text{ MHz} = \mathbf{129.000\text{ MHz}}$$ {{< q "3-44F1" >}}
   - *(Double check: $|140.000 - 129.000| = 11.000\text{ MHz}$ — right onto the IF! Notice $151 - 2(11) = 129\text{ MHz}$ too!)*

2. **HF Receiver Image Identification (`3-44F5`):**
   - A receiver mixes a $13.800\text{ MHz}$ VFO ($f_{\text{LO}}$) with a $14.255\text{ MHz}$ desired signal ($f_{\text{RF}}$) to produce a $455\text{ kHz}$ ($0.455\text{ MHz}$) IF ($14.255 - 13.800 = 0.455\text{ MHz}$).
   - Now check what happens when a **$13.345\text{ MHz}$** signal hits the mixer:
     $$13.800\text{ MHz} - 13.345\text{ MHz} = 0.455\text{ MHz} = 455\text{ kHz}!$$
   - Because $13.345\text{ MHz}$ sits exactly $455\text{ kHz}$ on the opposite side of the $13.8\text{ MHz}$ VFO ($14.255 - 2 \times 0.455 = 13.345\text{ MHz}$), **a 13.345 MHz signal will produce an image response in the receiver** {{< q "3-44F5" >}}.

---

## Where Must the Image Frequency Be Rejected?

Once an unwanted image signal reaches the mixer, it gets converted onto the exact same IF frequency as your desired station—at that point, **no IF filter on Earth can ever separate the image from the desired channel!**

The *only* place to stop an image signal is **before** the mixer, using tuned preselector/front-end filtering! Therefore, **the image frequency is normally rejected in the RF stage** {{< q "3-44F3" >}}. *(And notice why engineers often choose a higher first IF—like $45\text{ MHz}$ or $70\text{ MHz}$ instead of $455\text{ kHz}$: pushing the image $2 \times f_{\text{IF}}$ away makes it vastly easier for the RF stage's tuned bandpass filter to crush the image completely!)*

{{< diagram src="diagrams/e3-kt44/mixer-and-image-frequency.svg" caption="Superheterodyne mixing products, symmetric image frequency separated by 2 × IF from the desired signal, and RF-stage image rejection (3-44F1–3-44F6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Direction of Image Frequency (`3-44F1`):** Always check which side of the desired signal the LO sits on! Here $f_{\text{LO}} = 140\text{ MHz}$ is *below* $151\text{ MHz}$, so step *further down* by $11\text{ MHz}$: $140 - 11 = \mathbf{129.000\text{ MHz}}$ (do NOT add $11$ to $151$ to get `162 MHz`—that's the wrong side!).
- **RF Stage Rejects Images (`3-44F3`):** Never pick IF stage! Once the image enters the mixer, it *becomes* the IF frequency—it MUST be rejected beforehand in the **RF** stage!
- **All Four Mixer Outputs (`3-44F4`):** Include the **original frequencies** AND the **sum and difference** frequencies.

{{< pool-quiz >}}
