# 42T · What power does a finite band cost and is there a correlation signature?

29 December 2026 UTC · [Source 08555b9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/08555b96f7002fa94a10dddc9e7c8a95b44cebb0) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Work at $a>0$, one vacuum contribution $s=1$ and $\kappa=1$ as in [42S](noisefloor-proof.md). Keep frequency in Hz distinct from angular frequency. Determine the least average power of a stationary one-way channel matching all quadrature laws in a finite band. Look beyond power at two different harmonics in a periodic experiment.

* [Golubev and Pekola, Eq. (2)](https://arxiv.org/pdf/1502.07221#page=1) and the [42Q transport sources](heatports-protocol.md) give the familiar power formula. [Counting statistics of ultra-broadband microwave photons, Phys. Rev. Research 6, 043238 (2024), Eqs. (1)–(3)](https://arxiv.org/pdf/2404.07868#page=2) specify normalized frequency modes and their mixtures. Its Fig. 10 shows a calibration hazard for fourth cumulants. The identity between the two quadrature variances and mean occupation is standard.
* [Scientific Reports 3, 2869 (2013), Eq. (2)](https://arxiv.org/pdf/1302.6509#page=3) treats the fourth cumulant accessible through two frequency bands. The [subsequent microwave experiment, Eq. (1) and Fig. 2](https://arxiv.org/pdf/1403.5578#page=2) concerns an externally driven junction with a frequency sum resonance. [Phys. Rev. B 95, 060301(R) (2017), Eq. (2)](https://arxiv.org/pdf/1605.02790#page=2) relates quadrature cumulants to number variance. Do not equate correlations with entanglement.
* See [42P](chords-protocol.md) and [42S](noisefloor-protocol.md) for the phase action, classical displacement rule and limits at short scales. Searched power spectra, Poisson noise, fourth cumulants, frequency correlations and later measurement papers. Open texts and citation paths were incomplete. The remaining calculation is the exact cost and cross-frequency law for this particular joint process, including an independent source with equal individual marginals. No priority claim.

## Frozen comparison

1. For a single propagating polarization with ideal linear dispersion, bound above-vacuum power from both quadratures in a passband and try to attain it. Distinguish a stationary infinite stream, finite period and a normal finite pulse. Check 1 to 5 GHz and 0 to 10 GHz, with 3 to 9 GHz held out. Vary frequency spacing and compare to quadrature at .1% relative tolerance. Include two loss profiles and a Gaussian source matched at second order.
2. For a period of 1 ns use the circle pair intensity of [42R](pairweyl-proof.md) and unit-vacuum quadratures at harmonic indices $n,m$. Compute the covariance of the two squared readings at different frequencies and the number covariance. Compare with an independent identical-marginal displacement on each frequency. Try $n,m=1,2$ and $1,3$, holding out $2,5$ and $4,7$, arbitrary detector phases and 50% loss. Check against direct endpoint quadrature and a different method, at $10^{-7}$ absolute tolerance. Include the same-frequency control. State which correlations survive the long-period limit.
3. For one preassigned diagnostic at $1,2$, use cosine quadratures, $a=5$, common power efficiency .9 with vacuum environment and score $\cos Q_1\cos Q_2$. Compare the common paired input to the product of its single-frequency marginals. Allow .0005 total mean bias on each hypothesis and .01 directional error, threshold at midpoint. Use all independent launches. Estimate the cost even if impractically large. Include conventional quantum optics for the identical preparation. No discovery test from secondary scans.

## Queries

~~~text
1 chiral boson quantum channel energy flux per mode thermal photons Pendry shot noise power frequency spectrum bosonic stationary
2 photon flux quadrature spectral density stationary homodyne sidebands vacuum noise limit photon number traveling fields spectrum energy flux
3 bandlimited classical nonGaussian stochastic displacement coherent states optical P representation photon spectra stationary fields energy flux Levy current
4 conformal Poisson dipoles non Gaussian vacuum quadrature statistics chiral current band filter sharp energy lower bound quantum optics
5 bosonic photon flux power spectral density waveguide microwave photon flux traveling waves quantum optics frequency photon spectrum Clerk Gabelli
6 quantum microwave radiation fourth cumulant quadratures emitted photon number fluctuations Reulet Virally non Gaussian
7 photon statistics broadband electromagnetic radiation current noise cumulants non Gaussian quadrature connected frequency correlations Josephson photon source
8 "Counting statistics of ultra-broadband microwave photons" DOI 2025
8 "Noise intensity-intensity correlations" fourth cumulant DOI two frequencies
9 frequency correlations bosonic current non Gaussian photon noise trispectrum min frequency fourth cumulant shot noise |omega| stationary tunnel junction equilibrium Poisson
10 fourth cumulant minimum frequency current fluctuations zero temperature |frequency| bosonization equilibrium point contact trispectrum photon correlations tunnel junction poisson charge pairs
~~~
