# 92P · What can arbitrary shared detector instructions explain?

2 January 2027 UTC · [Source 59e657af](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/59e657af63f2e832d08588caf679e8b9a91bfea6) · [Plan](../RESEARCH_PLAN.md)

## Remove the detector response entirely from the candidate wave model

Route $k$ equal pieces from one pulse to a uniformly random subset of $k$ of the $M$ available stations. Each active station must see exactly the same local input when its partners change. No trial selection. The candidate permits arbitrary shared randomness and arbitrary station-dependent answers to the local input, with no response function, threshold, Poisson assumption, or between-station independence. Classify the ordinary single-input quantum number distributions whose active click tables fit that model for all $k,M$. Include any fixed positive efficiency. Also ask if increasing both together with $k/M$ tending to zero suffices. Do not assume a common hidden description between sizes. No claim about Bell locality.

## Originality audit

* [30N](../Absorption/locality-proof.md) solved the one-excitation case using pairs. [92O](threecaps.md) used a calibrated cap. [Sperling et al., Eq. (2)](https://arxiv.org/pdf/1701.07640#page=2) give mixtures of multinomials in multiplexed classical light. [arXiv:2601.13869, part B on multiplexed detection](https://arxiv.org/pdf/2601.13869#page=9) relates no-click curves and click counts. [arXiv:2603.06237, Eqs. (16)–(18)](https://arxiv.org/pdf/2603.06237#page=5) gives moment witnesses. Do not claim invention of click nonclassicality. The present wave model allows a fixed shared random instruction, even anticorrelated active responses.
* Finite extendibility is [sampling without replacement, Theorem 4.2 and Corollary 4.3 of arXiv:2106.09101](https://arxiv.org/pdf/2106.09101#page=12). See also [binary urns, §3](https://arxiv.org/pdf/0908.4158#page=4) and [Künsch's discussion of Ehm's bound](https://stat.ethz.ch/~kuensch/papers/hypergeom.pdf). Treat finite exchangeability and its infinite limit as prior mathematics. [Mecke et al., Theorem 1](https://arxiv.org/pdf/1703.10000#page=6) characterize count laws admitting arbitrarily large inverse binomial thinning by mixtures of Poisson laws. The question is how a constraint on the hidden *station answers* with no count model relates to these results.
* Searches covered the accessible original texts, their references and later work. Publication metadata for all preprints was not checked. The goal is a precise reduction for this experiment, with a finite error guarantee and a broken control. No priority claim.

## Predeclared comparisons

For the benchmark use an arbitrary proper number distribution in one input, other inputs vacuum, equal splitting, efficiency .75 and no background initially. Keep every click vector. Test single excitation, a fair mixture of zero and two, a coherent source, a mixture of coherent intensities and a thermal source. Seek an explicit three-active-site obstruction even if repeated pair data are compatible. Use exact finite urn mixtures, separate optical routing recursion and linear programming. Check a quantitative silence-probability correction when replacing random subsets by independent samples. Tolerance $10^{-8}$, seed 92016. Break repeated inputs by leaking which subset was used. No source brightness cap or assumed mean in the theorem.

For a finite experiment use the established [30N](../Absorption/locality-proof.md) pair score on four stations with one excitation and .75 efficiency as a regression. On 5000 simulated independent trials, 0.0001 background per active gate, treat missing as minimum and include .01 adverse mean allowance. Reject only above the classical maximum plus the allowance and the .005 one-sided Hoeffding margin. A new higher-order comparison needs its own design. This is an engineered setting constraint, independent of whether a binary record transfers any fixed action.

## Search log

~~~text
photo counting classical photon statistics mixtures Poisson nonclassicality click detectors multiplexing arbitrary correlated detector local hidden variables de Finetti extendible
binomial thinning arbitrary expansion photon number mixed Poisson theorem unbounded thinning divisible thickening characterization point processes Mecke
photon statistics nonclassicality criterion necessary sufficient probability click data attenuation Hausdorff moment problem Poisson mixture vacuum probability click statistics
de Finetti pinching random thinning completely monotone mixed Poisson infinitely thinning thickening law theorem Rafler Mecke Grandell Kella
finite exchangeability extendibility click counting quantum photon number nonclassical test identical single detector multiple multiplexed detectors mixtures binomial moments classical light probabilities
finite extendibility exchangeable binary distributions finitely many Bernoulli exact characterization hypergeometric mixture finite de Finetti Diaconis Freedman cyclic polytope extreme points
finite exchangeable Bernoulli extendibility K extendible binary urn sampling hypergeometric moments facets cyclic polytope binomial count Gnedin
nonclassicality photon click detection local response probability arbitrary shared randomness hidden common cause no coincidence classical experiment splitter single photon position contextuality detector efficiency scalable
photon anticorrelation "single photon" several detectors detector independence extended click classical threshold contextuality Poisson mixture de Finetti number state “two” vacuum "super-binomial" optical correlations
"click" quantum optics mixture vacuum two photons higher order nonclassicality click counting subpoisson higher moments tightening finite multiplexed detection detector independent
Ehm binomial approximation hypergeometric sampling without replacement total variation bound Kunsch n-1 N-1 finite exchangeability Bernoulli Diaconis Freedman Theorem 1
binomial and hypergeometric relative entropy finite sampling finite de finetti theorem total variation k/n Ehm Holmes urn comparison pmf finite alphabet
~~~
