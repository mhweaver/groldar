---
title: "Equipment Faults"
element: 1
subelement: "C"
subelement_title: "Equipment Operations"
key_topic: 18
weight: 18
status: "fact-checked"
summary: "Shutting down off-frequency or distorted transmitters, normal SITOR SSB meter swings, 24 VDC battery over-voltage faults, tuner bypass resonance, and logging missing 2182 kHz output."
questions:
  - "1-18C1"
  - "1-18C2"
  - "1-18C3"
  - "1-18C4"
  - "1-18C5"
  - "1-18C6"
sources:
  - "2009 FCC Commercial Element 1 Question Pool (Subelement C, Key Topic 18 — 1-18C1 through 1-18C6)"
  - "47 CFR § 80.90, § 80.409 — Suspension of transmission and logging equipment failures (eCFR)"
  - "U.S. Navy NEETS Module 10 (NAVEDTRA 14182) — Vertical Quarter-Wave & Odd-Harmonic Antenna Resonance"
---

Recognizing abnormal transmitter or power-system behavior lets a watch operator silence faulty gear before it disrupts safety channels and report problems accurately for licensed repair.

## Off-Frequency, Overmodulating, or Distorted Transmitters

Because an MROP authorizes operation rather than internal transmitter repair (see [License Requirements]({{< relref "/element-1/kt-02-license-requirements.md" >}})), your legal responsibility when equipment misbehaves is straightforward: **stop transmitting** whenever a shipboard transmitter is off-frequency, overmodulating, or producing a **distorted** signal {{< q "1-18C1" >}} {{< q "1-18C3" >}}. Turning down the microphone gain or dropping to low power does not fix an unstable carrier or splatter—cease operations until a qualified technician (such as a [GROL]({{< relref "/element-3/_index.md" >}}) holder) corrects the fault.

## Normal vs. Faulty Meter Readings

Knowing what a healthy radio looks like keeps you from chasing phantom problems—and helps you catch real failures early:

- **Healthy 60 W PEP SSB transmitter in SITOR mode:** Single-sideband suppressed-carrier (`J3E`) has zero output when silent and peaks proportionally with modulation. During **SITOR** data bursts, the power meter **fluctuates regularly from zero to the 60-watt** relative output reading—that is normal {{< q "1-18C2" >}}. Steady RF power when keyed in silence indicates carrier leak or a fault.
- **Faulty 2182 kHz radiotelephone symptom:** By contrast, **no power output indication** when speaking into the microphone on `2182 kHz` indicates the transmitter or mic path is dead. Report that malfunction to the **Master** immediately and enter it in the station log {{< q "1-18C6" >}}. Failing to reach 600 nm at midday simply reflects normal daytime D-layer absorption on MF (while elevated atmospheric static normally peaks at night—daytime noise bursts typically stem from local storms or nearby shipboard electrical equipment rather than a dead transmitter).
- **24 VDC GMDSS battery charger fault:** A healthy 24-volt lead-acid bank briefly accepts a higher charge voltage (~28–30 V) right after a discharge test, then settles back to a float voltage near 26–27 V. A **constant 30-volt reading** on the GMDSS console voltmeter signals a malfunction—typically an overcharging regulator that can boil away electrolyte and damage the [reserve batteries]({{< relref "/element-1/kt-20-power-sources.md" >}}) {{< q "1-18C4" >}}.

## Emergency Bypass of an Inoperative HF Antenna Tuner

Normally, an automatic [antenna tuner]({{< relref "/element-1/kt-19-antennas.md" >}}) matches a single marine whip across widely spaced HF bands. If the tuner fails completely during an emergency on both **8 MHz** and **22 MHz**, **bypass the tuner** and connect a straight whip or wire antenna approximately **`30 feet`** long {{< q "1-18C5" >}}.

Why does 30 feet work on both bands without a tuner? A vertical monopole against a ship's hull resonates naturally at odd multiples of a quarter wavelength (`λ/4`, `3λ/4`, `5λ/4`), putting a ~30 ft whip near quarter-wave resonance at 8 MHz and three-quarter-wave resonance at 22 MHz. As optional practical intuition (Element 1 itself requires no math), the approximate quarter-wave formula confirms the match:

{{< formula label="Optional Intuition: Resonant Length (Feet) for a Vertical Whip" note="Using 234 / f(MHz) for a quarter-wavelength (λ/4) whip with typical end-effect correction." >}}
L<sub>λ/4</sub> (8 MHz) ≈ 234 / 8 ≈ 29.3 ft &nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp; L<sub>3λ/4</sub> (22 MHz) ≈ 3 × (234 / 22) ≈ 31.9 ft
{{< /formula >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Transmitter off-freq / overmodulating / distorting | **Stop transmitting** | {{< q "1-18C1" >}} |
| Healthy 60 W PEP SSB meter in SITOR mode | Fluctuates regularly **0 to 60 W** relative output | {{< q "1-18C2" >}} |
| Distorted ship transmitter signal | **Cease operations** | {{< q "1-18C3" >}} |
| 24 VDC GMDSS battery malfunction sign | **Constant 30 V** voltmeter reading (overcharge fault) | {{< q "1-18C4" >}} |
| Dead antenna tuner on 8 MHz & 22 MHz | Bypass tuner; use **`~30 ft` straight whip/wire** (`λ/4` & `3λ/4`) | {{< q "1-18C5" >}} |
| 2182 kHz fault to report to Master & log | **No power output indication** when speaking into mic | {{< q "1-18C6" >}} |

{{< pool-quiz >}}
