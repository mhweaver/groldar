---
title: "Subelement B: Electrical Math"
element: 3
subelement: "B"
subelement_title: "Electrical Math"
weight: 2
status: "fact-checked"
summary: "Quantitative tools for commercial radio servicing—Ohm's Law limits, frequency and phase geometry, AC power triangles, exponential time constants, complex impedance, and bench design calculations."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement B: Key Topics 9–18)"
  - "U.S. Navy NEETS Module 1 — Introduction to Matter, Energy, and Direct Current (NAVEDTRA 14173)"
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 3 — Introduction to Circuit Protection, Control, and Measurement (NAVEDTRA 14175)"
---

Physical intuition tells you *which way* a circuit responds; electrical math tells you *whether it survives*. On a commercial service bench, you cannot guess whether a dropping resistor will overheat, whether a transmitter frequency counter is within legal tolerance, or how much current a mismatched reactive load will draw. Subelement B (**Key Topics 9 through 18**) builds the quantitative toolkit that turns [Subelement A]({{< relref "/element-3/subelement-a/_index.md" >}})'s physical principles into exact numbers you can measure and verify.

## From Steady DC to Complex Impedance

The ten Key Topics in Subelement B follow a deliberate mathematical progression—starting with steady DC circuits, adding time and phase, and ending with full AC complex impedance and practical design formulas:

### 1. DC Circuits and Component Survival Limits (KT 9, KT 10)
Ohm's Law ($E = IR$) and Kirchhoff's Voltage Law are the bedrock of circuit analysis, but here they are used as practical engineering constraints rather than abstract algebra. You first apply them to scale analog meters with multiplier resistors and drop excess supply voltage across series relay coils ([KT 9]({{< relref "/element-3/kt-09-ohms-law-1.md" >}})). Then you bring power dissipation ($P = E^2 / R$) into the picture to find the maximum safe voltage a resistor can withstand, identify the weakest-link voltage ceiling in parallel branches, and relate RF power to peak-to-peak oscilloscope traces ([KT 10]({{< relref "/element-3/kt-10-ohms-law-2.md" >}})).

### 2. Frequency, Period, and Phase Angle (KT 11, KT 12)
Once a signal alternates, two new dimensions appear: *how fast* it repeats and *where* it sits in its cycle. Frequency and period are exact reciprocals, harmonics are integer multiples of the fundamental, and crystal reference accuracy scales directly in parts per million ([KT 11]({{< relref "/element-3/kt-11-frequency.md" >}}))—essential when checking commercial transmitters against FCC frequency-tolerance rules. Mapping a sine wave to degrees and radians lets you calculate its exact instantaneous voltage at any moment and read phase lead or lag between two waveforms on a dual-trace oscilloscope ([KT 12]({{< relref "/element-3/kt-12-waveforms.md" >}})).

### 3. Steady-State Power Triangles (KT 13) vs. Transient Timing $\tau$ (KT 14, KT 15)
Combining resistance with capacitance or inductance produces two distinct behaviors depending on whether the circuit sees a steady sine wave or a sudden step:

- **In the steady-state AC domain (KT 13):** Reactance shifts current out of phase with voltage by an angle $\theta$. That phase angle forms the AC power triangle, where the power factor ($\cos\theta$) reveals what fraction of the apparent power drawn from a supply is actually converted into real work ([KT 13]({{< relref "/element-3/kt-13-power-relationships.md" >}})).
- **In the time domain (KT 14, KT 15):** Voltage and current cannot jump instantaneously across capacitors or inductors. Instead, they follow universal exponential curves governed by a single time constant ($\tau = RC$ or $\tau = L/R$), reaching 63.2% of their change in one time constant and settling effectively complete at $5\tau$ ([KT 14]({{< relref "/element-3/kt-14-rc-time-constants-1.md" >}})). Because $\tau$ depends on the *product* $RC$, combining identical resistors and capacitors in matched series or parallel networks cancels out the scaling factors and preserves the exact same time constant ([KT 15]({{< relref "/element-3/kt-15-rc-time-constants-2.md" >}}))—a classic design insight for increasing voltage or power ratings without changing circuit timing.

### 4. Complex Impedance and Everyday Bench Math (KT 16, KT 17, KT 18)
Working with AC phase angles one triangle at a time quickly becomes cumbersome. **Complex impedance** solves that problem by packaging resistance and reactance into a single quantity with two interchangeable views: **rectangular form** ($R \pm jX$) makes adding series components effortless ([KT 16]({{< relref "/element-3/kt-16-impedance-networks-1.md" >}})), while **polar form** ($|Z|\angle\theta$) immediately shows total opposition and phase angle for Ohm's Law division and parallel networks ([KT 17]({{< relref "/element-3/kt-17-impedance-networks-2.md" >}})). Finally, [Key Topic 18]({{< relref "/element-3/kt-18-calculations.md" >}}) brings the whole subelement back to the workbench—calculating Zener regulator bias midpoints, transformer turns ratios for impedance matching, percent power-supply regulation, and conductance.

## Working Habits for AC Calculations

Rather than treating these ten chapters as isolated formulas, notice how each AC calculation extends Ohm's Law with angle and time: $R$ generalizes to $Z$, phase angle $\theta$ controls both polar impedance and power factor, and exponential time constants reappear later in filter roll-offs, AVC/AGC attack-and-release times, and radar sweep circuits. Practice every calculation with a scientific calculator so sign conventions ($+jX_L$ versus $-jX_C$) and degree/radian modes become second nature.
