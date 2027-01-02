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

A 12-bit digital azimuth encoder or counter divides one complete $360^\circ$ rotation of the radar scanner into $2^{12} = 4{,}096$ discrete angular steps—roughly $0.088^\circ$ per step, substantially finer than a typical $1^\circ\text{–}2^\circ$ horizontal antenna beamwidth. In a digitized radar, the 360-degree sweep splits into **4,096 digitized segments** {{< q "8-35D1" >}}.

Storing hundreds of thousands of range/azimuth pixels in static RAM (SRAM) would be costly and space-intensive, so raster-scan radar displays rely on high-density **DRAM** (introduced in [Memory]({{< relref "/element-3/kt-38-memory.md" >}})), which stands for Dynamic Random Access Memory {{< q "8-35D3" >}}. Each DRAM cell holds a bit as charge on a microscopic capacitor that leaks away within milliseconds unless periodically rewritten. When troubleshooting a raster-scan memory fault where the `"REFRESH"` cycle fails, the circuit under test is **DRAM** {{< q "8-35D2" >}}, because SRAM, ROM, and PROM do not require refresh cycles.

## Dual-Memory Sweep Correlation and Sea Clutter Reduction

Real maritime targets behave differently from sea return and asynchronous radar interference. A wave crest or stray spike flashes at a given range-azimuth cell on one sweep and disappears or shifts on the next, whereas a ship, buoy, or coastline stays in the same cell across consecutive rotations. Storing consecutive sweeps in **dual display memory** and correlating them before painting the screen therefore complements receiver-stage [Sea Clutter (STC)]({{< relref "/element-8/kt-25-sea-clutter-stc.md" >}}) gain shaping.

Beyond scan-converting returns into a steady raster picture, the primary purpose of display system memory is to eliminate **fluctuating targets** such as sea return {{< q "8-35D6" >}}. Dual memory achieves that suppression by digitizing and comparing successive sweeps so only signals appearing in **both sweeps** reach the screen {{< q "8-35D4" >}}. Because a return must be confirmed across two consecutive passes before illuminating a pixel, **2 sequential memory cells** must carry a target return for it to display {{< q "8-35D5" >}}.

{{< diagram src="diagrams/e8-kt35/digital-radar-dual-memory-correlation.svg" caption="Digitized RADAR memory architecture: 4,096 azimuth segments (2¹²), DRAM refresh cycle, and 2-sweep dual-memory AND comparison eliminating random sea-clutter returns (8-35D1–D6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Azimuth resolution | $360^\circ$ sweep divided into $2^{12} = 4{,}096$ digitized segments | {{< q "8-35D1" >}} |
| Refresh-cycle fault | Only DRAM relies on a periodic `REFRESH` cycle | {{< q "8-35D2" >}} |
| DRAM acronym | Dynamic Random Access Memory | {{< q "8-35D3" >}} |
| Clutter suppression | Compares successive sweeps; displays only signals in both | {{< q "8-35D4" >}} |
| Sequential cells needed | Requires 2 sequential memory cells with target returns | {{< q "8-35D5" >}} |
| Primary memory purpose | Eliminates fluctuating targets such as sea return | {{< q "8-35D6" >}} |

{{< pool-quiz >}}
