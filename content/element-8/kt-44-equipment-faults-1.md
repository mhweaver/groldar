---
title: "Equipment Faults-1"
element: 8
subelement: "F"
subelement_title: "Installation, Maintenance & Repair"
key_topic: 44
weight: 44
status: "fact-checked"
summary: "Visual PPI screen fault diagnosis: STC blank center, oval range rings, slow TR recovery, concave pier, fixed bright ring, and missing memory block."
questions:
  - "8-44F1"
  - "8-44F2"
  - "8-44F3"
  - "8-44F4"
  - "8-44F5"
  - "8-44F6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009, updated 6 March 2024)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain marine radar antenna, waveguide, maintenance, and safety systems)"
---

Visual distortions on a Plan Position Indicator (PPI) or raster-scan radar display often identify a misadjusted front-panel control or failing circuit before test instruments are connected. By matching each geometric anomaly on screen to the timing, sweep, duplexer, receiver, or memory stage that builds that portion of the picture, a technician can isolate display faults systematically.

## Classic RADAR Screen Symptoms and Root Causes

### Center Blank Spot Scaling Inversely With Range: STC vs. TR Cell
Consider a circular blank hole around the center of the PPI screen (for example, from `0` to `1.5 NM`) where both targets and sea return are missing, and notice that switching from the `3-mile` scale to the `12-mile` scale makes that blank circle shrink physically on the screen—showing that the blind interval lasts a *fixed number of microseconds* immediately following each transmit pulse.

Two distinct faults—one operator setting and one failed hardware component—produce this exact fixed-time close-in blind spot:
* **Misadjusted front-panel control:** Turning [Sensitivity Time Control (STC)]({{< relref "/element-8/kt-25-sea-clutter-stc.md" >}}) up excessively drives close-in IF receiver gain to minimum for the first several microseconds after transmission, erasing all close-range targets. When a center blank spot shrinks as the range scale increases, check the **STC control** {{< q "8-44F1" >}}.
* **Defective hardware component:** If reducing the STC control still leaves that blank circle at the center, the gas-filled [TR (or TRL limiter) cell]({{< relref "/element-8/kt-16-tr-atr-circulators-directional-couplers-2.md" >}}) has developed excessive de-ionization recovery time, remaining ionized and shorted long after the transmit pulse ends and blinding the receiver for the first few miles—pointing directly to a defective **TR (TRL) cell** {{< q "8-44F3" >}}.

### Oval-Shaped Range Rings
Fixed range rings are timed at uniform intervals and should appear circular on a calibrated PPI. If range rings stretch vertically or horizontally into ovals, the horizontal ($X$) and vertical ($Y$) deflection amplitudes are unequal, pointing to a fault in the **sweep generation circuit** {{< q "8-44F2" >}} (covered in [Video Amplifiers and Sweep Circuits]({{< relref "/element-8/kt-30-video-amplifiers-and-sweep-circuits.md" >}})).

### Straight Pier Bending Concavely Near Center
When a vessel lies alongside a straight pier or seawall, microwave energy takes a measurable fraction of a microsecond to travel through the waveguide run between transmitter, antenna, and receiver. If the display sweep starts slightly *before* or *after* the microwave pulse actually leaves the antenna (a range-zero offset), a straight target passing close to the origin warps into a concave or convex curve. A straight pier bending concavely near the center of the PPI calls for adjusting the **waveguide compensation delay line** {{< q "8-44F4" >}}.

### Bright Wide Ring at Fixed Distance on All Digital Ranges
If the transmitter operates normally while a digital-video radar paints a solid bright, wide ring at the exact same physical screen radius across *every* digital range scale, a stuck bit is repeating at a fixed sample address across every azimuth spoke regardless of scale. That symptom isolates the fault to the **video storage RAM** or shift register {{< q "8-44F5" >}}.

### Missing Video in a Rectangular Block on a Raster-Scan Display
A raster-scan radar paints its screen by reading pixels sequentially out of [display memory]({{< relref "/element-8/kt-35-memory-systems.md" >}}), where individual memory chips or banks map to specific rectangular tiles of screen pixels. Whereas a sweep or power-supply fault blanks entire lines or the full screen, missing video confined to a rectangular block points directly to a **memory area failure** {{< q "8-44F6" >}}.

{{< diagram src="diagrams/e8-kt44/ppi-display-fault-gallery.svg" caption="Visual PPI screen fault gallery: STC blank center (8-44F1), oval range rings (8-44F2), TR slow recovery (8-44F3), concave pier (8-44F4), fixed bright ring (8-44F5), and missing memory block (8-44F6)." >}}

## Quick Exam Checkpoints

| Concept | Mental Anchor | Pool Ref |
| --- | --- | --- |
| Center blank spot (control) | Shrinking blind hole on longer scales points to excessive STC | {{< q "8-44F1" >}} |
| Oval range rings | Unequal $X/Y$ amplitude implicates the sweep generation circuit | {{< q "8-44F2" >}} |
| Center blank spot (hardware) | Slow de-ionization recovery implicates a defective TR (TRL) cell | {{< q "8-44F3" >}} |
| Concave straight pier | Adjust the waveguide compensation delay line | {{< q "8-44F4" >}} |
| Fixed bright wide ring | Stuck bit in video storage RAM or shift register | {{< q "8-44F5" >}} |
| Missing rectangular block | Raster-scan memory area failure | {{< q "8-44F6" >}} |

{{< pool-quiz >}}
