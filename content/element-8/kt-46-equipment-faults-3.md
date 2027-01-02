---
title: "Equipment Faults-3"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 46
weight: 46
status: "fact-checked"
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

When small buoys and coastal craft disappear from the display or the front-panel magnetron current meter rises while echoes weaken, component-level checks isolate the fault between the front-end mixer and the transmitter. This chapter covers silicon mixer crystal ohmmeter testing, paired crystal-and-TR replacement, low or zero crystal current diagnosis, weak-magnet magnetron overcurrent, and overall small-target sensitivity loss.

## Testing and Replacing Silicon Mixer Crystals

1. **Bench ohmmeter test of a silicon crystal:** A silicon microwave mixer crystal (covered in [Mixers]({{< relref "/element-8/kt-20-mixers.md" >}})) is a point-contact semiconductor **diode**. Tested with an ohmmeter on a high-resistance range so test current stays small enough not to damage the delicate junction, **a functional silicon crystal shows low resistance in one direction (forward bias) and high resistance in the opposite direction (reverse bias)** {{< q "8-46F1" >}} (typically a front-to-back ratio of 10:1 or better; nearly equal readings in both directions indicate a shorted or open junction).
2. **Replacing the TR tube alongside a failed crystal:** A mixer crystal often fails because a sluggish or leaky [TR tube]({{< relref "/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md" >}}) failed to fire rapidly during transmission and allowed a high-power magnetron spike into the receiver branch. Installing a new crystal without replacing the suspect duplexer risks destroying the replacement diode on the next transmit pulse, so whenever a radar mixer crystal fails, **replace both the crystal and the TR tube** {{< q "8-46F2" >}}.
3. **Diagnosing low or zero mixer crystal current:** Driven by the local oscillator, a healthy radar mixer crystal typically draws $0.5\text{–}3\text{ mA}$ of rectified DC current on the front-panel test meter. When mixer crystal current falls to zero or near zero, any of three front-end faults can be responsible—**local oscillator misadjustment**, **TR cell failure**, or **mixer diode degradation**—making **all of the above** the proper diagnostic scope {{< q "8-46F6" >}}.

## Magnetron Weak-Magnet Overcurrent and Missing Small Targets

### High Magnetron Current From a Weak External Magnetic Field
As explained in [Magnetrons]({{< relref "/element-8/kt-12-magnetrons.md" >}}), the **external permanent magnet** bends emitted electrons sideways into cycloidal orbits so they linger in the interaction space and transfer energy into microwave oscillations rather than flying directly from cathode to anode.

If physical shock, overheating, or contact with steel tools **weakens the external magnetic field**:
- Fewer electrons curve sideways, and instead travel directly from cathode to anode like an ordinary vacuum diode.
- **Magnetron current rises sharply**, while **useful microwave RF output power drops**.

Both diagnostic symptoms follow directly from this mechanism:
* An increase in magnetron current coinciding with a decrease in output power indicates a **weakening external magnet** {{< q "8-46F3" >}}.
* Abnormally **high magnetron current** indicates a **defective external magnetic field** {{< q "8-46F5" >}}.

### Failure to Detect Small Targets
When large landmasses and major vessels remain visible while buoys and small boats disappear, overall radar loop sensitivity—transmitted punch, IF gain, and front-end tuning—has degraded. Failure to receive small targets most likely points to the **magnetron** (low transmitter output), the **IF amplifier** (low receiver gain), or **receiver tuning** (off-frequency AFC or LO) {{< q "8-46F4" >}}.

{{< diagram src="diagrams/e8-kt46/mixer-crystal-and-weak-magnet-faults.svg" caption="Microwave bench faults: silicon crystal ohmmeter check and TR pair swap (8-46F1, F2), zero mixer current causes (8-46F6), weak magnetron magnet overcurrent (8-46F3, F5), and missing small targets (8-46F4)." >}}

## Quick Exam Checkpoints

- **Silicon crystal ohmmeter check:** A good crystal reads **low resistance in one direction and high resistance in the opposite direction** {{< q "8-46F1" >}}.
- **Crystal and TR tube replacement:** Always replace **both the crystal and the TR tube** together—never the crystal alone or the crystal and ATR tube {{< q "8-46F2" >}}.
- **Zero mixer crystal current:** Can stem from **LO misadjustment**, **TR cell failure**, or **mixer diode degradation** (**all of the above**) {{< q "8-46F6" >}}.
- **Weakening external magnet:** Weakening the **external magnetic field** reduces electron deflection, driving **magnetron current high** while **RF output power decreases** {{< q "8-46F3" >}} {{< q "8-46F5" >}}.
- **Missing small targets:** Implicates the **magnetron**, **IF amplifier**, or **receiver tuning** {{< q "8-46F4" >}}.

{{< pool-quiz >}}
