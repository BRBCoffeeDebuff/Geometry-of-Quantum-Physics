# Can a detector borrow energy?

[Plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Research record](README.md#research-record) · [Previous guide](what-the-mark-keeps.md)

**Yes. Checking the detector after one pulse may tell you nothing about the loan. Watching the total over a train can expose it.**

Imagine each incoming pulse carries two energy units. The meter can draw on one extra unit held inside the apparatus. After a pulse that spare unit has exactly its original chance of being present. Did every meter reading have to be two?

![A two-unit pulse sometimes leaves one or three in the local meter. A change of temperature reveals the exchange.](samebath.png)

In this [two-level example](samebath.md) the three possible readings are equally likely. The spare unit is present in a third of the incoming preparations. When present, it goes to the meter together with both incoming units. When absent, half the time the detector keeps one unit in reserve for the future. All the energy is accounted for. The local state of the auxiliary is restored. The correlation with the meter has changed.

## The simplest useful result

Reuse the same finite store without external work or leakage. Over any number of pulses it can change the total by at most its energy range. If variations in individual deposits were uncorrelated, their variances would add, eventually exceeding this allowance. Thus **stationary, uncorrelated deposits from identical sharp inputs have to equal the incoming amount** under these assumptions.

![A store returns a loan after eight pulses. Fresh stores permit the total variance to keep growing](borrowed.png)

In the [worked example](borrowed.md), the first seven separations can have zero covariance. The eighth must reveal a negative one if all seven do. This is a precise, attainable limit for that energy range and variance. A fresh reservoir or a powered detector changes the accounting. The test is classical as well as quantum.

## What if the pulse itself varies?

Use independently prepared pulses. If the unmeasured store has energy width $W$ and the measured train total is $R_n$, the incoming single-pulse standard deviation lies within $W/\sqrt n$ of $\operatorname{sd}(R_n)/\sqrt n$. The short [source test](trainlaw.md) includes the statistical price of reading totals. An attempted reconstruction of the full distribution from exponential averages can fail in practice because rare trains dominate the estimate.

Then ask whether the variation is just the spread of frequencies. For two known tones, [change their proportions](bandspread.md) and compare the energy spread and means. A squared distance tests every possible slope relating energy to angular frequency. This needs a trustworthy preparation. With different hidden states in the two mixtures, we reproduced **both complete energy histograms** while assigning incorrect energies. Keeping a launch log could give more information.

## What the timing experiments tell us

* [A clock limit](phasedates.md) extends the [earlier discrete experiment](datepairs.md) to overlapping pulses, losses and continuous date windows. If 96% of the marked intensity agrees in phase after the energy correction, a reader can identify at most 28.46% of eight equiprobable dates among the marks.
* [Two possible scales](tworulers.md) can both fit a grid if their phases differ by full turns. Times throughout an interval break the exact ambiguity for positive measured energy. The independent energy reference sets the units.

## End-to-end assessment

A geometric argument earned its place here. If consecutive variations are uncorrelated they point in perpendicular directions in the space of random variables. Their squared lengths add. That picture makes the finite-store obstruction easy to see. It has the same content as the usual variance formula.

We still have to explain the source preparation, the relation between physical energy and the time generator, the selection of an individual record and the fate of the unused energy. Nothing in the proof selects a universal numerical unit of action. A holographic boundary description would have to account for the same exchange with any hidden store. No physical experiment has been run and no prediction has distinguished the model from ordinary quantum theory.

**Next comparison.** Keep the randomized tone sequence for each train. Compare its total frequency with the measured total energy, allowing a fixed uncertainty for the internal store. Test whether a single preparation can remove the hidden change that defeated the two-mixture comparison.
