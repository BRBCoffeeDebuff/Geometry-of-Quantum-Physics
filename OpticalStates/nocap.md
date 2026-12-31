# 48X · No upper limit on how bright the source can be

[Earlier stability test](viscost.md) · [Protocol](nocap-protocol.md) · [Proof](nocap-proof.md) · [Checks](nocap-check.md)

We want to know how often exactly one photon enters an interferometer. One exit is hidden. Perhaps a source sometimes sends a very bright flash. How can the calculation cover every possible brightness?

Give one score to each possible reading from zero to twelve. Give zero to **thirteen or more**, and keep those launches in the denominator. Alternate between three splitter settings and two phase signs according to a fixed recipe. On average, the score estimates the single-photon probability with **less than 2.01 percentage points of systematic approximation error** under the ideal response model. It works even if the total input energy has no known bound.

A bright pulse still matters. The advantage is that each photon now has a minimum chance of reaching the counter. At high enough brightness the chance of scoring anything goes to zero. We can bound it for every brightness beyond the range checked directly.

![A nominally better six-setting fit fails at 68 photons. The three-setting estimator keeps every launch.](nocap.png)

**An instructive failure.** Fitting through 42 photons made a six-setting design look better. In a smooth eight-slot wave containing 68 photons it wrongly estimates about 7.46% singles. The true rate is zero. Checking just a few more occupation numbers after fitting would have missed the peak.

The successful design is still demanding. It needs a counter that distinguishes twelve from overflow, a well calibrated response even on bright pulses and many repeat runs. If the counter reports twelve for every larger number, the bound fails.

The [mathematical result](nocap-proof.md) also explains how, in principle, any desired approximation accuracy is possible with a finite design chosen for that accuracy. No fixed finite set of positive visibilities gives exact recovery for arbitrary inputs. This is a way to check whether single photons were supplied. It does not explain why a photon should exist.
