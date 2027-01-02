---
title: "Subelement I: Power Sources"
element: 3
subelement: "I"
subelement_title: "Power Sources"
weight: 9
status: "fact-checked"
summary: "How chemical storage batteries and rotating DC/AC machines deliver reliable primary and emergency power to commercial radio stations under heavy transmit loads."
sources:
  - "2009 FCC Commercial Element 3 Question Pool (Subelement I: Key Topics 60–62)"
  - "U.S. Navy NEETS Module 1 — Introduction to Matter, Energy, and Direct Current (NAVEDTRA 14173)"
  - "U.S. Navy NEETS Module 5 — Introduction to Generators and Motors (NAVEDTRA 14177)"
---

Even the sharpest receiver and cleanest transmitter go silent the moment their power bus collapses. On ships at sea, aircraft in flight, and remote mountaintop repeaters, commercial communications gear depends on two primary energy backbones: **chemical battery banks** that carry the load when shore or engine power disappears, and **rotating motors and generators** that convert mechanical work into electrical power (and back again). Subelement I (**Key Topics 60 through 62**) connects battery chemistry, circuit modeling, and rotating-machine physics into one practical reliability picture.

## From Stored Chemistry to Rotating Power

These three Key Topics trace a commercial station's electrical backbone from keeping standby energy ready, to budgeting it quantitatively under real transmit loads, to generating it mechanically:

### 1. Battery Chemistry, Safety, and Reserve Readiness (KT 60)
Different battery chemistries bring different nominal cell voltages, maintenance habits, and hazards. In [Batteries-1]({{< relref "/element-3/kt-60-batteries-1.md" >}}), comparing **lead-acid** and **nickel-cadmium (NiCad)** cells explains why series cell counts differ, why **series trickle-charge resistors** keep standby banks topped up without overcharging, and why venting explosive **hydrogen gas** during charging is a critical marine and battery-room hazard. Sizing a reserve battery bank properly is what guarantees a shipboard GMDSS console stays alive for hours after the main generators flood or trip offline.

### 2. Modeling Real Batteries Under Load (KT 61)
A battery datasheet voltage only tells you what sits on the terminals at rest. [Batteries-2]({{< relref "/element-3/kt-61-batteries-2.md" >}}) connects battery maintenance back to [Subelement B]({{< relref "/element-3/subelement-b/_index.md" >}})'s circuit math in two practical ways: **watt-hour energy budgeting** predicts how long a bank can sustain combined receive and transmit duty cycles, while modeling the battery as an ideal EMF behind an **internal series resistance** explains *why* terminal voltage sags whenever a high-current transmitter keys down—and how measuring loaded versus unloaded voltage exposes an aging cell before it fails in an emergency.

### 3. Rotating Electrical Machines — Motors and Generators (KT 62)
To recharge battery banks, drive radar antenna pedestals, and supply vessel AC buses, technicians also encounter DC motors and AC alternators covered in [Motors & Generators]({{< relref "/element-3/kt-62-motors-generators.md" >}}). The same electromagnetic laws from Subelement A govern both: in DC motors, the way field and armature windings are connected determines speed stability—explaining why an unloaded **series DC motor** loses counter-EMF restraint and accelerates to dangerous runaway speed, whereas a **shunt motor** remains self-regulating. In AC generators, adjusting DC field current governs output voltage, percent voltage regulation quantifies stiffness under changing load, and mechanical **horsepower** converts directly into electrical power and line current.

## Power-Bus Reliability in Practice

Every calculation in Key Topics 60–62 maps straight to a real station failure mode: voltage sag across rising internal resistance mimics a failing radio supply, an unvented battery locker creates an explosion hazard, and poor generator voltage regulation stresses every regulator downstream. Keeping the primary and backup power bus healthy protects every RF and audio stage introduced in Subelements C through H.
