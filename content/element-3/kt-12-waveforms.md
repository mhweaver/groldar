---
title: "Waveforms"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 12
weight: 12
status: "draft"
summary: "Instantaneous sine-wave voltage using e = E_peak sin(θ), radian-to-degree conversion, and reading phase lead/lag on dual-trace waveforms."
questions:
  - "3-12B1"
  - "3-12B2"
  - "3-12B3"
  - "3-12B4"
  - "3-12B5"
  - "3-12B6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement B, Key Topic 12 — 3-12B1 through 3-12B6)"
  - "U.S. Navy NEETS Module 2: Alternating Current and Transformers (NAVEDTRA 14174), Sine Waves & Phase Relationships"
---

## Overview & Commercial Radio Context

In Key Topic 7 you learned how a rotating vector sweeps out a $360^\circ$ sine wave. Now we put real numbers on that wave: calculating the exact instantaneous voltage at any phase angle (in degrees or radians), converting a peak-to-peak oscilloscope reading directly into RMS heating equivalence, and reading lead/lag phase relationships off a dual-trace oscilloscope display (**Figure 3B3**)—a core skill used in VOR aviation navigation receivers, quadrature I/Q SDR demodulators, and AC power factor analysis.

---

## Instantaneous Sine Wave Amplitude: Degrees and Radians

At any phase angle $\theta$ along a pure sine wave with peak amplitude $V_{\text{peak}}$, the instantaneous voltage is:

$$v(\theta) = V_{\text{peak}} \cdot \sin(\theta)$$

Angles in electronics are written in either **degrees** ($360^\circ$ per cycle) or **radians** ($2\pi\text{ rad}$ per cycle, where $\pi\text{ rad} = 180^\circ$). To convert radians to degrees, simply substitute $180^\circ$ for $\pi$:
$$\frac{\pi}{3}\text{ radians} = \frac{180^\circ}{3} = 60^\circ$$

Remember the sign of the sine function across the four quadrants of a $360^\circ$ cycle:
- **Quadrants I & II ($0^\circ$ to $180^\circ$):** Positive half-cycle ($\sin\theta > 0$).
- **Quadrants III & IV ($180^\circ$ to $360^\circ$):** Negative half-cycle ($\sin\theta < 0$).

And memorize just three landmark sine values ($30^\circ, 45^\circ, 60^\circ$):
- $\sin 30^\circ = \mathbf{0.500}$
- $\sin 45^\circ = \mathbf{0.707}$
- $\sin 60^\circ = \mathbf{0.866}$

Now watch how effortlessly all three Element 3 instantaneous-voltage calculations fall into place for a sine wave with **$V_{\text{peak}} = 5\text{ volts}$**:

1. **At $\pi/3\text{ radians}$ ($60^\circ$, Quadrant I — positive):**
   $$v = 5\text{ V} \times \sin(60^\circ) = 5\text{ V} \times (+0.866) = +4.33\text{ V} \approx \mathbf{+4.3\text{ volts}}$$ {{< q "3-12B1" >}}

2. **At $150^\circ$ (Quadrant II — $30^\circ$ before $180^\circ$, still positive):**
   $$\sin(150^\circ) = \sin(180^\circ - 150^\circ) = \sin(30^\circ) = +0.5$$
   $$v = 5\text{ V} \times (+0.5) = \mathbf{+2.5\text{ volts}}$$ {{< q "3-12B2" >}}

3. **At $240^\circ$ (Quadrant III — $60^\circ$ past $180^\circ$, negative):**
   $$\sin(240^\circ) = -\sin(240^\circ - 180^\circ) = -\sin(60^\circ) = -0.866$$
   $$v = 5\text{ V} \times (-0.866) = -4.33\text{ V} \approx \mathbf{-4.3\text{ volts}}$$ {{< q "3-12B3" >}}

{{< diagram src="diagrams/e3-kt12/instantaneous-sine-angles.svg" caption="One cycle of a 5 V peak sine wave marking instantaneous amplitudes at 60° (π/3 rad, +4.3 V), 150° (+2.5 V), and 240° (−4.3 V) (3-12B1–3-12B3)." >}}

---

## RMS Meaning and Peak-to-Peak to RMS Conversion

Root-Mean-Square (RMS) voltage connects AC waveforms directly to DC thermal power. Formally, **the RMS value of an AC voltage is equivalent to the DC voltage causing the same heating in a given resistor as the RMS AC voltage of the same value** {{< q "3-12B4" >}}. Read the wording carefully on the exam—one distractor cleverly substitutes *"at the peak AC voltage"* instead of *"as the RMS AC voltage of the same value."* A $120\text{ V}_{\text{RMS}}$ AC sine wave heats a resistor identically to $120\text{ V DC}$ (its peak is actually $170\text{ V}$, not $120\text{ V}$).

Speaking of $120\text{ V AC}$, let's convert a **$340\text{-volt}$ peak-to-peak** pure sine wave (a standard modern North American $120\text{ V}$ outlet viewed on an oscilloscope!) back to RMS:
1. **Peak-to-Peak to Peak (divide by 2):**
   $$V_{\text{peak}} = \frac{340\text{ V}_{pp}}{2} = 170\text{ V}_{\text{peak}}$$
2. **Peak to RMS (multiply by $0.7071$):**
   $$V_{\text{RMS}} = 170\text{ V} \times 0.7071 \approx \mathbf{120\text{ volts AC}}$$ {{< q "3-12B5" >}}

*(Direct shortcut: $V_{\text{RMS}} = V_{pp} \times 0.3535 = 340 \times 0.3535 = 120.2\text{ V} \approx 120\text{ V AC}$.)*

---

## Reading Phase Lead and Lag on a Scope: Figure 3B3

When two sine waves of the same frequency appear on a dual-trace oscilloscope (time increasing from **left to right** along the horizontal axis), determining which signal **leads** and which signal **lags** confuses more students than almost any other diagram—until you remember one crystal-clear rule:

> **Time runs left-to-right. The wave that reaches its positive peak (or positive-going zero crossing) EARLIER (further to the LEFT) is LEADING. The wave that reaches the same event LATER (further to the RIGHT) is LAGGING.**

In official FCC **Figure 3B3**:
- **Signal A** starts at zero going positive at $0^\circ$ and hits its positive peak at $90^\circ$.
- **Signal B** crosses zero going positive $90^\circ$ *later* (at $90^\circ$, shifted to the right of Signal A) and does not hit its positive peak until $180^\circ$.

Because Signal B occurs $90^\circ$ *later* in time (to the right of Signal A), **Signal B is lagging Signal A by 90 degrees** {{< q "3-12B6" >}} (which is mathematically identical to saying Signal A is *leading* Signal B by $90^\circ$—notice the exam choices omit "A is leading B by 90°" and offer **"B is lagging A by 90 degrees"**!).

{{< diagram src="figures/element3/fig-3b3.png" caption="Official FCC Figure 3B3: Dual-trace phase comparison. Signal B reaches its positive peak 90° later in time than Signal A, so Signal B lags Signal A by 90° (3-12B6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Calculator Mode Trap:** In `3-12B1`, $\pi/3$ is in **radians** ($60^\circ$), whereas `3-12B2` ($150^\circ$) and `3-12B3` ($240^\circ$) are in **degrees**. Always verify your calculator's DEG/RAD mode—or convert $\pi/3$ mentally to $60^\circ$!
- **Peak vs. Peak-to-Peak in `3-12B5`:** Multiplying $340\text{ V}_{pp}$ directly by $0.707$ gives $240\text{ V}$ (distractor B)—don't forget to divide peak-to-peak by **2** first to get peak ($170\text{ V}$), then multiply by $0.707$ to get **$120\text{ V}$**.
- **Left vs. Right on Phase Diagrams (`3-12B6`):** Don't think "further right = ahead"! On a time graph, further right means *later in time* = **lagging**.

{{< pool-quiz >}}
