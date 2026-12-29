# 42O · A bounded test for very rare jumps

[Plan](../RESEARCH_PLAN.md) · [Prior work](raretails-protocol.md) · [Mathematical proof](raretails-proof.md) · [Numerical checks](raretails-check.md)

**The Gaussian selection rule survives with only a finite noise power.** We can drop the extra assumption about how rare the largest fluctuations are.

Imagine two ways to listen for the same vibration. One gives positive weight to the whole interval. The other adds the two sides and subtracts the middle. It ignores a constant signal and a steady slope. In the surface model that cancellation makes the second probe barely detectable a long way from its own window.

[The previous test](bulknoise.md) squared the readings. A rare, extremely large jump could make the average of a product of squares infinite. Instead take the cosine of each reading and subtract its mean. This quantity stays bounded. The new test asks how strongly those two results can be related to their mirror images.

![Wide positive probe and narrow probe with two positive lobes. For random jumps their normalized reflected overlap exceeds one, while the matching Gaussian control stays below one.](raretails.png)

In a positive inner product the comparison between two vectors cannot exceed the product of their lengths. A single random jump near the narrow probe can still influence the distant wide one. The influence is much too large compared with the tiny reflected length of the narrow test. Our first heavy-tailed example already gives a ratio of **14.54** where the limit is one. Ordinary probabilities of those readings make sense. They cannot provide the proposed quantum lengths.

The [proof](raretails-proof.md) covers any nonzero jump contribution under the same surface rule, including a large independent Gaussian background. It requires access to arbitrarily narrow tests in principle. It assumes independent contributions in separate patches, uniform statistics in hyperbolic area, isotropic directions and a linear response to the harmonic slope. A different law relating parts of the surface might evade it.

A [simpler test of the noise shape](raretails-check.md) uses only one local reading per launch. Its prediction distinguishes the example from a Gaussian. Neither result measures a new property of real light. The positive model leads back to the conventional free current and still needs a measured action scale.
