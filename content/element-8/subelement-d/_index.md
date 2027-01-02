---
title: "Subelement D: Display & Control Systems"
element: 8
subelement: "D"
subelement_title: "Display & Control Systems"
weight: 4
status: "fact-checked"
summary: "How raw radar video becomes a calibrated, gyro-stabilized navigation map—connecting CRT and LCD display drives, sweep timing, fixed and variable range markers, digital memory, power supplies, and ARPA."
sources:
  - "2009 FCC Commercial Element 8 Question Pool (updated 6 March 2024; Subelement D: Key Topics 29–38)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190)"
---

Raw video pulses leaving the receiver in [Subelement C]({{< relref "/element-8/subelement-c/_index.md" >}}) contain target echoes, but no spatial map: by themselves, they are voltages rising and falling in time. The **display and control system** transforms those microsecond pulse streams into an accurate, stabilized navigational picture on the bridge—complete with range scales, bearing lines, clutter correlation, and automated collision plotting. Subelement D (**Key Topics 29 through 38**) traces every circuit inside the bridge indicator unit from its switching power supply up to its ARPA processor.

## How the Pieces Connect

Follow how the console assembles video, timing, geometry, and ship-sensor data into one coherent screen:

### 1. Painting the Image — Parallel Drive Paths, Timing, and Display Power (KT 29, KT 30, KT 31, KT 37)
Marine radars span two display generations ([Displays]({{< relref "/element-8/kt-29-displays.md" >}})): classic **10–50 kV CRTs** (using conductive aquadag coatings and electromagnetic deflection) and modern **>200 PPI raster-scan LCDs** driven by clocked address buses. On a CRT indicator, the architecture splits cleanly into two parallel paths ([Video Amplifiers and Sweep Circuits]({{< relref "/element-8/kt-30-video-amplifiers-and-sweep-circuits.md" >}})): the **composite video amplifier** modulates beam brightness at the cathode, while the **sweep generator and amplifier** drive two orthogonal deflection coils to trace the beam outward from center.

Keeping target distances accurate requires both the transmitter modulator and the display sweep to start at the same instant—driven by pulse or square-wave triggers from the **master timing circuit (synchronizer)**, completely independent of the antenna resolver ([Timing Circuits]({{< relref "/element-8/kt-31-timing-circuits.md" >}})). Sustaining all of those circuits inside one console takes a compact **switching display power supply** ([Display System Power Supplies]({{< relref "/element-8/kt-37-display-system-power-supplies.md" >}})) that chops raw DC through an 18 kHz inverter and ferrite transformer to generate +5 V digital logic, ±12 V analog/sweep rails, and a 17 kV voltage-tripler CRT anode supply.

### 2. Putting Calibrated Rulers on the Screen — Range Rings, VRM, Gyro, and EBL (KT 32, KT 33, KT 34)
Seeing an echo only helps a navigator if its range and bearing can be measured accurately:

- **Distance calibration:** A timer-gated LC oscillator and blocking oscillator inject crisp **Fixed Range Markers** onto the screen—spaced according to $f(\text{kHz}) \approx 81 \div \text{NM}$ ([Fixed Range Markers]({{< relref "/element-8/kt-32-fixed-range-markers.md" >}})). A single adjustable dashed **Variable Range Marker (VRM)**—controlled by a front-panel potentiometer and digital shift register—rides on that same video amplifier path and is verified directly against the fixed rings ([Variable Range Markers]({{< relref "/element-8/kt-33-variable-range-markers.md" >}})).
- **Direction and stabilization:** A **heading flasher** marks dead ahead each revolution, while feeding the ship's **gyrocompass** into the display locks the picture into **North-Up (True Bearing)** orientation so targets remain steady instead of smearing across the screen whenever the vessel yaws or turns ([EBL, Azimuth and True Bearing]({{< relref "/element-8/kt-34-ebl-azimuth-and-true-bearing.md" >}})). An **Electronic Bearing Line (EBL)** lets the watch officer read exact target bearings directly off the screen.

### 3. Digitizing the Scan and Automating Collision Avoidance (KT 35, KT 36, KT 38)
Modern consoles convert analog radar sweeps into digital arrays—slicing 360° into **4,096 azimuth segments** stored in periodically refreshed **DRAM** ([Memory Systems]({{< relref "/element-8/kt-35-memory-systems.md" >}})) and sampling above the **Nyquist ($>2\times$) rate** so signal detail is preserved ([Miscellaneous]({{< relref "/element-8/kt-38-miscellaneous.md" >}})). Once digitized, **dual-memory 2-sweep correlation** and **DSP** suppress transient random sea clutter while pulling steady weak targets out of noise. At the top of this stack sits **ARPA / CAS** ([ARPA - CAS]({{< relref "/element-8/kt-36-arpa-cas.md" >}})), which combines radar echoes with **gyro, speed log, and GPS** feeds (triggering a `LOG OUT` alarm if speed input fails, while ignoring non-navigation instruments like an anemometer) to compute target vectors, Closest Point of Approach (**CPA**), and **Trial Maneuver** simulations.

## What to Keep in Mind While Studying

As you move through Key Topics 29–38, keep the display's three inputs distinct: **trigger** starts the range clock (from the synchronizer), **video** paints brightness and range rings (from the receiver and marker generators), and **azimuth** sets beam angle (from the antenna interface in [Subelement E]({{< relref "/element-8/subelement-e/_index.md" >}})). Keeping those three paths separate makes diagnosing visual screen faults in [Subelement F]({{< relref "/element-8/subelement-f/_index.md" >}}) far more systematic.
