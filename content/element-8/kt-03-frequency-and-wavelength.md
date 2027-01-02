---
title: "Frequency and Wavelength"
element: 8
subelement: "A"
subelement_title: "RADAR Principles"
key_topic: 3
weight: 3
status: "fact-checked"
summary: "SHF marine radar frequency allocation, S-band weather penetration vs. X-band resolution, and microwave wavelength shortcuts."
questions:
  - "8-3A1"
  - "8-3A2"
  - "8-3A3"
  - "8-3A4"
  - "8-3A5"
  - "8-3A6"
sources:
  - "FCC Commercial Element 8 Question Pool (approved 25 June 2009)"
  - "U.S. Navy NEETS Module 18 — Radar Principles (NAVEDTRA 14190, public domain)"
  - "Original engineering synthesis (public-domain S-band vs. X-band marine radar propagation)"
---

Large ocean-going vessels typically mount two independent marine radars on the mast: a wide **S-band** scanner and a more compact **X-band** scanner. Both operate within the **SHF (Super High Frequency)** microwave spectrum introduced in [RADAR Theory]({{< relref "/element-3/kt-90-radar-theory.md" >}}), yet their wavelengths behave very differently in heavy rain, sea spray, and congested harbor channels.

## Why Marine RADAR Uses SHF Microwave Frequencies

* **Spectrum Band:** Recall the ITU band designations from [Frequency]({{< relref "/element-3/kt-11-frequency.md" >}}): VHF = $30\text{–}300\text{ MHz}$, UHF = $300\text{ MHz–}3\text{ GHz}$, **SHF = $3\text{–}30\text{ GHz}$**, and EHF = $30\text{–}300\text{ GHz}$. Marine navigation radars operate primarily in the **SHF** portion of the radio spectrum {{< q "8-3A1" >}}.
* **Why Microwave Frequencies Are Essential:** Electromagnetic waves reflect efficiently off physical objects only when the target's dimensions are comparable to or larger than the radio wavelength ($\lambda$). At HF or VHF (wavelengths of 2 to 100 meters), waves diffract around small navigation buoys and boat hulls without returning a usable echo. Short microwave wavelengths ($3\text{–}10\text{ cm}$) reflect cleanly off small hulls, pilings, and channel buoys while enabling compact shipboard antennas to focus narrow beams. Accordingly, practical radar operation relies on microwave frequencies because they **produce stronger target echoes** {{< q "8-3A2" >}}.

## S-Band vs. X-Band Marine RADAR

Commercial shipboard radar operates almost universally in two dedicated IEEE microwave bands:

| Band | Official IEEE Frequency Band | Typical Marine Operating Freq | Approximate Wavelength ($\lambda = c/f$) | Key Operational Strength |
| :--- | :---: | :---: | :---: | :--- |
| **S-Band** | **2 – 4 GHz** {{< q "8-3A3" >}} | ~3.05 GHz | **~10 cm** {{< q "8-3A4" >}} | **Less affected by weather conditions** (rain, fog, snow, sea spray) {{< q "8-3A5" >}} |
| **X-Band** | **8 – 12 GHz** {{< q "8-3A6" >}} | ~9.4 GHz | ~3 cm | Sharper bearing resolution for a smaller antenna; triggers 9 GHz SARTs |

### Worked Wavelength Calculation
Using $\lambda = \frac{c}{f}$ with $c = 3 \times 10^8\text{ m/s}$ and $f = 3\text{ GHz} = 3 \times 10^9\text{ Hz}$:
$$\lambda = \frac{3 \times 10^8\text{ m/s}}{3 \times 10^9\text{ Hz}} = 0.1\text{ meters} = \mathbf{10\text{ centimeters}}$$ {{< q "8-3A4" >}}
*(A convenient microwave shortcut is $\lambda_{\text{cm}} = \frac{30}{f_{\text{GHz}}}$: at $3\text{ GHz}$ S-band, $30 / 3 = \mathbf{10\text{ cm}}$; at $9.4\text{ GHz}$ X-band, $30 / 9.4 \approx \mathbf{3.2\text{ cm}}$.)*

### Why S-Band Beats X-Band in Heavy Rain and Storms
Raindrops typically measure a few millimeters across. When a short $3\text{ cm}$ **X-band** wave encounters heavy tropical rain, the droplets scatter and absorb substantial energy (Rayleigh scattering scales steeply as $1/\lambda^4$), masking targets behind bright rain clutter. Because an **S-band** wave ($10\text{ cm}$) is more than three times longer than an X-band wave, it penetrates heavy rain squalls and sea spray with markedly less attenuation and clutter.

Consequently, S-band's primary operational advantage over X-band is being **less affected by weather conditions** {{< q "8-3A5" >}}. *(By contrast, for the same physical antenna length, **X-band** delivers sharper bearing resolution in a lighter scanner and is the band detected by [9 GHz SARTs]({{< relref "/element-1/kt-22-sarts.md" >}})—which is why SOLAS vessels over 3,000 gross tons carry both an X-band and an S-band radar.)*

{{< diagram src="diagrams/e8-kt03/sband-vs-xband-radar.svg" caption="Marine SHF radar bands (8-3A1): S-band (2–4 GHz, ~10 cm at 3 GHz, less affected by weather, 8-3A3–8-3A5) contrasted with X-band (8–12 GHz, ~3 cm, sharper resolution, 8-3A6) and microwave echo strength (8-3A2)." >}}

## Quick Exam Checkpoints

- **Spectrum and Echo Physics:** Marine radar operates primarily in the **SHF** band ($3\text{–}30\text{ GHz}$) {{< q "8-3A1" >}}, where short microwave wavelengths produce **stronger target echoes** off small vessels and buoys {{< q "8-3A2" >}}.
- **S-Band vs. X-Band Frequency Ranges:** **S-band** covers **2–4 GHz** {{< q "8-3A3" >}} (with $3\text{ GHz}$ having a **10 cm** wavelength {{< q "8-3A4" >}}), whereas **X-band** covers **8–12 GHz** {{< q "8-3A6" >}} (~9.4 GHz, ~3 cm). *(For reference: L-band = 1–2 GHz, C-band = 4–8 GHz.)*
- **S-Band Weather Advantage:** S-band's major operational advantage over X-band is being **less affected by weather conditions** (X-band wins bearing resolution, not S-band) {{< q "8-3A5" >}}.

{{< pool-quiz >}}
