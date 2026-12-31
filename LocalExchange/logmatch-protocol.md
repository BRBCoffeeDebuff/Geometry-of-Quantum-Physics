# 64D · Can one comparison test a common action by sliding the energy spectrum?

31 December 2026 UTC · [Source 309a2cc9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/309a2cc99fa061c52fe90943447e94a58a0ee0a1) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and prior

Use [64B](colorcost.md) with separately checked Poisson counts and absence of silent energy. Keep the incident action spectrum fixed. On a launch with exactly one count, a deposit $J\omega$ with independent fractional readout noise becomes a translate of a known profile in log energy at fixed $J>0$. Seek one bounded function whose average is maximized only for payment $d$. Include zero gains as failures in the comparison. Test with an external target $d$, without fitting it from the same observations.

* [Brenner Miguel, Johannes and Siebel, abstract and §1](https://arxiv.org/pdf/2308.08423), [Electronic Journal of Statistics](https://doi.org/10.1214/24-EJS2314), study independent multiplicative noise and deconvolution. [Eftekhari, Romberg and Wakin, Eq. 6 and following text](https://arxiv.org/pdf/1101.2713#page=8), [IEEE Trans. Inf. Theory](https://doi.org/10.1109/TIT.2013.2243495), use a matched filter whose mean is a shifted autocorrelation. Maximum at alignment and the logarithmic change of variable are standard. Our narrower question concerns a one-sided distribution test for a *random* change of scale in joint optical records, with misses.
* [Matava and Williams, Fig. 1 and §I](https://arxiv.org/pdf/2605.24116#page=1), [published](https://doi.org/10.1103/5vfj-5w47), discuss photon calibration at different calorimeter resolutions. A constant fractional error on positive readings is a model to be checked. [63Q](closest.md) concerns a different task where even the best shift leaves out information. Public searches by registration, convolution, kernel matching and calorimetry are incomplete.

## Test before deriving

Set independent $\mu=1,d=1$ and place equal action uniformly in log frequency in two intervals of width 0.2 centered at 0 and 1. Add independent log error uniform on $[-0.02,0.02]$. Define the score before observing data as the predicted one-count density in log energy relative to its maximum, zero on nonpositive readings and on all launches other than exactly one registered count. Measure the ensemble mean per **launch**. Compare a constant unit, a payment scaled by $\exp(0.1)$, a scale change by $\exp(1)$ aligning just one band, and a zero payment. Check the mixture from [64C](twoprices.md) and a twofold wider resolution. Try selective erasure and a falsely relabeled count.

Check numerical integration on a refined mesh against exact integrals over the piecewise linear profiles to $10^{-8}$. Bound the mass outside multiplicative tolerance $e^{\pm0.12}$. Use 100,000 launches, seed 64004, systematic allowance 0.003 on the score and rejection above 0.012 for a specified model. Independent counts and reference calibration must cover all launches, including invalids.

## Search log

~~~text
site:arxiv.org multiplicative deconvolution log additive errors Mellin transform independent scale mixture Y=XU estimation distribution measurement errors atomic
site:arxiv.org kernel autocorrelation Gaussian maximum mean embedding kernel convolution shifted distributions characteristic translation invariant Fourier mean embedding
site:arxiv.org test homogeneity scale mixture known density one component vs mixtures shape independent log convolution characteristic function bounded score
site:arxiv.org concentration function Rogozin sum independent random variables interval equality unimodal shift Anderson theorem
site:arxiv.org photon detector energy spectra calibration gain fluctuation log scale cross correlation template matching single photon calorimetric resolution
site:arxiv.org probability kernel correlation maximization rigid registration point sets density cross correlation scale Fourier Mellin 2026
site:arxiv.org characteristic kernels Hilbert space embeddings probability measures Sriperumbudur Theorem 9 translation invariant
site:arxiv.org multiplicative deconvolution log transformation unknown error Mellin 2026 measurement error positive scale mixture
site:arxiv.org use of autocorrelation as matched filter maximum by Cauchy Schwarz shift density autocorrelation template signal detection 2025
site:arxiv.org TES microcalorimeter single optical photon pulse height energy calibration response histograms 2026 efficiency
~~~
