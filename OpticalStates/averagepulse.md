# 57B · Average the noise, keep the wave

[Proof](averagepulse-proof.md) · [Checks](averagepulse-check.md) · [Literature and protocol](averagepulse-protocol.md)

Combine sixteen independently prepared pulses in phase. Collect the bright output. Then let one sixteenth of its intensity through a second splitter, with the unused input in vacuum. The mean wave is back to its original size.

This is a [known optical purification circuit](averagepulse-protocol.md). Its value here is that it closes a loophole in the [difference-port test](copyblank.md). The input fluctuations may have **any shape**, even just two possible values. For the finite calculation we need their total variance and the mean wave. We assume that every coordinate reaching the counter goes through the mixer.

| At least two marks per gate | Pulse probability |
|---|---:|
| Ideal coherent pulse with 80% efficiency and 0.04 mean background | 20.57% |
| Upper bound for any classical reader of two mixed coordinates, sixteen copies and ideal calibration | 14.71% |
| Same bound allowing the stated calibration errors | 17.19% |

The specified blank event rate is about 0.0779% before uncertainties. Six copies already give a small separation at exact calibration. Choose sixteen for a more forgiving experiment. These are predictions and bounds, with no optical measurements in this study.

![The bound falls as independent pulses are averaged. With shared fluctuations the same wave can exceed it.](averagepulse.png)

**Why it works.** Averaging keeps the mean and reduces the effect of the original randomness. Vacuum introduced at the second splitter restores the reference level of noise. With many copies a detector reading just the resulting classical wave encounters almost the same blurred image as a fixed Gaussian displacement, even if the original pulse had a peculiar shape. The two-count event needs more distinguishing power than that image supplies.

**Where it fails.** A common hidden fluctuation can survive the average. A detector that also receives a record from a discarded output is answering a different question. And the vacuum itself is assumed Gaussian in this description. On the quantum side, the two quadratures are different measurement choices. An ordinary photon counter need not read a simultaneous pair of classical numbers.

The averaging operation is useful for testing a physical interpretation of the geometry. It adds no new prediction to ordinary coherent optics.
