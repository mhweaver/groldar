---
title: "Diodes"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 24
weight: 24
status: "ai-reviewed"
summary: "Junction vs. point-contact diode structures and specialty RF diodes: PIN switches, hot-carrier (Schottky) mixers, varactors, and tunnel diodes."
questions:
  - "3-24C1"
  - "3-24C2"
  - "3-24C3"
  - "3-24C4"
  - "3-24C5"
  - "3-24C6"
sources:
  - "2009 FCC Commercial Element 3 Question Pool (approved 25 June 2009) (Subelement C, Key Topic 24 — 3-24C1 through 3-24C6)"
  - "U.S. Navy NEETS Module 2 — Introduction to Alternating Current and Transformers (NAVEDTRA 14174)"
  - "U.S. Navy NEETS Module 7 — Introduction to Solid-State Devices and Power Supplies (NAVEDTRA 14179)"
  - "U.S. Navy NEETS Module 8 — Introduction to Amplifiers (NAVEDTRA 14180)"

---

While ordinary [junction diodes]({{< relref "/element-3/kt-05-semi-conductors.md" >}}) rectify AC power and [Zener diodes]({{< relref "/element-3/kt-22-voltage-regulators-zener-diodes.md" >}}) establish stable DC voltage references, RF and microwave stages rely on specialized two-terminal diodes engineered for high-frequency switching, mixing, tuning, and oscillation. By altering semiconductor doping profiles, inserting an undoped intrinsic layer, or replacing one semiconductor region with a metal contact, device designers adapt the P-N barrier into PIN switches, hot-carrier (Schottky) mixers, varactor tuning capacitors, and negative-resistance tunnel diodes.

## Structural Categories of Semiconductor Diodes

Looking purely at how the rectifying barrier is constructed, the two main structural categories of semiconductor diodes are **junction** and **point contact** {{< q "3-24C3" >}}:
- **Junction Diodes:** Formed across a broad, planar area where P-type and N-type semiconductor regions meet inside a single crystal wafer. The larger junction area handles substantial current and high reverse voltages (PIV), making junction diodes standard for rectifiers, power switching, and general-purpose signal paths—though the larger area adds junction capacitance that limits very high-frequency performance.
- **Point-Contact Diodes:** Built by pressing a microscopic fine metal wire ("cat's whisker," often tungsten or gold-plated) against a tiny spot on a semiconductor crystal (such as germanium or silicon, like the classic 1N34A). The tiny contact point yields extremely low junction capacitance, historically making point-contact diodes useful for VHF/UHF RF detectors and crystal mixers—at the cost of fragile mechanical and current limits.

## Four Essential Specialty RF Diodes

### 1. PIN Diodes — Solid-State RF Switches & Attenuators
A **PIN diode** sandwiches a wide layer of undoped, high-resistivity **Intrinsic (I)** semiconductor directly between heavily doped **P-type** and **N-type** regions (`P-I-N`).
- When **reverse-biased** (or zero-biased), the wide intrinsic region keeps the P and N plates far apart, creating an exceptionally low capacitance—blocking RF signals like an open switch.
- When **forward-biased** by a steady DC control current, free charge carriers flood the intrinsic layer. Because carrier lifetime in the I-layer is much longer than one RF cycle, the PIN diode does *not* rectify the RF sine wave; instead, it behaves like a linear, low-value resistor controlled smoothly by the DC bias current.

Because they switch silently with zero mechanical relay bounce and handle high RF power without distortion, PIN diodes serve widely as **RF switches** {{< q "3-24C1" >}} (used in transceiver Transmit/Receive antenna switching, band-pass filter bank switching, and voltage-controlled RF attenuators).

### 2. Hot-Carrier (Schottky) Diodes — VHF/UHF Mixers & Detectors
A **hot-carrier diode** (also known as a **Schottky barrier diode**) replaces the P-type semiconductor with a direct **metal-to-N-type-semiconductor** junction. When forward-biased, energetic majority electrons ("hot carriers") shoot directly from the silicon into the metal with **zero minority-carrier charge storage**—meaning there is practically zero reverse-recovery delay when switching at hundreds of megahertz or gigahertz. They also exhibit a very low forward turn-on threshold (~0.2 V–0.3 V) and exceptionally low noise.

Those traits make hot-carrier diodes staples in **VHF and UHF mixers and detectors** {{< q "3-24C2" >}} (such as doubly balanced diode-ring mixers in marine/aviation transceivers and sensitive RF [detectors]({{< relref "/element-3/kt-48-detectors.md" >}})).

### 3. Varactor (Varicap) Diodes — Voltage-Controlled Capacitors
Every reverse-biased P-N junction forms a non-conductive **depletion region** separating conductive P and N sides—physically behaving just like a tiny parallel-plate capacitor. Increasing the reverse-bias voltage pulls charge carriers further apart, *widening* the depletion gap ($d$) and *decreasing* capacitance ($C \propto 1/d$); lowering the reverse voltage narrows the gap and *increases* capacitance.

A **varactor diode** (or *varicap* / *tuning diode*) maximizes this smooth, predictable swing, varying its **internal capacitance** as applied reverse voltage changes {{< q "3-24C5" >}}. Varactors sit inside [Voltage-Controlled Oscillators (VCOs) and Phase-Locked Loops (PLLs)]({{< relref "/element-3/kt-31-phase-locked-loops-plls-voltage-controlled-oscillators-vcos-mixers.md" >}}), FM frequency modulators, and Automatic Frequency Control (AFC) circuits—replacing bulky mechanical tuning capacitors with DC tuning voltages.

### 4. Tunnel (Esaki) Diodes — Negative Resistance, Amplification & Oscillation
A **tunnel diode** (invented by Leo Esaki) is doped roughly 1,000 times more heavily than an ordinary diode, making its depletion barrier microscopically thin (~10 nanometers). Under a small forward voltage, quantum-mechanical electrons actually **tunnel** straight through the energy barrier, causing current to shoot up rapidly to a peak—and then, as forward voltage increases *further*, tunneling shuts off and **current actually drops as voltage rises** before normal diode conduction finally resumes.

That downward-sloping segment of its forward I-V curve—where $\Delta V > 0$ produces $\Delta I < 0$—defines the tunnel diode's hallmark **negative resistance region** {{< q "3-24C6" >}}. Because negative resistance injects energy into a resonant LC or cavity tank to offset circuit losses, tunnel diodes handle both **amplification and oscillation** {{< q "3-24C4" >}}, especially at UHF and microwave frequencies where tunneling is extraordinarily fast.

### Specialty RF Diode Quick Reference

| Diode Type | Key Physical Feature | Primary RF / Circuit Application |
| :--- | :--- | :--- |
| **PIN Diode** | Wide undoped Intrinsic (`I`) layer between P & N | **RF switch** and RF attenuator |
| **Hot-Carrier (Schottky)** | Metal-to-semiconductor junction; ultra-fast, low drop | **VHF & UHF mixers and detectors** |
| **Varactor (Varicap)** | Reverse-biased depletion gap acts as variable dielectric | **Varies internal capacitance with voltage** — VCOs, PLLs, AFC |
| **Tunnel (Esaki)** | Ultra-heavy doping → quantum tunneling | **Negative resistance region**; **amplification & oscillation** |

{{< diagram src="diagrams/e3-kt24/specialty-rf-diodes.svg" caption="Four-quadrant guide to specialty RF diodes: PIN RF switch (3-24C1), hot-carrier/Schottky VHF/UHF mixer and detector (3-24C2), varactor voltage-variable capacitor (3-24C5), and tunnel diode negative-resistance curve enabling amplification and oscillation (3-24C4, 3-24C6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| PIN diode role | Undoped I-layer; **RF switch** / attenuator | {{< q "3-24C1" >}} |
| Hot-carrier (Schottky) role | Metal-semiconductor; **VHF/UHF mixers and detectors** | {{< q "3-24C2" >}} |
| Diode structural categories | **Junction** and **point contact** | {{< q "3-24C3" >}} |
| Tunnel diode capability | Capable of both **amplification and oscillation** | {{< q "3-24C4" >}} |
| Varactor behavior | Varies **internal capacitance** with applied voltage | {{< q "3-24C5" >}} |
| Tunnel diode hallmark | **Negative resistance region** ($\Delta V > 0, \Delta I < 0$) | {{< q "3-24C6" >}} |

{{< pool-quiz >}}
