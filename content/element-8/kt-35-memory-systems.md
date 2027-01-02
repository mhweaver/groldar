---
title: "Memory Systems"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
key_topic: 35
weight: 35
status: "fact-checked"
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
Replacing dim analog phosphor displays with bright digital **raster-scan and LCD indicators** requires high-speed frame-buffer memory to hold incoming radar returns by range and bearing. Once echoes are stored digitally, the display processor can compare successive antenna sweeps to suppress transient sea clutter while keeping steady vessels and navigation aids clearly visible.

## Azimuth Digitization and Dynamic RAM (DRAM)

1. **Digitized 360° Azimuth Resolution:** A 12-bit digital azimuth encoder or counter divides one complete $360^\circ$ rotation of the radar scanner into $2^{12} = \mathbf{4{,}096}$ discrete angular steps (about $0.088^\circ$ per step, substantially finer than a typical $1^\circ\text{–}2^\circ$ horizontal antenna beamwidth). In a digitized radar, the 360-degree sweep is divided into **4,096 digitized segments** {{< q "8-35D1" >}}.
2. **DRAM Definition and Refresh Cycle Troubleshooting:** Storing hundreds of thousands of range/azimuth pixels in static RAM (SRAM) is costly and space-intensive, so raster-scan radar displays use high-density **DRAM**—as introduced in [Memory]({{< relref "/element-3/kt-38-memory.md" >}}):
   - **Acronym:** **DRAM** stands for **Dynamic Random Access Memory** {{< q "8-35D3" >}}.
   - **Refresh Diagnostics:** Each DRAM cell stores a bit as an electric charge on a microscopic capacitor that leaks away within milliseconds unless periodically rewritten (**refreshed**). When troubleshooting a raster-scan radar memory fault where the `"REFRESH"` cycle is not operating correctly, the circuit under test is **DRAM** {{< q "8-35D2" >}} (SRAM, ROM, and PROM do not require refresh cycles).

## Dual-Memory Sweep Correlation and Sea Clutter Reduction

Real maritime targets differ physically from **sea return** and asynchronous radar interference:

- A **wave crest or stray interference spike** appears at a range-azimuth cell on one sweep and disappears or shifts on the next.
- A **ship, buoy, or coastline** remains in the same range and bearing cell across consecutive antenna rotations.

By storing consecutive sweeps in **dual display memory** and correlating them before painting the screen, the digital display complements receiver-stage [Sea Clutter (STC)]({{< relref "/element-8/kt-25-sea-clutter-stc.md" >}}) gain shaping:

1. **Primary Purpose of Display System Memory:** Beyond scan-converting returns into a steady raster picture, the primary purpose of display system memory is to **eliminate fluctuating targets such as sea return** {{< q "8-35D6" >}}.
2. **How Dual Memory Reduces Sea Clutter:** Dual memory reduces sea clutter because **successive sweeps are digitized and compared, and only signals appearing in both sweeps are displayed** {{< q "8-35D4" >}}.
3. **Sequential Memory Cells Required:** Because a target return must be confirmed across two consecutive sweeps before appearing on screen, **2 sequential memory cells** with target returns are required to display the target {{< q "8-35D5" >}}.

{{< diagram src="diagrams/e8-kt35/digital-radar-dual-memory-correlation.svg" caption="Digitized RADAR memory architecture: 4,096 azimuth segments (2¹²), DRAM refresh cycle, and 2-sweep dual-memory AND comparison eliminating random sea-clutter returns (8-35D1–D6)." >}}

## Quick Exam Checkpoints

- **4,096 Azimuth Segments:** A 12-bit azimuth counter divides the $360^\circ$ sweep into $2^{12} = \mathbf{4{,}096}$ digitized segments.
- **DRAM and Refresh Cycles:** **DRAM** (*Dynamic Random Access Memory*) stores bits in leaky capacitors and is the only memory type among SRAM, DRAM, ROM, and PROM that depends on a **REFRESH** cycle.
- **Dual-Memory Correlation:** Requires **2 sequential memory cells** with target returns—comparing successive sweeps so only echoes present in *both* sweeps are displayed—primarily to **eliminate fluctuating targets such as sea return**.

{{< pool-quiz >}}
