# 84O · Can two separate launches reveal repeated use of a common transfer when every click pattern is retained?

2 January 2027 UTC · [Source 3b87dc54](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3b87dc541851b0236692aa0324db36ab0c52b826) · [Plan](../RESEARCH_PLAN.md)

## Closest results and difference

Use the [84N](unthresholded.md) shared and fresh configurations, now with specified detectors and a finite programming list. Predict the complete two-gate pattern matrix. Preselect the difference in whole-pattern agreement, including empty records. A distinction here tests use of a common setting in an engineered device.

* Stein, Ozdaglar and Parrilo, [preprint, §2.1, Propositions 2.5–2.6](https://arxiv.org/pdf/1307.3586#page=9), give the convex mixture of probability-vector outer products for conditionally independent identically distributed pairs. [Cohen's coefficient](https://doi.org/10.1177/001316446002000104) uses excess agreement over chance with normalization. We use the unnormalized difference with a physically randomized fresh-setting arm. [76L](repeatrange.md) instead considers sequential sharp projective operations and interference.
* Grangier, Roger and Aspect, [EPL 1, 173 (1986)](https://doi.org/10.1209/0295-5075/1/4/004), first experiment, is the historic same-trigger beam-splitter anticorrelation measurement. The present contrast compares two independent source gates. [Benchmarking single-photon sources](https://doi.org/10.22331/q-2022-12-13-875), [Eqs. (1)–(3) and §3.1.4](https://arxiv.org/pdf/2112.11370#page=2) give efficiency and click patterns. [Phys. Rev. A 109, 013701](https://doi.org/10.1103/PhysRevA.109.013701), [Sec. II and Fig. 1](https://arxiv.org/pdf/2303.14246#page=3), treats separated windows with independent detection and later dependent windows. No new photon-detection rule is proposed.
* [84N sources](unthresholded-protocol.md) include higher-order correlations. Searches by citation, application and mathematical equivalence used selected manuscripts and abstracts. No priority inference.

## Design before testing

Use a fixed list of 256 60/30/10 settings from scrambled uniform spacings, seed 8415, at $T=512$. Sample uniformly with replacement, independently for each pair. Compare repeated versus fresh list indices within a pair. The source probabilities for 0, 1, 2 photons are .06, .93, .01 in one input. Efficiencies for center, then ports 1,2,3 are .78,.75,.70,.80, with independent dark probabilities .0001,.0002,.0001,.0003 per 10 ns window. Separations at least 1 microsecond and after the network reset and independently verified recovery. Compare all 16 masks and all 256 ordered pairs of masks. Check by direct event generation for 200,000 pairs per arm to six marginal standard errors, retain a broken reset, a disabled receiver after its click and a zero signal. Halve the integration step on all programs. Forecast the separate ideal and contaminated cases. With 512 independent pairs per arm define the primary statistic as excess agreement and use a two-sided .05 Hoeffding allowance plus .02 total externally verified systematic allowance. Show sensitivity to replacing a full setting by a hidden device replay. Preserve ambiguity about the interpretation.

## Search log

~~~text
site:arxiv.org two single photons antibunching single photon source benchmark click autocorrelation no clicks dark counts crosstalk recovery time threshold exact model
Grangier Roger Aspect experimental evidence for photon anticorrelation beam splitter 1986 Eq single photon anticorrelation coefficient experiment coincidence
site:arxiv.org multiplexed photodetection threshold on-off click counting probability efficiency dark counts formula n photon no click generating function photons
site:arxiv.org uncorrelated shots test random channel memory autocorrelation two use output probabilities binary devices independence click detection afterpulsing
site:arxiv.org no signaling photon counting anticorrelation time window detector afterpulsing calibration non-markov threshold detectors
pair repeated measurement marginal homogeneity chance corrected agreement Cohen kappa conditional independent raters latent classes probability excess agreement variance
intraclass correlation latent random effects binary ratings kappa independent condition same distribution mixing excess agreement variance
finite exchangeability two observations conditional independence positive semidefinite mixture of iid completely positive matrix pairwise exchangeable random variables
site:arxiv.org exchangeable pairs positive semidefinite mixture iid finite sequence completely positive matrix two categories infinite extendibility
"exchangeable" "completely positive" Stein matrix probability conditional iid exchangeable equilibrium Theorem 2.9
site:arxiv.org Stein exchangeable equilibria completely positive diagonal symmetric distributions conditionally iid
"Cohen" kappa "A coefficient of agreement" 1960 Eq Po Pe DOI chance agreement nominal
~~~
