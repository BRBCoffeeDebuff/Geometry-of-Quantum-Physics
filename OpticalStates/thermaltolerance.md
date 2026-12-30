# 47M · When the calibration error is larger than the signal

[Plan](../RESEARCH_PLAN.md) · [Screen](thermaltolerance-protocol.md) · [Proof](thermaltolerance-proof.md) · [Test](thermaltolerance-check.md)

Suppose one receiver, tested in any way we choose, agrees with our thermal model to within one part in a thousand in absolute probability. Is that good enough to predict the best interference of a very large array?

**The best allowed contrast eventually approaches one part in a thousand.** The exact thermal prediction tends to zero much faster. The difference comes from the possibility of a shared preparation mistake. Once in a thousand trials all the receivers might be prepared in a wave so broad that they barely register a shift. No single local probability detects a discrepancy larger than the tolerance.

![Contrast at fixed calibration tolerance and bounds from a single position window](thermaltolerance.png)

The construction permits very high energy on rare starts. A separately verified energy constraint would change the question. The [proof](thermaltolerance-proof.md) also gives the accuracy needed to retain the sharp coefficient of the exact thermal law.

## A simpler measurement

Ask only whether the unmarked wave lies inside a chosen range. Count every reading outside that range, even one that runs off the scale. If the wave barely changes when shifted, very little of it can lie in a fixed interval. Otherwise shifting it repeatedly would pile up too much probability.

In a proposed test with 256 receivers, a measured outside probability at most 0.00370 bounds the contrast for separable states by about **1.26%**. The [collective design](onenote.md) predicts **13.53%**. The green bar uses the proposed range. A narrower range throws away too much data, and a wider one lets the wave shift too far inside before the test notices. Unlike the asymptotic precision theorem, this particular comparison does not require full thermal certification.
