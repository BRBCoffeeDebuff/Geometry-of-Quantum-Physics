# 40Y · When does the shortest charged drive deliver one?

[The grid problem](chargeplane.md) · [Prior results](chargecost-protocol.md) · [Proof](chargecost-proof.md) · [Reproduction and proposed test](chargecost-check.md)

Imagine three identical ladders. Every seat below a line is occupied and every seat above it is empty. One ladder is the source. The others lead to the two counters. A change of one step costs one unit of energy. A person moving from the top filled seat to the first empty seat leaves one vacancy behind.

Ask for **one transfer on average**. Half blanks and half doubles would satisfy that request. But a double costs at least three steps. There is only one top seat in the source, so the second person must start lower. Half blanks and half doubles cost at least one and a half steps on average. A single transfer every time costs just one.

**At the minimum energy, the average becomes a certainty.** Each trial has one source vacancy and one particle at one receiver. The amplitudes of the two possible transfers can rotate freely. The waves carrying the signal now move charge between ladders. They are different from the neutral ripples constrained in [40X](chargeplane.md).

![The energy cost of a double, a pair of drives with identical mean costs and different records, and the probability of leaving the two desired states near minimum cost.](chargecost.png)

## Where the time geometry enters

Draw the changing three-channel mixer around a circle, once per cycle. Its mean squared speed along this circle gives the energy delivered to the filled ladders, with a known conversion factor. One uniform turn forward in a chosen receiver direction and one backward at the source do the least work for the specified transfer. Turn the receiver direction toward the left with amplitude $\sqrt{.7}$ and toward the right with amplitude $\sqrt{.3}$. The ideal left and right rates are 70% and 30%. The minimization leaves that direction free.

A related geometry fills the circle with a smooth sheet. The two measures are different. One sums how much the mixer changes along the clock. The other measures stretching over the whole disk. In the middle graph two drives have the same stretching, the same mean charge and the same mean energy. One gives a single transfer with certainty. The other gives zero, one or two with probabilities 25%, 50% and 25%. The difference is visible if an instrument counts particles individually.

## What has actually been explained?

In this ideal model we can combine a continuous choice of destination with a forced single transfer at the optimum. A measured excess energy of 1% above that optimum at exact mean one allows at most 2% outside the desired pair of states. That conclusion uses no knowledge of the destination of an individual transfer.

The ordinary explanation using the cost of two vacancies is shorter. The geometric one helps design the drive. Both require a filled fermion ladder, the exclusion rule, a single source direction, the quantum energy spacing and an instrument. The source supplies a particle. The drive supplies the work. The energy above the reference is shared with the vacancy. No detector has thereby been shown to gain one full unit of action. A second independent source can destroy the certainty even at the same minimum. We still need a reason to set the mean to one and to minimize that cost.
