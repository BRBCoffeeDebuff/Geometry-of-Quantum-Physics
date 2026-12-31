# The least costly wave for an answer that cannot be wrong

[Proof](halfprice-proof.md) · [Checks](halfprice-check.md) · [Literature and protocol](halfprice-protocol.md)

A receiver reads a dial. Then a sender names a line through its center. The receiver has to pick the correct end. Last time, [half a cosine](halfwave.md) gave an answer without error. Could a different wave do better with less light?

**Yes.** Imagine a disk whose edge is the phase of the dial. Keep the wave at zero along half the edge. Allow it to rise on the other half, fixing its total squared amplitude. Across the inside, find the smoothest possible fill. The least integrated squared slope, in the normalization below, is exactly the minimum cost of a perfect reading.

![The positive arch and a cheaper shape, with certified bounds approaching one another](halfprice.png)

The clipped cosine cost 0.70264. The new minimum is **0.65794233** in mean absolute angular order. That saves about 6.4%. The best wave rises more steeply at the ends. Even a complicated measurement that splits the possible answers into many disjoint windows cannot beat this value.

The result is conditional. In one optical encoding this is the least mean signal photon number, with an external phase standard, no upper cutoff and an ideal receiver. Counting the clock and forgetting the common phase prevents perfect success in the single-pass model. There is no prediction that an individual detector must absorb 0.65794 photons.

This is one place where the time-boundary picture helps. A geometric minimum on the disk answers a question about every allowed measurement. Ordinary quantum theory gives the same answer. The disk represents a phase calculation, with no inference that light physically moves through its interior.
