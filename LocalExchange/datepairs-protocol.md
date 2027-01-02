# 64Y · Can a finite superposition test replace the entire spectral calibration?

31 December 2026 UTC · [Source e5c28ea7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e5c28ea7ea9dca115c10a7cfb5ede1bcad65b413) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and exclusions

Take [64X's](guessdate.md) equally likely dates and keep arbitrary positive effects for the joint date and energy record. Drop diagonality, spectral resolution assumptions and any demand that the second output even be a true energy. It is just a number fed to a calibrated phase function. Estimate a pair coherence by randomizing an equal superposition of two dates. Bound the sum of the date-guessing probability and the mean probability in a phase-matched direction. Include an explicit measurement saturating the bound. Inspect which assumptions remain when each detector report is used in both tests.

* [Bagan et al., Lemma 1 Eq. (9) and Theorem 1](https://arxiv.org/pdf/1708.03968#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.120.050402), give the coherence versus distinguishability curve and the sum bound. Treat that curve as prior work. [Carmeli et al., Theorems 3–4](https://arxiv.org/pdf/1812.02985#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.122.130402), characterize noisy mutually unbiased measurements by incompatibility witnesses. [64X's review](guessdate-protocol.md) covers the angular inequality.
* This application asks what one can directly score on *the same apparatus* when the number recorded alongside a date has an arbitrary alphabet and the delayed superpositions are genuine input states. Energy calibration, conversion to angle and the inability of this score to certify a payment all matter. Searches included later variants, finite conjugate bases, measurement error and quantum erasure. Partial access. No novelty assumed.

## Predeclared test

Use the eight orthogonal dates of 64X. Feed a uniform random pair of distinct dates, relative phase among four quadratures. Score against the reported bin center in units of frequency. Use one primary sum of the date success and the normalized phase score. Compare the 64-bin filter and time decoder to independent draws from a complete time analyzer and a complete energy analyzer. Include a deliberately miscalibrated number, a saturating joint device and a hidden input flag. Use 40,000 independent triggers for each preparation family, seed 64025, .02 adverse bias in the sum, reject if the sum exceeds the maximum by .10. Count missed, invalid and extra reports as zero in the score, include their effect in the systematic allowance. Verify the limits by propagating superpositions through explicit finite matrices and by a separate calculation to $10^{-6}$ at the finest resolution.

## Search log

~~~text
site:arxiv.org quantitative wave particle duality guessing probability many paths visibility pairwise coherence distinguishability Bagan Hillery exact bound success probabilities
site:arxiv.org coherence predictability trade off wave particle duality path guessing probability geometric coherence tight d path interference max entropy reference states 2026
site:arxiv.org "measurement uncertainty" "Fourier" mutually unbiased bases joint measurability optimal guessing success tradeoff position momentum joint measurement discrete covariant two marginals
site:arxiv.org Fourier phase feedback quantum eraser "guessing probability" path visibility entropic uncertainty Coles reference mode
site:arxiv.org "root mean square" "noise" Ozawa state dependent accuracy time observables energy measurement calibration three-state method position momentum tomography
site:arxiv.org "guessing probability" interferometry single reference state overlap path clock timing discrimination likelihood coherence phase encoded post-processing 2025
site:arxiv.org "mutually unbiased" "joint measurability" covariant mutually unbiased Fourier conjugate observables finite dimension sharp tradeoff Carmeli Heinosaari Toigo
site:arxiv.org "mutually unbiased bases" "success probability" joint measurement guessing probability optimal conjugate observables Fourier random access code biased n two d measurement
site:arxiv.org wave-particle duality visibility equality ellipse guessing game 2025 2026 "Bagan"
site:arxiv.org "Carmeli" "incompatibility witnesses" quantum state discrimination guessing postmeasurement Fourier conjugate bases 2019
site:arxiv.org time information frequency score pair coherence interferometer delay wave-particle duality device-independent interferometer particle detector fringes test
~~~
