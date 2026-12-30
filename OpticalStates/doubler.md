# 42V · A blank can repeat every octave and still have structure

[Plan](../RESEARCH_PLAN.md) · [Closest results](doubler-protocol.md) · [Proof](doubler-proof.md) · [Checks](doubler-check.md)

Suppose we can compare a trace with the same drawing stretched to twice its duration. We can repeat this as often as we like. We also have one [lossless phase filter](onefilter.md), the equivalent of a capacitor at the end of a line. How much of the vacuum law can we deduce without assuming the surface formula for the variance?

**The shape of the histogram is forced. The strength at different frequencies still has room to vary.** Assume a stationary centered field with well-behaved second moments. Require both transformations to preserve the distributions for every test, and far-separated readings to become independent. That is enough to make every linear reading Gaussian. The proof uses increasingly fast filters to isolate successive powers of frequency in the phase. Even with only doublings, these can approximate a delay on any chosen band.

![A numerical trap in generating phase changes and an example of a spectrum with a ripple repeating every octave](doubler.png)

On the right, divide the spectral density by frequency. The usual surface cost gives a horizontal line. A ripple that repeats every time frequency doubles can be completely invisible to all comparisons an octave apart. In the example the normalized variance at 1 and 2 is 1.29. Halfway on the log scale it falls to .71. The field remains Gaussian at each point. The left panel shows how ordinary numerical subtraction can lose the small phase we need to see.

If stretching by a factor of three also preserves the law, no repeating ripple survives. That recovers exactly the variance of the harmonic filling up to a constant. We have traded an assumption about the **entire spectrum** for symmetry assumptions on complete distributions. These are strong and have to hold at all scales. A classical noise generator can make the illustrated ripple. The next question is whether such a large ripple can give positive state lengths when we reflect the time boundary.
