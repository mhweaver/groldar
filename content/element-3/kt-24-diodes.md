---
title: "Diodes"
element: 3
subelement: "C"
subelement_title: "Components"
key_topic: 24
weight: 24
status: "draft"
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
  - "Original engineering synthesis (public-domain RF & microwave diode device physics)"
---

## Overview & Commercial Radio Context

Outside of 60 Hz power supplies, diodes in commercial transceivers, aviation VHF/UHF receivers, and microwave radar front ends rarely act as simple AC-to-DC rectifiers. By tweaking semiconductor doping profiles, adding an undoped intrinsic layer, or replacing one semiconductor side with a metal contact, engineers turn humble two-terminal diodes into **silent solid-state RF antenna switches (PIN diodes)**, **ultra-fast microwave mixers (hot-carrier/Schottky diodes)**, **voltage-tuned electronic capacitors (varactors)**, and even **microwave amplifiers and oscillators (tunnel diodes)**. This Key Topic classifies the two structural diode families and maps each specialty RF diode to its exact physical signature and circuit job.

---

## Structural Categories of Semiconductor Diodes

Looking purely at how the rectifying barrier is physically constructed, **structurally the two main categories of semiconductor diodes are junction and point contact** {{< q "3-24C3" >}}:
- **Junction Diodes:** Formed across a broad, planar area where P-type and N-type semiconductor regions meet inside a single crystal wafer. The larger junction area handles substantial current and high reverse voltages (PIV), making junction diodes standard for rectifiers, power switching, and general-purpose signal paths—though the larger area adds junction capacitance that limits very high-frequency performance.
- **Point-Contact Diodes:** Built by pressing a microscopic fine metal wire ("cat's whisker," often tungsten or gold-plated) against a tiny spot on a semiconductor crystal (such as germanium or silicon, like the classic 1N34A). The tiny contact point yields extremely low junction capacitance, historically making point-contact diodes useful for VHF/UHF RF detectors and crystal mixers—at the cost of fragile mechanical/current limits.

---

## Four Essential Specialty RF Diodes

### 1. PIN Diodes — Solid-State RF Switches & Attenuators
A **PIN diode** sandwiches a wide layer of undoped, high-resistivity **Intrinsic (I)** semiconductor directly between heavily doped **P-type** and **N-type** regions (`P-I-N`).
- When **reverse-biased** (or zero-biased), the wide intrinsic region keeps the P and N plates far apart, creating an exceptionally low capacitance—blocking RF signals like an open switch.
- When **forward-biased** by a steady DC control current, free charge carriers flood the intrinsic layer. Because carrier lifetime in the I-layer is much longer than one RF cycle, the PIN diode does *not* rectify the RF sine wave; instead, it behaves like a clean, linear, low-value resistor controlled smoothly by the DC bias current!

Because they switch silently with zero mechanical relay bounce and handle high RF power without distortion, **one common use for PIN diodes is as an RF switch** {{< q "3-24C1" >}} (used in modern transceiver Transmit/Receive antenna switching, band-pass filter bank switching, and voltage-controlled RF attenuators).

### 2. Hot-Carrier (Schottky) Diodes — VHF/UHF Mixers & Detectors
A **hot-carrier diode** (also universally known as a **Schottky barrier diode**) replaces the P-type semiconductor with a direct **metal-to-N-type-semiconductor** junction. When forward-biased, energetic majority electrons ("hot carriers") shoot directly from the silicon into the metal with **zero minority-carrier charge storage**—meaning there is practically zero reverse-recovery delay when switching at hundreds of megahertz or gigahertz! They also exhibit a very low forward turn-on threshold (~0.2 V–0.3 V) and exceptionally low noise.

For these reasons, **a common use of a hot-carrier diode is in VHF and UHF mixers and detectors** {{< q "3-24C2" >}} (such as doubly-balanced diode-ring mixers in marine/aviation transceivers and sensitive RF power detectors).

### 3. Varactor (Varicap) Diodes — Voltage-Controlled Capacitors
Every reverse-biased P-N junction forms a non-conductive **depletion region** separating conductive P and N sides—physically behaving just like a tiny parallel-plate capacitor! Increasing the reverse-bias voltage pulls charge carriers further apart, *widening* the depletion gap ($d$) and *decreasing* capacitance ($C \propto 1/d$); lowering the reverse voltage narrows the gap and *increases* capacitance.

A **varactor diode** (or *varicap* / *tuning diode*) is specifically engineered to maximize this smooth, predictable capacitance swing. Formally, **a varactor diode is a semiconductor diode that varies its internal capacitance as the voltage applied to its terminals varies** {{< q "3-24C5" >}}. You will encounter varactor diodes again in Subelement D (Key Topic 31) inside **Voltage-Controlled Oscillators (VCOs)**, **Phase-Locked Loops (PLLs)**, FM frequency modulators, and Automatic Frequency Control (AFC) circuits—replacing bulky mechanical tuning capacitors with electronic DC tuning voltages.

### 4. Tunnel (Esaki) Diodes — Negative Resistance, Amplification & Oscillation
A **tunnel diode** (invented by Leo Esaki) is doped roughly 1,000 times more heavily than an ordinary diode, making its depletion barrier microscopically thin (~10 nanometers). Under a small forward voltage, quantum-mechanical electrons actually **tunnel** straight through the energy barrier, causing current to shoot up rapidly to a peak—and then, as forward voltage increases *further*, tunneling shuts off and **current actually drops as voltage rises** before normal diode conduction finally resumes!

That downward-sloping segment of its forward I-V curve—where $\Delta V > 0$ produces $\Delta I < 0$—is called a **negative resistance region**. Thus:
- **The principal characteristic of a tunnel diode is its negative resistance region** {{< q "3-24C6" >}}.
- Because a negative resistance injects energy into a resonant LC or cavity tank circuit to overcome positive circuit losses, **tunnel diodes are the special type of diode capable of both amplification and oscillation** {{< q "3-24C4" >}} (especially at UHF and microwave frequencies where quantum tunneling is extraordinarily fast).

### Specialty RF Diode Quick Reference

| Diode Type | Key Physical Feature | Primary Exam / RF Application |
| :--- | :--- | :--- |
| **PIN Diode** | Wide undoped Intrinsic (`I`) layer between P & N | **RF switch** (`3-24C1`) and RF attenuator |
| **Hot-Carrier (Schottky)** | Metal-to-semiconductor junction; ultra-fast, low drop | **VHF & UHF mixers and detectors** (`3-24C2`) |
| **Varactor (Varicap)** | Reverse-biased depletion gap acts as variable dielectric | **Varies internal capacitance with voltage** (`3-24C5`) — VCOs, PLLs, AFC |
| **Tunnel (Esaki)** | Ultra-heavy doping → quantum tunneling | **Negative resistance region** (`3-24C6`); **amplification & oscillation** (`3-24C4`) |

{{< diagram src="diagrams/e3-kt24/specialty-rf-diodes.svg" caption="Four-quadrant guide to specialty RF diodes: PIN RF switch (3-24C1), hot-carrier/Schottky VHF/UHF mixer and detector (3-24C2), varactor voltage-variable capacitor (3-24C5), and tunnel diode negative-resistance curve enabling amplification and oscillation (3-24C4, 3-24C6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Junction & Point Contact (`3-24C3`):** Electrolytic is a *capacitor* category, not a diode structure! The two structural semiconductor diode categories are **junction and point contact**.
- **PIN Diode Is NOT an RF Rectifier (`3-24C1`):** Because of its long carrier lifetime in the I-layer, a PIN diode specifically avoids rectifying RF—its classic job is as an **RF switch** (or attenuator).
- **Tunnel Diode Pair (`3-24C4`, `3-24C6`):** Always link **tunnel diode** $\leftrightarrow$ **negative resistance region** $\leftrightarrow$ **amplification and oscillation**.

{{< pool-quiz >}}
