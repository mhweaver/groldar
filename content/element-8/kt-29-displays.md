---
title: "Displays"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 29
weight: 29
status: "draft"
summary: "Classic 10–50 kV CRT with aquadag coating, clocked raster-scan geometry with address bus, and >200 PPI LCD molecular alignment."
questions:
  - "8-29D1"
  - "8-29D2"
  - "8-29D3"
  - "8-29D4"
  - "8-29D5"
  - "8-29D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---

## Overview & Shipboard Context

Subelement D shifts from microwave receivers up to the ship's wheelhouse—examining the **Display & Control Systems** that turn raw microsecond target echoes into a clear, daylight-readable navigation picture. Marine radar displays evolved across three distinct generations: vintage analog radial-sweep **CRTs (Cathode Ray Tubes)** that required a dark viewing hood in daylight, digital-memory **raster-scan CRTs** that painted bright, steady TV-like images across the whole screen, and modern crisp, daylight-viewable **LCDs (Liquid Crystal Displays)**. Key Topic 29 covers the core hardware physics of all three!

---

## Classic Cathode Ray Tube (CRT) High Voltage & Aquadag Coating

Even though modern bridges run flat-panel LCDs, commercial Element 8 still tests classic **CRT** physics thoroughly (both for legacy vessels still at sea and for lethal high-voltage safety!):

1. **CRT Final Anode Voltage Range (`8-29D2`):** To accelerate the electron beam hard enough to strike the phosphor screen and glow brightly enough to see in a dim wheelhouse, **voltages used in CRT anode circuits are in the range of 10 – 50 kV** {{< q "8-29D2" >}} (commonly around 15–25 kV DC on marine radar monitors—capable of delivering a severe shock and storing charge long after power-off!).
2. **The Conductive Graphite "Aquadag" Coating (`8-29D3`):** Look inside the flared glass funnel of a CRT and you will see a dark black graphite-and-water-glass conductive paint lining the inner glass wall, known as **aquadag**. That single conductive coating simultaneously performs **three** indispensable jobs—so for `8-29D3` choose **All of the above** {{< q "8-29D3" >}}:
   - **Protects the moving electron beam from stray external electric fields** (electrostatic shielding);
   - **Acts as the high-voltage second (final) accelerating anode** (connected directly to the 10–50 kV ultor button on the glass bell!);
   - **Attracts and collects secondary-emission electrons** knocked loose when the primary beam hits the phosphor screen, returning them smoothly to the power supply so the screen doesn't build up a repelling negative charge!

---

## Raster-Scan Radar Displays (Bridging Analog CRT to Digital Memory)

Early radial-sweep PPI (Plan Position Indicator) CRTs only painted targets once every 2.5 seconds as the spinning beam swept past, forcing officers to squint through rubber viewing hoods in bright sunlight to catch fading phosphor trails.

**Raster-scan** radar displays solved daylight viewing completely by digitizing returning radar echoes into digital display memory (`DRAM`) and reading that memory out continuously at high refresh rates like a computer monitor!
* **Scan Pattern (`8-29D5`):** Rather than rotating outward from screen center like a radar spoke, **a raster-type display sweeps its electron beam horizontally and vertically across the CRT face** {{< q "8-29D5" >}} (sweeping left-to-right line-by-line from top to bottom across the entire rectangular screen!).
* **Digital Clock & Address Bus Control (`8-29D6`):** Unlike a plain analog TV receiver, a digital raster-scan radar display steps smoothly through pixel coordinates stored in digital frame-buffer memory. Accordingly, **the most correct statement regarding a raster scan display is that raster scanning is controlled by clock pulses and requires an address bus** {{< q "8-29D6" >}}.

---

## Modern Liquid Crystal Displays (LCDs)

Today's shipboard multifunction radar displays use high-brightness flat-panel **LCDs**, eliminating bulky 17 kV CRT glass funnels completely while drawing a fraction of the power:
* **How LCD Images Form (`8-29D4`):** Sandwiched between crossed polarizing glass sheets sits a microscopic layer of twisted nematic liquid-crystal molecules. Applying electrical drive across selected pixel electrodes changes the molecules' physical orientation, twisting or blocking polarized backlight to draw crisp targets, coast charts, and ARPA vectors! In the exact wording of the FCC Element 8 pool, **LCD patterns are formed when current passes through the crystal causing them to align** {{< q "8-29D4" >}}.
* **Modern Pixel Density (`8-29D1`):** To render tiny harbor buoys, razor-thin variable range rings, and fine ARPA alphanumeric text without jagged stair-stepping, **modern LCD bridge screens pack more than 200 pixels per inch** {{< q "8-29D1" >}}.

{{< diagram src="diagrams/e8-kt29/crt-aquadag-raster-and-lcd.svg" caption="Marine RADAR display technologies: classic 10–50 kV CRT with inner aquadag coating (8-29D2, D3), clocked raster-scan display with address bus (8-29D5, D6), and >200 PPI LCD molecular alignment (8-29D1, D4)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **Raster Scan Direction (`8-29D5`):** Never pick "center to outer edges" or "rotating pattern"—those describe vintage *radial PPI* sweeps! **Raster** scans **horizontally and vertically across the CRT face** (and uses **clock pulses + an address bus**, `8-29D6`!).
- **CRT Anode Voltage Units (`8-29D2`):** **10–50 kV** (kilovolts, NOT millivolts!).
- **Modern LCD Pixel Count (`8-29D1`):** **Greater than 200 pixels per inch** (Choice A).

{{< pool-quiz >}}
