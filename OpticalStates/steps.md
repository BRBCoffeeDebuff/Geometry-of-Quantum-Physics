# 37E · What one pulse can tell us about an energy meter

[How light enters the argument](chain.md) · [Mathematical statement](steps-proof.md) · [Measurement and checks](steps-check.md) · [Literature](steps-protocol.md)

A meter might always get the average right and give perfectly repeatable readings. Would that be enough to know how much energy arrives on one run?

Imagine a meter that keeps even answers and rounds every odd answer up or down by one with equal chances. Afterward it prepares the even level it reported. Reading it again gives the same answer. On every input it gets the mean right. It never reports one.

## Bring back the time drawing

Picture the [smooth sheet bounded by a wave history](../ActionScale/boundary.md). At a small depth below the edge, a high note fades faster than a low note. A filter can reproduce this rule. Prepare repeated pulses, randomizing the phase of each tone independently. Compare the meter's average at the edge with how fast it changes just inside. Also measure how much the readings vary at the edge.

The [calculation](steps-proof.md) combines these three quantities into an error in squared energy. Within the reconstructed optical model, **if that error is exactly zero, the meter must report whole occupation energies on every input**. It can have been designed to display any real value. No assumption that it ignores phase is needed.

For a single tone with mean occupation two in calibrated units, an ideal meter has variance two. The rounding meter has variance 2.49084. A third device that pays a random continuous amount between zero and two for each excitation has variance 2.66667. All three have mean two.

![Four meters have the same mean and different variances. A defect confined to a rare high occupation contributes almost no error on a pulse of mean two.](steps.png)

## What the result costs

The phase-randomized pulse tests every occupation with some probability. That is why exact equality constrains the complete meter, and why tiny imperfections on rarely populated levels are so hard to detect. Sharing just one random phase between equal tones leaves some combinations completely invisible.

The argument uses a calibrated action scale and the [restricted optical reconstruction](mixing.md), or ordinary quantum mechanics. It tests what a meter **reports**. Establishing that the source lost exactly this energy and the detector retained it would need an independent physical balance. It still leaves the source of one lasting result unexplained.
