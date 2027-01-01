---
title: "Formula Callout Boxes"
element: 1
subelement: "A"
subelement_title: "Core Content Components"
key_topic: 3
weight: 3
status: "fact-checked"
summary: "Demonstrates the formula shortcode with all combinations of optional label and note parameters."
sources:
  - "groldar-nautical-chart formula shortcode (themes/groldar-nautical-chart/layouts/shortcodes/formula.html)"
---

The `formula` shortcode displays centered, high-contrast mathematical or logical relationships using semantic HTML (`<sup>`, `<sub>`, Unicode symbols, or inline markup). Both `label` and `note` are optional.

## Label and Note

{{< formula label="Ohm's Law" note="Where *V* is voltage (volts), *I* is current (amperes), and *R* is resistance (ohms)." >}}
V = I &times; R
{{< /formula >}}

## Label Only

{{< formula label="Power Dissipation" >}}
P = I<sup>2</sup> &times; R = V<sup>2</sup> &frasl; R
{{< /formula >}}

## Note Only

{{< formula note="Capacitive reactance *X*<sub>C</sub> drops as frequency *f* or capacitance *C* increases." >}}
X<sub>C</sub> = 1 &frasl; (2&pi;fC)
{{< /formula >}}

## Expression Only

{{< formula >}}
f = 1 &frasl; T
{{< /formula >}}

## Stacked Fractions & Inline Markup

{{< formula label="Wavelength in Free Space" note="Uses *c* &approx; 3 &times; 10<sup>8</sup> m/s; **note** supports inline *Markdown*." >}}
&lambda; = c &frasl; f &nbsp;&nbsp;(meters)
{{< /formula >}}

## LaTeX Math

Chapters also support inline LaTeX equations such as $X_L = 2\pi f L$ and display blocks rendered to semantic MathML at build time with zero client-side JavaScript:

$$f_r = \frac{1}{2\pi\sqrt{LC}}$$

