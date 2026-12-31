# 44M · Can a completely different shape be just as economical?

[Plan](../RESEARCH_PLAN.md) · [Screen](lean-protocol.md) · [Proof](lean-proof.md) · [Checks](lean-check.md)

Take all classical ways of reproducing the full table of qubit probabilities, with uniformly chosen input direction and a later independent analyzer. The [previous argument](bias.md) puts the least information in the record at about 1.279 bits on a sphere. Is the hemisphere only one convenient way to reach that value?

Under those assumptions, every record at the minimum gives a direction. To find it, average all the directions of questions for which the receiver answers yes, weighted by the chance of yes. Normalize that average. Except on sets of probability zero the receiver simply accepts the hemisphere facing this direction. Given the record, the original preparation lies in the same hemisphere with a density proportional to the cosine of its angle from the pole.

The [proof](lean-proof.md) starts with arbitrary records and probabilistic receivers. It recovers the direction from what the receiver does. The record may include additional symbols. At the minimum, these reveal no more about the input once the direction is known.

![The average and worst effects of adding an unused flag to a record](lean.png)

## An experiment in thought

Give the receiver one extra clue about which side of a line the input was on. The receiver ignores it. Every measured qubit probability stays fixed. A weak clue on every trial changes the record slightly. A strong clue, rarely given, changes a few records a lot. Both can cost very little on average.

This is why the stability result concerns an average. It also shows why we cannot infer from the observed probabilities that a real device is using the least-information implementation. The table is an input to the theorem.
