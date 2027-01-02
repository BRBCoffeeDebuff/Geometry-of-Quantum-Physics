# Can we record a light pulse before choosing what to cancel?

[Research plan](../RESEARCH_PLAN.md) · [One pulse, start to finish](../ONE_PULSE.md) · [Previous guide](what-the-sheet-knows.md) · [Reproduction](#reproduction)

**A wave can keep both routes available for interference. A classical surface that writes down a future detector answer faces a harder task.** We can draw a simple classical rule that reproduces the chances of darkness for every reference beam. Its geometry has a sharp edge missing from ordinary smooth waves.

## One wave, two possible readings

Begin with the [minimum surface for a wave history](../ActionScale/boundary.md). Time runs along the edge. The depth of the surface describes smoothing. In the specified traveling-wave problem, minimizing the sum of squared slopes recovers a measure of action. Apply this to the difference of two pulses and it tells us how far apart they are. This says nothing about a photon taking a shortcut in spacetime.

For a fixed pulse shape only its amplitude changes. In conventional units one unit of squared amplitude means a mean of one photon. A coherent pulse and vacuum at that separation have overlap $e^{-1/2}$, about 0.607. This comparison already uses a quantum calibration of the action scale.

Choose a reference after the pulse has reached a proposed recording surface. Either leave the pulse alone or subtract a matching wave. In one case a click favors the pulse. In the other, a click favors the blank.

| At 80% efficiency with one background click per 500 gates | Blank input | Unit pulse |
|---|---:|---:|
| Leave alone | 0.20% | 55.16% |
| Subtract a unit wave | 55.16% | 0.20% |

These numbers are predictions. The conventional derivation takes one line. For incoming amplitude $a$ and reference $b$, the residual has intensity $|a-b|^2$. A Poisson receiver gives a quiet probability $0.998\exp(-0.8|a-b|^2)$. Coherent quantum counting gives the same answer.

Suppose the surface keeps a classical record and a later reader sees only that record and the chosen setting. Suppose also that writing the record cannot separate the preparations any more than their wave angle allows. [Four rates](twonulls.md) now contradict those assumptions together. A common record can overlap by at most **0.513**. The assumed lower limit is **0.607**. Each experiment separately permits an overlap of **0.702**. The extra demand comes from asking one record to serve both.

![Maximum record overlap for one or both cancellations](twonulls.png)

## A picture that works for every setting

Forget the distance restriction. Draw a random left end and a random right end around the incoming amplitude. Save only those ends. A dial inside the interval means silence.

~~~text
                stored                         stored
                   |──────────────────────────────|
         click               quiet                         click
                                ↑
                      chosen reference
~~~

Make the chance that an end reaches a distance $s$ equal to $\exp(-\eta s^2)$ for efficiency $\eta$. This reproduces the full ideal curve. Sharing one radius between both ends gives away the input exactly. Drawing independent radii conceals it much better.

[The ideal calculation](nearzeros.md) shows that even the best such classical record, of any form, loses overlap at least as fast to leading order as $(\eta/2)h^2\log(1/|h|)$ for a small amplitude change $h$. Independent endpoints attain that coefficient. Ordinary wave overlap loses only about $h^2/2$. Scaling the smooth distance by any fixed factor cannot close this gap at every scale.

[Occasional false clicks](softinterval.md) can round off the sharp edge if their origin is left open. A classical interval can sometimes fail to cover even its own starting value. The lowest leading cost then grows only logarithmically as the background falls. If an independent circuit adds every false click after the record is made, the earlier task remains as hard as before.

## What we learned by dropping assumptions

| Comparison | What it taught us |
|---|---|
| [Three count bins](allthresholds.md) and [very bright pulses](brightlimit.md) | One common display can cost more than any individual question about it. Rare misses make exact bright-pulse bounds hard to check. |
| [Two equal pulses](copyblank.md) and [sixteen independent pulses](averagepulse.md) | Cancellation exposes independent extra noise. Averaging suppresses it. Shared noise evades both arguments. |
| [One attenuator](oneattenuator.md) and [any number of coordinates](movecost.md) | A simple count test remains if a splitter adds fresh Gaussian noise and all informative coordinates obey a calibrated distance budget. |
| [Two cancellation choices](twonulls.md), [all choices](nearzeros.md) and [background](softinterval.md) | The final comparison dispenses with the splitter and a model of the sheet noise. It still asks for a classical record fixed before the question. |

**Correction preserved.** An early estimate of 14.17% for eight copies missed one of the two tails in a curvature bound. The corrected upper bound is 17.63% under ideal calibration and 20.46% with allowances. That last comparison is inconclusive. At sixteen copies the corrected values are 14.71% and 17.19% against a nominal conventional 20.57%. [Calculation and controls](averagepulse-check.md).

## Where the end-to-end explanation stands

The time surface helps describe wave differences. A holographic boundary can retain the complex wave and let it interfere with a reference chosen later. This remains a viable description. A recording that has already reduced the pulse to classical instructions with the same smooth distance has failed the ideal test. A precise classical amplitude plus a separate counting law remains possible.

For this limited experiment the interval uses two stored numbers, a distribution for each and a rule for reading the dial. The conventional calculation uses a wave difference and the count law. Both require an efficiency and a background calibration. The interval makes no extra prediction here and does not simplify the conventional calculation. Its value is to show exactly what information an earlier classical record would require. Neither the drawing nor the time minimum derives a fixed action step, an irreversible registration or the full set of quantum measurements.

The next comparison asks whether the [known hemisphere construction](bias.md) for two paths also achieves the best possible overlap for every pair of preparations. Start by comparing the best discrimination of two preparations at unequal odds with that of the two hemisphere densities. A match for binary decisions would still leave multi-output analyzers to test.

## Reproduction

This guide joins Notes 56Y–57G from the local research branch, beginning at `f33869ee0395eac569f99fe59a2bc67b006b736f` and ending at `95c23bc75a368c15c8027b6628ab79f99a3a16cc`. Each reader page links its source screen, decision rules, proof, code, seeds, tolerances and tables. No laboratory data were collected. The individual test designs are alternatives. If more than one is tested, fix a family error budget before choosing comparisons.

Run in the [pinned environment](README.md#replay) from the repository root.

~~~sh
python3 -B OpticalStates/verify_commonrecord.py
~~~

The verifier copies the code to a disposable directory and compares the tables and figures byte for byte. It leaves the baseline tables untouched.
