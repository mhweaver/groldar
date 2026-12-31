---
title: "Equipment Faults-3"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 46
weight: 46
status: "draft"
summary: "Silicon mixer crystal diode ohmmeter checks, crystal/TR pair replacement, zero mixer current causes, weak magnetron magnet overcurrent, and missing small targets."
questions:
  - "8-46F1"
  - "8-46F2"
  - "8-46F3"
  - "8-46F4"
  - "8-46F5"
  - "8-46F6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

## Overview & Shipboard Context

When a captain reports that small wooden buoys and fishing boats have vanished off the screen—or the transmitter's front-panel magnetron current meter suddenly pegs high while targets grow dim—your multimeter and front-panel test meters point straight to the culprit! Key Topic 46 focuses on **testing and replacing silicon mixer crystals**, diagnosing **low or zero mixer crystal current**, spotting a **weakening magnetron external magnet**, and isolating **loss of small-target sensitivity**.

---

## Testing & Replacing Silicon Mixer Crystals (and Crystal Current Checks)

1. **Bench Ohmmeter Test of a Silicon Crystal (`8-46F1`):**
   A silicon microwave mixer crystal is fundamentally a point-contact semiconductor **diode** (rectifier). On a low-current analog/digital ohmmeter (using the highest resistance range so meter test current stays tiny and doesn't fry the delicate junction!), **a functional silicon crystal's resistance should be low in one direction (forward bias) and high in the opposite direction (reverse bias)** {{< q "8-46F1" >}} (typically a front-to-back resistance ratio of at least 10:1 or 20:1; equal resistance in both directions means a blown short or open diode!).

2. **Never Replace a Burned Crystal Alone — Swap the TR Tube Too! (`8-46F2`):**
   Why do tough microwave mixer crystals suddenly burn out at sea? Far more often than random aging, a sluggish or leaky **TR tube** failed to fire fast enough during transmit and let a lethal magnetron spike blow straight into the crystal! If you pop a brand-new crystal into the mixer holder without replacing the suspect TR cell, the next transmit burst will immediately fry your brand-new crystal too! Therefore, **whenever a RADAR mixer crystal fails, always replace the crystal and the TR tube** {{< q "8-46F2" >}}.

3. **Diagnosing Low or Zero Mixer Crystal Current (`8-46F6`):**
   Remember from Key Topic 7 (`8-7A5`) that a healthy radar mixer crystal driven by the local oscillator draws roughly **$0.5\text{–}3\text{ mA}$** of rectified DC current—one of the very first front-panel test-meter checks on any dead radar! If mixer crystal current drops near zero, **ALL THREE** of these front-end faults can cause it—so choose **All of the above** {{< q "8-46F6" >}}:
   - **Local oscillator frequency/power misadjustment** (no LO injection reaching the crystal);
   - **TR cell failure** (TR tube shorted or blocking LO coupling / damaging crystal);
   - **Mixer diode degradation** (open or burnt-out crystal junction).

---

## Magnetron Weak-Magnet Overcurrent & Missing Small Targets

### 1. High Magnetron Current + Low RF Output = Weak External Magnet! (`8-46F3` & `8-46F5`)
Recall how a cavity magnetron works (Key Topic 12): the strong **external permanent magnet** bends electrons sideways into swirling cycloidal orbits so they *don't* crash directly from cathode straight into the copper anode! Instead, they linger inside the interaction space, transferring energy efficiently into microwave oscillations!

Now imagine what happens if a technician accidentally rests a steel wrench across the magnet poles or drops/overheats the magnetron, **weakening the external magnetic field**:
- Fewer electrons curve sideways—instead they rocket straight across from cathode to anode like an ordinary shorted vacuum diode!
- **Magnetron plate/cathode current surges UP dramatically**, while **useful microwave RF power output plunges DOWN**!

Both Element 8 questions drill this exact life-saving diagnostic signature:
* **An increase in magnetron current that coincides with a decrease in power output is an indication of the external magnet weakening** {{< q "8-46F3" >}}.
* **A high magnetron current indicates a defective external magnetic field** {{< q "8-46F5" >}}.

### 2. RADAR Failing to Detect Small Targets (`8-46F4`)
When a ship still sees huge cliffs and container ships yet misses faint buoys and small fishing boats, overall radar loop sensitivity (transmitter punch + receiver gain/tuning) has dropped off! Look at the three core RF sensitivity links grouped cleanly in Choice A: **when a RADAR is not receiving small targets, the most likely causes are the magnetron (weak TX power), IF amplifier (low RX gain), or receiver tuning (off-frequency AFC/LO)** {{< q "8-46F4" >}}.

{{< diagram src="diagrams/e8-kt46/mixer-crystal-and-weak-magnet-faults.svg" caption="Microwave bench faults: silicon crystal ohmmeter check and TR pair swap (8-46F1, F2), zero mixer current causes (8-46F6), weak magnetron magnet overcurrent (8-46F3, F5), and missing small targets (8-46F4)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Replace Crystal AND TR Tube Together (`8-46F2`):** Never pick "crystal only" or "crystal and ATR tube"—always replace **the crystal and the TR tube**!
- **High Magnetron Current = Weak Magnetic Field (`8-46F3`, `8-46F5`):** Remember the magnet holds current *back* by bending electrons into orbits; weaken the magnet and current rockets UP while RF power drops!

{{< pool-quiz >}}
