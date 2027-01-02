# 53W · Why counting paths can give squares and still miss a dark port

[Proof](darkseam-proof.md) · [Checks](darkseam-check.md) · [Literature and protocol](darkseam-protocol.md)

Imagine a large network of possible paths through time. At a particular instant, count the ways to reach each point from earlier times and the ways to continue from it. Multiply the two counts to get the weight of complete histories passing through that point.

In a symmetric network, far from both ends, the two lists of relative counts agree. Multiplication then gives a **square**. This appealing explanation is already in the literature. Does it account for the squared amplitudes of quantum physics?

Try a second measurement. Combine two equally bright, in-phase waves so one exit receives their difference. That exit goes dark. The two contributions cancel. If all the detector does is add positive weights for ways of connecting the same two incoming and outgoing coordinates, there is no cancellation.

![Ordinary interference compared with the best fixed positive path sums. The five blue dots already force the worst error.](darkseam.png)

The problem is large enough to measure. Across five preparations, every such positive model misses the difference output by **at least 10.35 percentage points** somewhere. This is true even when we give the model complete freedom to vary the total weight with the input before normalizing. Fix the total and the minimum error rises to 25 points.

One signed subtraction of wave amplitudes explains the dark port immediately. Ordinary wave optics already does it. We should retain the path-counting explanation of a square in its own basis, and abandon its extension to arbitrary measurements by simply adding more positive paths between the same two indices.
