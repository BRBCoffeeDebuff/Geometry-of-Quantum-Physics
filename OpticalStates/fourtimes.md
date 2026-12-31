# 42G · A pair image with six missing entries

[Mathematical proof](fourtimes-proof.md) · [Instrument and controls](fourtimes-check.md) · [Literature and design](fourtimes-protocol.md) · [Index](README.md)

**How complete is a recording of light?** Imagine a lamp sending exactly two photons each time. Tune a ringing chamber to a pitch, choose how fast it leaks, and stop it at a precise time. Repeating this on fresh pairs gives the probability of finding both photons inside. Record that number for every setting in a small continuous range of all three controls.

A surprise comes at three. If the source repeats one pair wave, or mixes any two pair waves, its exact image identifies its whole two-photon state. Even a more complicated mixture cannot imitate it. But there are two different mixtures of **three** pair waves that give exactly the same image at every setting. Their possible quantum states occupy orthogonal spaces. An ideal measurement designed for them could distinguish them perfectly. Even the empty and singly occupied chamber records agree.

Here “three” is the smallest number of pure preparations needed to describe a mixture. Each preparation still sends just two photons. Exact images require ideal precision and infinitely much data. This is an information result, with no assurance that an unknown state can be reconstructed from a practical sample.

## Draw four dots on a clock

Label four times 1, 2, 3, 4. There are six ways to pick a pair. Each pair labels a piece of the two-photon wave, obtained by adding contributions with a common sum of arrival times. The chamber compares pieces that share one endpoint. For example, it can compare 12 with 13. What about 12 with 34?

![Six pairs of four times. Only comparisons of disjoint pairs can differ. Two independent settings expose two orthogonal mixtures.](fourtimes.png)

On the left, zero means that the two sources must agree there. Each question mark has a partner reflected across the diagonal. The three remaining comparisons are 12 with 34, 13 with 24 and 14 with 23. For waves with positive frequencies any genuine hidden difference appears in all three for almost every choice of four times. Each needs one independent direction on either side of the comparison. That is why three matters. A familiar identity about the areas of parallelograms lets us arrange exactly those differences.

On the right, split the light first. Give the left chamber a fixed setting and move the right stop time. The two mixtures respond differently. Tuning both chambers identically restores the cancellation. At the selected unequal settings we predict both counters firing on 0.495% versus 0.0295% of launches, including dark events and inefficiency. These are [simulated predictions](fourtimes-clicks.csv).

## What survives of the holography idea?

A limited record can encode a much richer object. Its completeness depends on **which comparisons** are present and on the allowed source. Two independent chamber scans with settings retained can in principle recover every pair state. One has a precise limit. The time labels describe correlations of a wave, with no inference of extra travel through space or of a physical rule choosing a detector. Conventional quantum optics gives the same answer and supplies the two-photon premise.
