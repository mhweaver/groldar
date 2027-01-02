---
title: "Displays"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 29
weight: 29
status: "fact-checked"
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

Marine radar display systems convert microsecond target echoes into a clear navigational picture on the bridge. Over the evolution of shipboard radar, displays have progressed across three generations: vintage analog radial-sweep **Cathode Ray Tubes (CRTs)** requiring a dark viewing hood in daylight, digital-memory **raster-scan CRTs** that refresh continuously like a computer monitor, and modern daylight-viewable **Liquid Crystal Displays (LCDs)**.

## Classic Cathode Ray Tube (CRT) High Voltage & Aquadag Coating

Although modern vessels typically use flat-panel LCDs, commercial Element 8 covers **CRT** physics both for legacy equipment still in service and for high-voltage maintenance safety:

1. **CRT final anode voltage range:** To accelerate the electron beam with enough energy to excite the phosphor screen brightly, CRT anode circuits operate in the **10–50 kV** range {{< q "8-29D2" >}} (commonly around 15–25 kV DC on marine radar monitors, capable of holding a dangerous charge after power is removed).
2. **Conductive graphite "aquadag" coating:** Inside the flared glass funnel of a CRT, a conductive graphite-and-water-glass lining called **aquadag** performs three simultaneous roles {{< q "8-29D3" >}}:
   - **Electrostatic shielding:** Protects the moving electron beam from stray external electric fields;
   - **Final accelerating anode:** Serves as the high-voltage second anode connected directly to the 10–50 kV ultor terminal on the glass bell;
   - **Secondary-emission collection:** Attracts and collects secondary-emission electrons knocked loose when the primary beam strikes the phosphor screen, returning them to the power supply so the screen does not accumulate a repelling negative charge.

## Raster-Scan Radar Displays (Bridging Analog CRT to Digital Memory)

Early radial-sweep PPI (Plan Position Indicator) CRTs only refreshed targets once per antenna revolution (roughly every 2.5 seconds), forcing watch officers to use rubber viewing hoods in bright daylight to see fading phosphor trails. **Raster-scan** radar displays solved daylight viewing by storing returning echoes in digital [memory systems]({{< relref "/element-8/kt-35-memory-systems.md" >}}) (`DRAM`) and reading that frame buffer out continuously at high refresh rates.

- **Scan pattern:** Rather than rotating outward from the center of the screen like a radar spoke, a **raster-type display** sweeps its electron beam **horizontally and vertically across the CRT face** {{< q "8-29D5" >}}, painting line by line from top to bottom across the rectangular screen using orthogonal [sweep circuits]({{< relref "/element-8/kt-30-video-amplifiers-and-sweep-circuits.md" >}}).
- **Digital clock and address bus control:** Unlike a purely analog television receiver, a digital raster-scan radar display steps sequentially through pixel coordinates stored in frame-buffer memory. Consequently, raster scanning is **controlled by clock pulses and requires an address bus** {{< q "8-29D6" >}}.

## Modern Liquid Crystal Displays (LCDs)

Modern multifunction bridge displays use flat-panel **LCDs**, eliminating bulky high-voltage CRT glass funnels while drawing far less power:

- **How LCD images form:** Sandwiched between crossed polarizing glass sheets sits a thin layer of twisted nematic liquid-crystal molecules. Passing current through selected pixel electrodes **causes the liquid crystals to align** {{< q "8-29D4" >}}, twisting or blocking polarized backlight to draw crisp targets, coastlines, and ARPA vectors.
- **Pixel density:** To render small harbor buoys, thin variable range rings, and legible alphanumeric text without jagged stair-stepping, modern LCD bridge displays pack **more than 200 pixels per inch** {{< q "8-29D1" >}}.

{{< diagram src="diagrams/e8-kt29/crt-aquadag-raster-and-lcd.svg" caption="Marine RADAR display technologies: classic 10–50 kV CRT with inner aquadag coating (8-29D2, D3), clocked raster-scan display with address bus (8-29D5, D6), and >200 PPI LCD molecular alignment (8-29D1, D4)." >}}

## Quick Exam Checkpoints

- **Raster scan direction and control:** A raster-type display sweeps **horizontally and vertically across the CRT face** {{< q "8-29D5" >}} (not radially from center to outer edges) and is **controlled by clock pulses and requires an address bus** {{< q "8-29D6" >}}.
- **CRT anode voltage and aquadag:** CRT anode circuits operate at **10–50 kV** (kilovolts, not millivolts) {{< q "8-29D2" >}}, and the internal **aquadag** coating shields the beam, acts as the second anode, and collects secondary-emission electrons {{< q "8-29D3" >}}.
- **LCD operation and resolution:** LCD patterns form when current passes through the crystal causing it to **align** {{< q "8-29D4" >}}, and modern LCD displays exceed **200 pixels per inch** {{< q "8-29D1" >}}.

{{< pool-quiz >}}
