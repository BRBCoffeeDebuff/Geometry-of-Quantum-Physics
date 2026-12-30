# 42U · Can one passive filter single out the Gaussian law?

[Plan](../RESEARCH_PLAN.md) · [Prior results](onefilter-protocol.md) · [Proof](onefilter-proof.md) · [Numerical tests](onefilter-check.md)

**Yes under two demanding conditions.** The blank looks the same when we stretch time, and widely separated readings become independent. Take its variance from the minimum cost of filling the time boundary. If one simple lossless phase filter leaves the *distribution* of every linear reading unchanged, all those readings must be jointly Gaussian.

Imagine a wave reflecting off a capacitor at the end of a wire. Fast oscillations turn by a different angle from slow ones. No power need be lost. Listen to the blank through the same receiver with and without this reflection. It is easy to preserve the noise power. It is much harder to preserve the whole histogram for every shape of receiver.

![One phase filter redistributes the test in time while preserving power. Only the non-Gaussian candidates in the plot change their mean cosine.](onefilter.png)

## How can one device be enough?

1. Stretch the time unit. The same device now tests a different range of frequencies. Compare the effect of two almost identical stretches. By combining these comparisons one can arrange essentially arbitrary phase shifts across a finite band.
2. Delay one band very far relative to another. Their joint statistics must stay unchanged by step one. They also have to become independent at large delay. Thus the two bands were independent to begin with.
3. Compare two copies of one test at different times on the **same field**. Sweep the relative phase. Independent frequency bands let us average the logarithm of the characteristic function one band at a time. The relative delay disappears from this average. At a large delay, independence gives the sum of two separate answers. At zero delay the two amplitudes simply add as arrows. This forces a quadratic law. Its exponential is the Gaussian characteristic function.

The idea is that the blank forgets two kinds of information, the phases introduced by a passive device and correlations between remote times. Both have physical content. The [proof](onefilter-proof.md) uses all test shapes, a continuous range of scale changes and arbitrarily long delays. A single experiment cannot verify those hypotheses.

## What did we learn about the surface?

In [42M](reflection.md) we assumed any two drawings with the same minimum cost have the same probability law. Here we obtain that conclusion from a physical symmetry candidate and scale invariance once the variance is fixed. This gives a way of challenging the symmetry. For the [paired drawing](chords.md) with the same covariance, the filter changes a bounded average even though every variance stays fixed. With an added vacuum input one example changes from .42134 to .41263. Ordinary optics with a random drive predicts exactly that change.

For two independently prepared blanks a balanced mixer gives a much shorter proof of Gaussianity. This argument works with **one** blank and a phase response. It replaces the assumption of an independent copy with exact invariances and a distant-time limit. It supplies no numerical action unit and no rule picking one permanent detector record. The simplest calculation of what a known vacuum does in a passive device remains the conventional one.
