---
title: "Automatic Frequency Control - AFC"
element: 8
subelement: "C"
subelement_title: "Receiving Systems"
key_topic: 24
weight: 24
status: "draft"
summary: "Closed-loop RADAR AFC servo tracker: discriminator comparing magnetron vs. klystron (Fig. 8A1 Block 50) and repeller polarity rule for tracking drift."
questions:
  - "8-24C1"
  - "8-24C2"
  - "8-24C3"
  - "8-24C4"
  - "8-24C5"
  - "8-24C6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar receiving systems)"
---

## Overview & Shipboard Context

A high-power cavity magnetron has no electronic fine-tuning pin—its frequency wanders slightly by several megahertz as the tube warms up, ages, or sees changing waveguide SWR from sea spray on the scanner! Since you cannot steer the magnetron back, the radar receiver steers its own **local oscillator (klystron or Gunn diode)** to follow the magnetron wherever it drifts, keeping the difference frequency $|f_{\text{LO}} - f_{\text{mag}}|$ locked squarely on $60\text{ MHz}$ (or $30\text{ MHz}$). That self-tracking servo loop is the **Automatic Frequency Control (AFC)** system.

---

## How the RADAR AFC Loop Works (Blocks & Fig. 8A1 Block 50)

Trace one full trip around the AFC servo loop (matching **Fig. 8A1** from Key Topic 7!):
1. Every time the magnetron fires, a tiny attenuated sample of the magnetron's actual transmitted RF frequency (stepped down through **RF Attenuator Block 47**) beats against the **Klystron Local Oscillator (Block 48)** inside a dedicated **AFC crystal mixer**.
2. The resulting beat pulse enters an AFC IF amplifier and hits a center-tuned **frequency discriminator** (**Block 50 in Fig. 8A1**).
   - **Block 50 Identification (`8-24C6`):** **In Fig. 8A1, block 50 is the discriminator** {{< q "8-24C6" >}}.
   - **Circuit Developing AFC Voltage (`8-24C2`):** **The circuit used to develop AFC voltage in a RADAR receiver is called the discriminator** {{< q "8-24C2" >}}.
   - **What Two Frequencies Are Compared (`8-24C3`):** Because the AFC mixer's IF equals $|f_{\text{klystron}} - f_{\text{magnetron}}|$, **the AFC discriminator continuously compares magnetron and klystron frequencies** {{< q "8-24C3" >}}.
3. Whenever $|f_{\text{LO}} - f_{\text{mag}}|$ equals the exact center IF ($60.0\text{ MHz}$), the discriminator outputs $0\text{ V}$ error. If either tube drifts by even a fraction of a megahertz, the discriminator swings positive or negative and feeds that corrective DC error voltage back to steer the local oscillator right back to $60.0\text{ MHz}$ separation!
   - **What AFC Controls (`8-24C1` & `8-24C4`):** **The AFC system is used to control the frequency of the klystron** {{< q "8-24C1" >}}—more generally, **AFC tracks the transmitted carrier by shifting the local oscillator frequency** {{< q "8-24C4" >}} *(NEVER the magnetron!)*.

---

## Repeller Polarity Physics: Which Way Does Repeller Voltage Move? (`8-24C5`)

Here is a classic Element 8 physics question that becomes 100% intuitive once you visualize electrons bouncing off the klystron's negatively charged **repeller plate**:

* **Scenario (`8-24C5`):**
  - Magnetron transmitter = $3.000\text{ GHz}$
  - Reflex klystron local oscillator = $3.060\text{ GHz}$ (high-side injection, giving $3.060 - 3.000 = 60\text{ MHz}$ IF).
  - Now suppose **the magnetron drifts HIGHER in frequency** (say up to $3.005\text{ GHz}$)!
  - To maintain the exact $60\text{ MHz}$ IF, the klystron LO must ALSO move **HIGHER in frequency** (up to $3.065\text{ GHz}$)!
* **How Do You Make a Reflex Klystron Oscillate HIGHER in Frequency?**
  Think physically about pushing negatively charged electrons back toward the cavity:
  - Making the repeller plate **MORE NEGATIVE** creates a stronger repulsive push!
  - Electrons turn around **sooner / faster** (shorter round-trip transit time $T$)!
  - Shorter cycle time $T$ directly equals **HIGHER frequency** ($f = 1/T$)!

Therefore, **when the magnetron drifts higher in frequency (with high-side LO at 3.060 GHz), the AFC system must cause the klystron repeller plate to become MORE NEGATIVE** {{< q "8-24C5" >}}! *(Easy memory anchor: **"More Negative Repeller = Stronger Push = Faster Bounce = Higher Klystron Frequency!"**)*

{{< diagram src="diagrams/e8-kt24/radar-afc-servo-loop.svg" caption="Closed-loop RADAR AFC servo tracker with discriminator (Fig. 8A1 Block 50) steering the klystron LO repeller plate and worked 3.000/3.060 GHz polarity rule (8-24C1–8-24C6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **AFC Steers the LO, NEVER the Magnetron (`8-24C1`, `8-24C4`):** Always pick **klystron** / **local oscillator**—a cavity magnetron cannot be electronically fine-tuned by AFC!
- **Repeller Polarity Rule (`8-24C5`):** Higher klystron frequency requires a **more negative** repeller plate (do NOT confuse "more negative" with "less negative"!).

{{< pool-quiz >}}
