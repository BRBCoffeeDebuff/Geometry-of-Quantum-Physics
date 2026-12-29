# 40A · How often can a detector signal and leave the line empty?

[Previous pulse](retune.md) · [Screen and comparison](budgetline-protocol.md) · [Proof](budgetline-proof.md) · [Frequency cost](budgetline-cost.md) · [Checks and test](budgetline-check.md)

**Allow at most one false signal per 10,000 empty launches. Send the same photon as before. An idealized apparatus using only the pulse interval can give a signal and an empty outgoing line on about 21 of 100 photon launches.** Every missed launch counts against it. A proof bounds the best joint probability from above by 21.51%. A specific pair of sampling waves gives 21.37% in the quantum calculation with finite frequency cost. No physical experiment has been performed.

## What changed?

Imagine drawing an equalizer for a pulse. In ordinary time it is hard to see which frequencies the background will hide. Draw the interval on a new axis given by the logarithm of elapsed time divided by remaining time. In this coordinate the noise weights have a simple exponential ratio. The best design has to listen both for parts of the photon that are strong and for parts where a blank is unusually quiet.

The [earlier design](retune.md) listened mostly near one frequency on the new axis. A better one combines a broad range, weighting each contribution according to how much of the photon it carries and how costly it is in false signals. Use two real wave components to perform the measurement. The most direct mathematical filter has infinite frequency cost. Smoothing it removes that divergence.

![Joint success for the earlier and revised wave shapes at one common blank budget, then across smaller budgets](budgetline.png)

|Model at the same blank budget|Joint successes per 100 photon launches|Combined frequency cost|
|---|---:|---:|
|Previous Gaussian carrier|7.86|12.73|
|Revised shape at matched cost|20.41|12.73|
|Smooth filter with exponent 1/2|20.79|13.54|
|Smooth filter with exponent 3/4|21.37|19.68|
|Mathematical filter before smoothing|21.47|Infinite|

The cost here uses the frequency moments of the wave components in inverse pulse durations. It excludes preparation, implementing the conditional operation, making a record and restoring the apparatus. The matched comparison was added to check a possible confounding factor. The [data](budgetline-data.csv) and [matched comparison](budgetline-same.csv) distinguish these outcomes.

For example, at exponent 1/2 the meter signals on 20.795% of photon launches. Of **those signals**, about 0.0483% leave any light. The 20.785% joint probability uses **all launches**. A downstream counter with losses can miss leftover light. The [proposed test](budgetline-check.md) includes that uncertainty.

## What can we explain?

The time geometry helps design a nearly optimal measurement and explains why increasing its selectivity makes success scarce. The best joint probability eventually tends to zero as false signals are suppressed. We can prove its leading law even when allowing arbitrary operations confined to this interval. The law depends on the chosen pulse. It is a poor numerical shortcut at the ordinary blank rates in this table.

The physical picture still starts with a photon and a particular vacuum. It assumes a measurement that recognizes exactly one excitation of a selected oscillator and sends it to the ground state. The calculation cannot establish where a detector stores the energy, why the action comes in a common unit, or why one particular outcome is recorded. A useful geometry for sampling light has survived. A complete theory of quantum physics has yet to follow from it.
