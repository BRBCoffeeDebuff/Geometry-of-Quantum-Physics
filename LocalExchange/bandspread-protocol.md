# 76F · Can total readings separate bandwidth from a fluctuating action?

1 January 2027 UTC · [Source 24bdd316](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/24bdd316777ee8159f3d4f2c03f652d4b9bff3b2) · [Plan](../RESEARCH_PLAN.md)

## What remains after the source test

Consider a finite spectral calibration with known positive clock frequencies and arbitrary hidden states at each line. Can two mixed preparations and a measurement of total train energy alone determine whether one physical energy observable is proportional to the clock on the occupied modes? The coefficient is unknown. Assume a common independently conserved energy and a single finite store as in [76E](trainlaw.md). Do not presume commuting operators for energy and clock, a known ladder or a detector resolving individual deposits.

* [Busch, Lahti and Werner, Eq. (40)](https://arxiv.org/pdf/1312.4393#page=13), [RMP](https://doi.org/10.1103/RevModPhys.86.1261), cover the three-state method for quadratic measurement error. [Ozawa, Theorem 3](https://arxiv.org/pdf/1806.03780#page=9), [npj Quantum Information](https://doi.org/10.1038/s41534-018-0113-z), and [75Z](spectralmatch.md) explain the incomplete test on a single coherent input. [76B](tworulers.md) estimates the scale conditional on a law. [76E](trainlaw-protocol.md) supplies the variance comparison for train totals. Squared error, least squares and size weighting are known.
* [Learning from Aggregate Observations, Table 3 and §F.2.1](https://arxiv.org/pdf/2004.06316#page=9), public preprint version, treats learning regression from grouped observations. The issue here is the physical difference between a recorded total and a sum of unobserved energies, and full operator agreement from a restricted ensemble. Search covered aggregate regression, calibration, frequency-weighted energy, shot noise, measurement uncertainty, size bias and subsequent work. Public sources and partial coverage. No priority claim.

## Fixed comparisons

Prepare each incident pulse independently with clock line 1 or 2 equiprobable, then use a second batch with probabilities in proportion to frequency times the initial weights. Keep the within-line preparation unchanged. Compare physical energy equal to clock, arbitrary rescaling, exchanged energies giving the same original histogram, extra half-unit noise at each line with unchanged conditional means, a complex noncommuting energy, an untested multiplicity and a change of preparation within a line. Check exact estimates versus direct matrix residuals to $10^{-9}$. Compare to a fixed total count per line within each train. Use the sign and size of any failed inference to identify the invalid assumption. No fit on the test data beyond the single optimized coefficient.

For the primary simulation use $n=1024$ pulses per train, auxiliary width one, independent trains, incident energies in [0,3] and the same aggregate calibration across batches. Use 8,192 single trains at each mixture for their respective mean, plus 8,192 independent pairs of original trains for the cosine score at inverse energy $1/\sqrt n$, randomized to plus or minus one. Allow .002 absolute bias per statistic, family risk .001 for one test and 20,000 repetitions (seed 76006). Compare the three-statistic lower bound on the squared error to zero. Retain failures and challenge the independence, energy closure and hidden preparation assumptions.

## Search log

~~~text
aggregate data estimation linear regression ecological inference group sums known predictors residual variance identification individual independent outcomes learning from label proportions
site:arxiv.org learning from aggregate observations linear regression aggregate labels bag averages individual square loss identifiability
site:arxiv.org error quantum measurement two-state method three state Ozawa soundness mixed state full rank reconstructed mean squared noise
site:arxiv.org quantum calibration arbitrary energy meter spectral response mean square Ozawa information complete thermal mixed input weight tilted distribution
site:arxiv.org frequency weighted spectral photon energy per photon spectral filter average ratio calibration photoelectric constant spread excess noise
site:arxiv.org Einstein radiation energy fluctuation photoelectric Planck h calorimeter radiation shot noise thermal classical fluctuation relation spectral weighting bolometer
site:arxiv.org regression aggregate response sums determination squared error distribution random bags known sum learning aggregate data 2026
site:arxiv.org mixed "noise operator" measurement calibration unbiased estimator zero mixed state error RMS Ozawa Busch Lahti Werner three-state spectral measurement variance first second moment
site:arxiv.org measurement of photon energy per frequency proportional amount photon Einstein deviation ensemble weighted calibration shot noise correlations two colors 2026
site:arxiv.org "size-biased" distribution covariance moment of two random variables weighted sampling distribution size bias
site:arxiv.org stochastic energy spectrum frequency weighted filter first two moments second order moment measures POVM quantum sharpness calibration
~~~
