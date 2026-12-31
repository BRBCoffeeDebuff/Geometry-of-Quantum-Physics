# 57Z · Can four meters see all the noise?

[Proof](noiseshape-proof.md) · [Checks](noiseshape-check.md) · [Literature and protocol](noiseshape-protocol.md)

**Suppose four meters always give two high readings and two low ones. Every possible pair of high readings turns up equally often. What happens if we change the mixer?**

Here are two devices that agree on every one of those records. The first sends a wave pointing at random along one of six directions on a globe. The second combines a steady background with two count signals from a filled pair of modes. Their four-meter readings are about 0.789 and 0.211 in both cases. Total two, every time.

Turn the mixer so it reads along one of the original axes. Now the first device sometimes gives zero and sometimes two. The second gives exactly one. Watching the original four meters for longer could never have revealed the difference.

![A complete four-port histogram matches, a held-out axis separates it, and a second setting or fifth port resolves the moment ambiguity](noiseshape.png)

## A finite way to check a whole globe

There are two occupied modes and at least two empty ones. Each possible superposition of the occupied pair is a point on a globe. Antipodes stand for orthogonal modes. The globe describes amplitudes and relative phase. It need not be a physical sphere.

[57Y](unsteady.md) asked for a noise ceiling everywhere on that globe. Fortunately, under the same exact apparatus assumptions, three readings of variance along mutually perpendicular globe axes already give a ceiling. **Add those variances. No other direction can have a larger variance than that sum.** Three more settings halfway between axes give the whole shape and its exact maximum. The recipe is familiar in [polarization optics](noiseshape-protocol.md). Here it follows without assuming quantum spin operators or discrete counts.

For the means alone, just use the first three settings. For predictions about the fluctuations of arbitrary mixtures with blanks, more information is needed. Either of these arrangements suffices.

* With four outputs, measure joint readings twice, changing the shape of a tetrahedron of analyzer directions between runs.
* With five outputs, use a single arrangement with one detector at each pole and three evenly spaced around the equator.

In each case repeat the preparation to measure averages and correlations. The extra blank must be an accessible physical mode. Splitting a previously recorded number in software cannot implement the measurement.

## What we gain

A whole family of first and second moments follows from finitely many numbers. That is useful when testing a device. It does not explain the values of those numbers. Even perfect knowledge of every variance and covariance still allows different histograms. The critical premise is that the readings on fixed outputs keep their joint distribution whenever only the other outputs change. A finite test can challenge that premise without ever verifying all possible settings.
