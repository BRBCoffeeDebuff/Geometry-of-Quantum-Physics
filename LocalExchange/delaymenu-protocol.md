# 78Y · Can a finite delay menu hide the route?

1 January 2027 UTC · [Source 2a3cc1b4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2a3cc1b402806a0e24ab576e47ead24f7b4cd158) · [Plan](../RESEARCH_PLAN.md)

## Small claim and closest work

For the [78R comparison](twotimes.md), replace each uniform total time by a uniform choice among $M$ equally spaced delays plus a hidden independent change in physical travel time. A receiver can read the complete translated pulse before any electronic timestamp noise. The probability difference on a repeated path is bounded by the total variation (TV) of this arrival law and a translate. Test a proposed finite bound. For even nonincreasing jitter density on the positive half-line and any shift, is the TV at most the TV of jitter **modulo one step** plus the shift magnitude divided by $M$ steps? Is it possible to maintain the 78R separation? Try to break this by removing the shape or secrecy assumptions.

* [Calmon, Polyanskiy and Wu, Eq. 17 and proof of Theorem 2](https://arxiv.org/pdf/1512.06429#page=12), 2017 preprint version, use the TV of translated densities for additive noise. [Zhu, Theorem 2.1, Eq. 3, and Theorem 2.2](https://arxiv.org/pdf/1806.08474#page=3), [published 2020](https://doi.org/10.3934/mfc.2020015), identify the Gaussian sum on an infinite grid and bound its deviation from a constant. [Kurz, Gilitschenski and Hanebeck, §1, Propositions 1 and 2](https://arxiv.org/pdf/1405.6397), [published 2014](https://doi.org/10.1109/SDF.2014.6954713), give the two wrapped normal representations and truncation bounds. [Schuchman 1964](https://doi.org/10.1109/TCOM.1964.1088973) is prior work on dither and independence of quantization noise, checked via indexed records. Here the reader sees a continuous time and the optical delay menu has ends.
* [Thompson et al., Fig. 1](https://arxiv.org/pdf/1506.05493#page=3), 2015 preprint, hide a context choice by a delayed quantum measurement. [Silicon delay lines, Figs. 2 and 3](https://arxiv.org/pdf/2512.13391#page=3), [IEEE Photonics Journal DOI](https://doi.org/10.1109/JPHOT.2026.3723235), measure loss and group delay. Neither supplies this full-waveform identity or an independent jitter law.
* The local starting results are [78R's marginal bound](twotimes.md#the-cost-of-finite-time-windows) and [78X's exact uniform comparison](privateerror.md). Searched direct variants, cited methods and later references by title and topic. I found no exact finite-menu price applied to these seven settings in the available texts. Coverage of publisher-only articles and forward citations is incomplete. No priority claim.

## Fixed comparison before computation

Take two independent menus with $M=100$, step 10 ps, centered at midpoints on [0,1000] ps and [1000,2000] ps. Add physical Gaussian jitter of scale 8 ps truncated symmetrically at 40 ps, independent at the two groups and hidden even conditional on pre-existing field and receiver state. A common fixed latency makes every total travel time positive. Use separate delay banks after mixing if the two targets cross. Keep the 78R state, gains, individual path offsets and gate in the same latency-corrected coordinates. For the wave lower bound allow any repeated-path difference up to 4 ps. Compare with zero jitter, public jitter, electronic noise after the flag, a uniform cell and a distribution of identical variance. Include a multimodal attempt to break the proposed inequality.

Require a proof before using the finite bound. On at least 10,000 exact discrete symmetric unimodal examples test it directly by finite convolution. Check a Gaussian grid by two methods of integration or a certified enclosure, including shifts 0, .4, .5 and 1 in step units, and held-out menu sizes 7 and 127. Target agreement of the two integrations within .00002 in TV. Compare simulated flag frequencies against their predicted difference with 200,000 pairs per selected case and tolerance .008, seed 78025. Calculate photon gate losses separately by two methods within $10^{-8}$.

As a feasibility diagnostic, reuse the 78R cutoff of 183 errors in 2,048 launches. Check that .005 adverse record faults per side still allow the conditional sampling bounds .001 and .998 power or better. Failure disqualifies that design at that tolerance. No additional prospective decision, pooling or new error allocation. No assumption that the timing law is established by the size of its variance.

## Search log

~~~text
random optical delay discrete time bins gaussian jitter distinguishability contextuality measurement closure timing detection loophole
finite delay digital timing dither hidden offset total variation Gaussian comb flatness factor optics privacy path signals
site:arxiv.org optical time delay sampling photonic switched delay lines ps errors jitter true time delay programmable waveguide 2026
site:arxiv.org experimental optical finite precision contextuality repeated measurements context hidden communication signaling loopholes physical apparatus
site:arxiv.org optical random time delays detector side channel attack timing mismatch photon arrival information portable measurements
site:arxiv.org Gaussian comb theta functions periodic Gaussian Poisson summation error trapezoidal rule wrapped normal density bound
site:arxiv.org optical quantum jitter controlled pulse shaping continuous random variable delay picosecond phase spectrum
site:arxiv.org dither uniform quantization independence error exact uniform distribution rounding noise additive Schuchman
site:arxiv.org temporal contextuality photonic contextuality compatibility loophole delayed choice optical message timing bounds arbitrary hidden variables
site:arxiv.org private timing information total variation shifted Gaussian mixture time randomization side channels timing channels traffic analysis
Schuchman dither signals their effect quantization noise 1964 DOI theorem uniform subtractive dither nonsubtractive Wannamaker 2000
site:arxiv.org following "Summation of Gaussian shifts" Zhu gaussian grid approximation error Jacobi theta uniform approximation periodic Gaussian shift 2025
integrated optical switched delay lines microwave photonics 100 ps 10ps resolution low delay errors feedback random delay 2026 DOI
site:arxiv.org "Delayed Choice Contextuality" 1506.05493 hidden variables compatibility optical 2025 2026
site:arxiv.org time delay generator physical random time shift controlled true optical delay integrated optical delay line high-resolution 2025 2026
site:arxiv.org "wrapped normal" equivalence series bounds variance algorithm truncated normal convolution circular statistics
total variation smoothing by discrete uniform convolution interval lattice continuous jitter translation wrapped density unimodal coupling inequality finite uniform shift
total variation smoothing variable plus discrete uniform random variable shift Wasserstein wrapped density lattice uniform convolution quantitative coupling distribution approximating continuous law
site:arxiv.org unimodal additive noise convolution discrete uniform shift total variation translation Wasserstein coupling smoothing optimal probability distributions
site:arxiv.org one crossing stochastic domination shift symmetric unimodal pdf translation difference overlap common coupling area Wasserstein-1 formula
site:arxiv.org total variation distance uniform mod 1 plus finite lattice points approximation convolution bounded variation discrepancy wrapped Gaussian
site:arxiv.org translation total variation of symmetric unimodal + uniform lattice convolved distribution coupling finite window periodic Gaussian shift
site:arxiv.org optical delay optical contextuality hidden probabilistic error common optical clock mixed time random dither alignment grid timing mismatch 2026
"Summation of Gaussian shifts as Jacobi's third" DOI Zhu related published paper 2020 periodic radial basis
"Delayed Choice Contextuality" doi 1506.05493 published article
site:arxiv.org optical delay line switching variable delay measurements spectral loss distinguishing optical photon experiment feed forward implementation variable 2025
site:arxiv.org dither lattice uniform wrapped gaussian noise dither pulse measurement uncertainty detector comparisons 2026 probability shift coupling
~~~
