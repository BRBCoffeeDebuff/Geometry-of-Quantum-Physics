# 44K · Which points were allowed to start?

[Plan](../RESEARCH_PLAN.md) · [Screen](region-protocol.md) · [Proof](region-proof.md) · [Test](region-check.md)

Imagine a pointer on a dial. Only the upper half counts as home. Start it somewhere in that half, rotate the dial and ask whether it is still home. Do this once on each fresh trial.

If every starting angle in the upper half is equally likely, a 60° turn loses a third of the pointers. An ideal balanced single-quantum interferometer loses a quarter. Concentrating the starting points toward the middle in proportion to the cosine of their angle from the middle gives exactly that quarter. It also gives the right answer for **every** other turn.

![Return frequency for three preparations and a bound on the share of uniform starts](region.png)

Why does the preparation matter so much? A tiny rotation can move only the pointers near an edge out of the accepted half. Under uniform sampling there are many such pointers. With the cosine weighting the density itself falls to zero at the edges. That changes how fast the losses start.

The [proof](region-proof.md) works for any region preserved in measure by the reversible motion. Measure the return after a half cycle and the loss after one tenth of that turn. The first plus ten times the second bounds the fraction that could have been sampled uniformly. For the ordinary one-unit curve this is at most 24.47%. With arbitrarily precise small steps it falls to zero.

So a simple stationary preparation fails. An ordinary biased dial can still reproduce the curve. It leaves a new question. How much information about the chosen preparation must such a device retain?
