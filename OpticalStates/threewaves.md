# 45Z · Three matches that one wave distance cannot explain

[Plan](../RESEARCH_PLAN.md) · [What was known](threewaves-protocol.md) · [Proof](threewaves-proof.md) · [Data and proposed test](threewaves-check.md)

**A useful geometry of pulses fails as a universal geometry of preparations.** Three comparisons suffice to see the problem.

Take a pulse and make two variations. Measure how well each variation matches the original. Then compare them to each other. The clock model of a [light history](clock.md) says to measure the distance between the two traces. The match falls like $e^{-d^2}$, where one common action scale turns the cost of a difference into squared distance. In this model you can work backward from a match to a distance.

Suppose both variations match the original with probability **80%**. How badly can they disagree with each other? The longest distance is twice the distance to the original. Squaring that doubles the exponent twice. Their mutual match must be at least $.8^4$, or **40.96%**.

Now send a single photon down two paths in equal superposition. Place two dimmers on the first path, or two on the second. Each passes one third of the power in its path. Compare the normalized surviving states. Each matches the original 80% of the time. They match one another only **36%** of the time. A drawing with more dimensions will not fix a broken triangle inequality.

One might object that the source can vary from trial to trial. The [proof](threewaves-proof.md) gives the exact upper limit on the **sum** of the first two matches for any common random mixture of such histories. With a third match of .36 it permits at most 1.5492. The two 80% matches still give 1.60. Recording only selected successful trials can change which mixtures are compared. The [test design](threewaves-check.md) prepares the three targets directly and counts every attempt.

![The curve for a balanced input exceeds the wave limit at every intermediate transmission. A single weighted score reaches its largest value near 15 percent power transmission.](threewaves.png)

## What failed

The [reciprocal dimmer](twodimmers.md) already forces this conflict under much weaker assumptions than the full quantum framework. We must give up at least one part of the proposal if we want a single description. The simplest choice supported by familiar physics is to keep the time geometry for coherent wave preparations and allow other preparations to have a different return law.

Ordinary quantum mechanics uses three two-component vectors. In the example they point along $(1,1),(1,3),(3,1)$. Normalize them and square the three dot products. This gives the answers above. A classical beam splitter with a power measurement can also give those same **fractions**. The distinction here is the rule for converting preparation differences to matches. The result rules out using one Gaussian distance rule for every preparation. It establishes neither an extra time direction nor a new law that selects one detector.
