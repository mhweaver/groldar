---
title: "Waveforms"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
key_topic: 12
weight: 12
status: "ai-reviewed"
summary: "Instantaneous sine-wave voltage calculations, radian-to-degree conversion, and reading phase lead/lag on dual-trace waveforms."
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

Building on the geometric model of a $360^\circ$ sine wave introduced in [Waveforms]({{< relref "/element-3/kt-07-waveforms.md" >}}), this chapter puts numerical values on the cycle: calculating instantaneous voltage at any phase angle (in degrees or radians), converting peak-to-peak oscilloscope readings into RMS heating equivalence, and determining lead or lag phase relationships on a dual-trace oscilloscope (**Figure 3B3**). These calculations underpin VOR aviation navigation receivers, quadrature I/Q SDR demodulators, and AC power factor analysis.

## Instantaneous Sine Wave Amplitude: Degrees and Radians

At any phase angle $\theta$ along a pure sine wave with peak amplitude $V_{\text{peak}}$, the instantaneous voltage is:

$$v(\theta) = V_{\text{peak}} \cdot \sin(\theta)$$

Angles in electronics are written in either **degrees** ($360^\circ$ per cycle) or **radians** ($2\pi\text{ rad}$ per cycle, where $\pi\text{ rad} = 180^\circ$). To convert radians to degrees, simply substitute $180^\circ$ for $\pi$:
$$\frac{\pi}{3}\text{ radians} = \frac{180^\circ}{3} = 60^\circ$$

Remember the sign of the sine function across the four quadrants of a $360^\circ$ cycle:
- **Quadrants I & II ($0^\circ$ to $180^\circ$):** Positive half-cycle ($\sin\theta > 0$).
- **Quadrants III & IV ($180^\circ$ to $360^\circ$):** Negative half-cycle ($\sin\theta < 0$).

Three benchmark sine values handle most mental calculations ($30^\circ, 45^\circ, 60^\circ$):
- $\sin 30^\circ = \mathbf{0.500}$
- $\sin 45^\circ = \mathbf{0.707}$
- $\sin 60^\circ = \mathbf{0.866}$

Using these three reference values, each instantaneous-voltage calculation evaluates directly for a sine wave with **$V_{\text{peak}} = 5\text{ volts}$**:

1. **At $\pi/3\text{ radians}$ ($60^\circ$, Quadrant I — positive):**
   $$v = 5\text{ V} \times \sin(60^\circ) = 5\text{ V} \times (+0.866) = +4.33\text{ V} \approx \mathbf{+4.3\text{ volts}}$$ {{< q "3-12B1" >}}

2. **At $150^\circ$ (Quadrant II — $30^\circ$ before $180^\circ$, still positive):**
   $$\sin(150^\circ) = \sin(180^\circ - 150^\circ) = \sin(30^\circ) = +0.5$$
   $$v = 5\text{ V} \times (+0.5) = \mathbf{+2.5\text{ volts}}$$ {{< q "3-12B2" >}}

3. **At $240^\circ$ (Quadrant III — $60^\circ$ past $180^\circ$, negative):**
   $$\sin(240^\circ) = -\sin(240^\circ - 180^\circ) = -\sin(60^\circ) = -0.866$$
   $$v = 5\text{ V} \times (-0.866) = -4.33\text{ V} \approx \mathbf{-4.3\text{ volts}}$$ {{< q "3-12B3" >}}

{{< diagram src="diagrams/e3-kt12/instantaneous-sine-angles.svg" caption="One cycle of a 5 V peak sine wave marking instantaneous amplitudes at 60° (π/3 rad, +4.3 V), 150° (+2.5 V), and 240° (−4.3 V) (3-12B1–3-12B3)." >}}

## Converting Peak-to-Peak Scope Traces to RMS

As defined in [Electrical Measurements]({{< relref "/element-3/kt-06-electrical-measurements.md" >}}), the **RMS value** of an AC waveform equals the DC voltage that produces identical heating in a given resistor as an RMS AC voltage of that same value {{< q "3-12B4" >}}. A $120\text{ V}_{\text{RMS}}$ AC sine wave heats a resistor identically to $120\text{ V DC}$, even though its peak voltage reaches roughly $170\text{ V}$.

Converting a **$340\text{-volt}$ peak-to-peak** pure sine wave (such as a standard North American $120\text{ V}$ AC line viewed on an oscilloscope) back to RMS takes two steps:
1. **Peak-to-Peak to Peak (divide by 2):**
   $$V_{\text{peak}} = \frac{340\text{ V}_{pp}}{2} = 170\text{ V}_{\text{peak}}$$
2. **Peak to RMS (multiply by $0.7071$):**
   $$V_{\text{RMS}} = 170\text{ V} \times 0.7071 \approx \mathbf{120\text{ volts AC}}$$ {{< q "3-12B5" >}}

*(Direct shortcut: $V_{\text{RMS}} = V_{pp} \times 0.3535 = 340 \times 0.3535 = 120.2\text{ V} \approx 120\text{ V AC}$.)*

## Reading Phase Lead and Lag on a Scope: Figure 3B3

When two sine waves of the same frequency appear on a dual-trace [oscilloscope]({{< relref "/element-3/kt-76-oscilloscopes.md" >}}) (with time increasing from **left to right** along the horizontal axis), determining which signal leads and which signal lags follows directly from the time axis:

> **Time runs left-to-right.** The wave that reaches its positive peak (or positive-going zero crossing) *earlier* (further to the left) is **leading**. The wave that reaches the same event *later* (further to the right) is **lagging**.

In official FCC **Figure 3B3**:
- **Signal A** starts at zero going positive at $0^\circ$ and hits its positive peak at $90^\circ$.
- **Signal B** crosses zero going positive $90^\circ$ *later* (at $90^\circ$, shifted to the right of Signal A) and does not hit its positive peak until $180^\circ$.

Because Signal B occurs $90^\circ$ *later* in time (to the right of Signal A), **Signal B is lagging Signal A by 90 degrees** {{< q "3-12B6" >}}, which is mathematically equivalent to saying Signal A leads Signal B by $90^\circ$.

{{< diagram src="figures/element3/fig-3b3.png" caption="Official FCC Figure 3B3: Dual-trace phase comparison. Signal B reaches its positive peak 90° later in time than Signal A, so Signal B lags Signal A by 90° (3-12B6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| 5 V peak at $\pi/3$ rad ($60^\circ$) | $5 \times \sin 60^\circ = 5 \times 0.866 \approx \mathbf{+4.3\text{ V}}$ | {{< q "3-12B1" >}} |
| 5 V peak at $150^\circ$ | Quadrant II: $5 \times \sin 30^\circ = \mathbf{+2.5\text{ V}}$ | {{< q "3-12B2" >}} |
| 5 V peak at $240^\circ$ | Quadrant III: $5 \times (-\sin 60^\circ) \approx \mathbf{-4.3\text{ V}}$ | {{< q "3-12B3" >}} |
| RMS-to-DC equivalence | Same resistor heating as an **equal RMS AC** voltage | {{< q "3-12B4" >}} |
| $340\text{ V}_{pp}$ sine to RMS | Halve to $170\text{ V}_p$, then $\times 0.707 = \mathbf{120\text{ V AC}}$ | {{< q "3-12B5" >}} |
| Figure 3B3 phase shift | Signal B peaks later (to the right) → **lags A by 90°** | {{< q "3-12B6" >}} |

{{< pool-quiz >}}
