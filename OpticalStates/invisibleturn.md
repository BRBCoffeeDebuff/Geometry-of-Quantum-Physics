# 55V · Can the readings themselves align the circles?

[Proof](invisibleturn-proof.md) · [Checks](invisibleturn-check.md) · [Literature and protocol](invisibleturn-protocol.md)

Put the wave components in pairs. We know how much power each pair carries. We also have other readings from mixers whose treatment of the two components can be completely different.

Suppose a researcher can move a prepared wave around **some** circle without changing any of these powers. The researcher can try a different circle for each input. Could the agreement be a patchwork with no common rule?

**If this works exactly on a set of nonzero volume, the same quarter-turn works on every input.** Here a circle is the intersection of a plane through zero with the unit sphere. The powers have to be fixed quadratic functions of the real components. A sufficiently connected set of measurements then fixes the shared turn up to reversal, which power alone cannot distinguish.

## Why one agreement spreads

A pair keeping its length on a great circle must rotate one way or the other. With three pairs, there are only four relative choices. If each choice worked only at exceptional points, four such exceptions could never cover a region. For a quadratic reading, a choice that works throughout a set of nonzero volume must work everywhere. [The proof](invisibleturn-proof.md) gives a way to check this with finite precision.

A mixer combining two pairs can tell us whether they must turn alike or oppositely in the chosen coordinates. Link pair one to two and two to three. That settles the relative turn of one and three. If a third link contradicts them, there is no shared rule.

![An unoccupied third arm hides an inconsistent loop. Weak coupling makes the inconsistency harder to see.](invisibleturn.png)

## A prediction and its limit

A chain of two ordinary mixers predicts that a new sum of the first and third pairs will keep its power during the common turn **if it respects the same phase equivalence**. In the simulation that sum stays bright. Reflect one component in the third pair before summing, and the power swings from zero to full. Both new analyzers are possible real machines. We must test which measurements the apparatus actually allows.

The result explains a common phase geometry for **one connected collection of readouts**. It still assumes the pairs and the existence of invisible circles. It does not synchronize clocks or constrain a disconnected laboratory.
