# 42N · The surface can make the right noise power and still fail

[Plan](../RESEARCH_PLAN.md) · [What was known](bulknoise-protocol.md) · [Proof](bulknoise-proof.md) · [Independent checks](bulknoise-check.md)

**A counterexample and a selection rule.** The same geometry allows many random fields. Within one particular way of generating them, requiring positive quantum lengths leaves just the Gaussian.

Draw a receiver's time profile on the boundary. Fill the surface with the smallest possible sum of squared slopes. Now scatter little arrows randomly across it, at the same density per unit of hyperbolic area. Each arrow contributes the slope in its direction. Add their contributions to get a blank reading. Use the same arrows when comparing several drawings on the same blank.

This simple rule passes some strong tests. The variance of every reading is exactly the minimum cost. The whole distribution respects the angle-preserving symmetries of the half-plane. Distant readings become independent in the limit. Yet the readings have more extreme fluctuations than a Gaussian would have. The symmetries and the noise power together still leave room for different statistics.

![Two widths and a violation of the bound on reflected overlaps](bulknoise.png)

## How to see the failure

Take one wide probe and one narrow probe. Square each reading and subtract its mean. The quantum reconstruction in [42M](reflection.md) calculates a length by comparing a test with its mirror image. For two tests the reflected inner product divided by their two lengths must be between minus one and one. This is the same rule that bounds the cosine of an angle.

At unit arrow density, with the width parameters .5 and 8 in the plot, this ratio is **1.053**. The ordinary statistics are perfectly consistent. It is the attempt to turn them into a quantum inner product that fails. With sufficiently narrow tests even an arbitrarily small admixture of this noise fails. That last conclusion uses unlimited resolution. The finite scan misses our weakest example.

The proof extends to uniform independent random contributions with isotropic directions and finite fourth moment on this same surface, coupled **linearly to the local slope**. Within that class, positive reflected lengths force Gaussian contributions. An extra hypothesis about all measurement distributions has been exchanged for strong assumptions about local independence on an auxiliary surface and a rule connecting reflection to quantum theory.

This is a result about one possible boundary construction. We have no evidence of physical arrows or a physical hyperbolic space. The argument leaves interacting bulk models, dependent contributions, other couplings and the origin of the noise scale open. A [single amplitude test](bulknoise-check.md) could distinguish one engineered alternative. It would not establish the interpretation of the surface.
