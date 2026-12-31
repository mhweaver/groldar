---
title: "Memory Systems"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 35
weight: 35
status: "draft"
summary: "Digitized 360° radar sweep split into 4,096 azimuth segments, DRAM periodic refresh, and dual-memory 2-sweep sea-clutter correlation."
questions:
  - "8-35D1"
  - "8-35D2"
  - "8-35D3"
  - "8-35D4"
  - "8-35D5"
  - "8-35D6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar display and control systems)"
---

## Overview & Shipboard Context

Moving radar displays from dim analog phosphor tubes to crisp, bright digital **raster/LCD displays** required massive high-speed digital frame-buffer memory (**DRAM**). Once echoes are stored digitally inside memory cells indexed by range and azimuth, the radar gains a remarkable signal-processing superpower: **sweep-to-sweep correlation (dual memory)**—comparing consecutive sweeps to erase random, fleeting ocean wave splashes while painting rock-steady ships and buoys crystal clear!

---

## Azimuth Digitization & Dynamic RAM (DRAM)

1. **Digitized 360° Azimuth Resolution (`8-35D1`):** A standard 12-bit digital azimuth encoder/counter slices one full $360^\circ$ rotation of the radar scanner into $2^{12} = \mathbf{4{,}096}$ fine angular bearings (~$0.088^\circ$ per step—far finer than the antenna's $1^\circ\text{–}2^\circ$ horizontal beamwidth!). Accordingly, **in a digitized RADAR, the 360-degree sweep is divided into 4,096 digitized segments** {{< q "8-35D1" >}}.
2. **DRAM Definition & Refresh Cycle Troubleshooting (`8-35D2` & `8-35D3`):** Because storing hundreds of thousands of radar range/azimuth pixels in bulky static RAM (SRAM) would be prohibitively expensive and power-hungry, raster-scan displays use dense **DRAM**:
   - **Acronym (`8-35D3`):** **The term DRAM stands for Dynamic Random Access Memory** {{< q "8-35D3" >}}.
   - **Refresh Diagnostics (`8-35D2`):** Each DRAM cell stores its bit as a tiny electrical charge on a microscopic capacitor that leaks away within milliseconds unless periodically rewritten (**refreshed**)! Therefore, **when troubleshooting a memory problem in a raster-scan RADAR where the "REFRESH" cycle is not operating correctly, you are working on a DRAM circuit** {{< q "8-35D2" >}} *(SRAM, ROM, and PROM never require refresh cycles!)*.

---

## Dual-Memory Sweep Correlation: Erasing Fluctuating Sea Clutter

Think about the physical difference between a **real target** (a freighter, buoy, or lighthouse) and **sea return / random radar interference** (breaking wave splashes or another ship's asynchronous radar pulse):
- A **wave crest or stray interference spike** flashes in one spot on Sweep #1, then collapses or shifts elsewhere on Sweep #2!
- A **real ship or buoy** sits right in the exact same range/bearing memory cell on Sweep #1 **AND** again on Sweep #2!

By storing two successive sweeps inside **dual display memory** and performing a digital **AND** correlation between them before painting a pixel onto the screen:
1. **Primary Purpose of Display System Memory (`8-35D6`):** Beyond scan-converting to a bright steady picture, **the primary purpose of display system memory is to eliminate fluctuating targets such as sea return** {{< q "8-35D6" >}}.
2. **How Dual Memory Eliminates Sea Clutter (`8-35D4`):** **The dual memory function reduces sea clutter because successive sweeps are digitized and compared, and only signals appearing in both sweeps are displayed** {{< q "8-35D4" >}}.
3. **Sequential Memory Cells Required (`8-35D5`):** Because a target return must verify across **two** consecutive sweeps (stored in **2** sequential memory cells/planes!) before lighting up on screen, **2 sequential memory cells with target returns are required to display the target** {{< q "8-35D5" >}}.

{{< diagram src="diagrams/e8-kt35/digital-radar-dual-memory-correlation.svg" caption="Digitized RADAR memory architecture: 4,096 azimuth segments (2¹²), DRAM refresh cycle, and 2-sweep dual-memory AND comparison eliminating random sea-clutter returns (8-35D1–D6)." >}}

---

## Common Exam Pitfalls & Concept Contrasts

- **4,096 Segments (`8-35D1`):** $2^{12} = \mathbf{4{,}096}$ segments around $360^\circ$ (not 255 or 64!).
- **DRAM = Refresh (`8-35D2`, `D3`):** Only **DRAM** (*Dynamic Random Access Memory*) uses a **REFRESH** cycle!
- **Dual Memory = 2 Sequential Cells (`8-35D4`, `D5`, `D6`):** Compares **2** successive sweeps and displays only signals present in **both**, primarily to **eliminate fluctuating targets such as sea return**.

{{< pool-quiz >}}
