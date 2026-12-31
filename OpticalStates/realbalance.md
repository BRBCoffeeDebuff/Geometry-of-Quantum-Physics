# 56N · How much does a slightly uneven division cost?

[Proof](realbalance-proof.md) · [Checks](realbalance-check.md) · [Literature and protocol](realbalance-protocol.md)

A very bright pulse can tell three identical readers which output got slightly more light. A common threshold can then make just one reader fire almost every time. This is why a [mathematically equal split](fixedthree.md) needs a laboratory check.

There is a short repair. Multiply the three measured intensity fractions, take the cube root and multiply by three. Call this balance factor $r$. It is one for perfect thirds. A relative error of 2% high on one exit and 2% low on another gives $r=0.99986665$. The loss of confidence for *one* extra photon is tiny. An unlimited number of photons could build up a large effect.

**One independent limit on the mean energy can suffice.** If the mean is at most two photons at the input and the count error is 0.01, the guaranteed one-photon weight is at least 93.98% for that imbalance. Perfect balance gives 94%. This requires a calibrated energy scale and a bound that includes rare pulses.

Alternatively switch a random subset of launches to a weak monitor. With a suitable response, how often it stays silent supplies just the information the unequal splitter lost. No need to estimate every photon probability. The [experiment and failure case](realbalance-check.md) explain what the monitor must do at high power.

![A bright pulse reveals unequal ports in a finite menu. Independent continuous losses restore an overlap. Average power or a monitored no-click fraction limits the penalty.](realbalance.png)

## A third option

Deliberately vary the transmission at each exit independently. If the ranges overlap enough, a fraction of the trials have the statistics of an equal splitter followed by three identical noisy readers. Count every trial, even though no one knows which trials behaved that way. This can remove the energy bound. It costs real light and requires a trusted continuous distribution. A small menu with distinguishable settings fails again on bright pulses.

Use the mean limit if independently available. Otherwise the weak monitor gives a bounded measurement in one extra arrangement. Each approach keeps the quantum assumption that a photon is a countable unit. A calibration expressed in photons cannot explain the existence of photons.
