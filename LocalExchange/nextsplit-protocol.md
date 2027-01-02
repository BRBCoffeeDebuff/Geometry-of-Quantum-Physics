# 86Q · Can a few attenuated settings remove the assumption of an ordered hidden response?

2 January 2027 UTC · [Source 761da579](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/761da579f69667420770a7c2b710d44c98b1874f) · [Plan](../RESEARCH_PLAN.md)

## What remains

Allow arbitrary local binary response probabilities with only a finite common label and otherwise independent private noise. Use calibrated fractions $p_i,1-p_j$ of the same incident pulse with the third fraction $p_j-p_i$ sent to a dump, $i\le j$. Test whether every $i<j$ is necessary, in particular whether measuring only neighbors suffices at high efficiency.

* [45K](../OpticalStates/quietshare-proof.md) uses all these optical comparisons, monotone envelopes and a different information objective. [86P](fourcuts.md) uses probability intervals but assumes one ordered response. [Fawzi & Parrilo pp. 13–14](https://arxiv.org/pdf/1404.3240#page=13) ([Math. Programming](https://doi.org/10.1007/s10107-015-0937-7)) and [Baeckelant et al., §2](https://arxiv.org/pdf/2605.14058#page=3), preprint v4, cover rectangle and fooling-set bounds on nonnegative rank. The triangular zero-pattern obstruction is standard. Here only marginals and certain neighboring joint probabilities are accessible.
* [Hardy's paradox for multi-settings and high-dimensional systems, §V](https://arxiv.org/pdf/1805.04651#page=4) ([PRA](https://doi.org/10.1103/PhysRevA.98.062103)) uses chained event implications in a Bell experiment. Our fractions are constrained at one splitter. [Restricted Hidden Cardinality Constraints, pp. 4–5](https://arxiv.org/pdf/2109.05656#page=4), manuscript, studies a finite unobserved common cause. Search included extensions, approximate cover arguments and adjacent measurement conditions. No verified identical optical error test, no priority claim.

## Registered comparison

Use four full splits and three adjacent attenuations, allowing redesign of the gaps for missed events. Compare to all ten pairs and to no attenuation. Design at 95% matched efficiency, hold out unit and .85. Use $t=1/3$ in a rounding proof as in [86P](fourcuts-protocol.md). Same conventional one-plus-pair source, dark probabilities and residual absolute .001 per-field allowance. Keep all trials. Use simultaneous 99% exact binomial limits across the seven primary settings, 100,000 independent gates per setting. Reject the four-label model only if all four required ranges are internal and disjoint, using just full and adjacent gates. Report a sufficient size and evaluate sensitivity to setting leakage. No second primary test. Check against arbitrary nonmonotone conditional tables, exact exclusion constructions, a code hiding in the full splits, setting-dependent responses and an off-diagonal omission. Seed 8617, tolerance $10^{-9}$.

## Search log

~~~text
site:arxiv.org nonnegative rank triangular matrix robust approximate zeros "fooling set" rectangle covering quantitative rank-one weights
site:arxiv.org nonnegative rank lower bound quantitative approximate fooling set nearly disjoint support approximate nonnegative rank matrix completion
site:arxiv.org "nonnegative rank" "fooling sets" weights "approximate" quantitative perturbations rank-one atoms extension formulation
site:arxiv.org "shared randomness" robust classical correlation complexity nonnegative rank imperfect private randomness partial matrix prescribed entries
site:arxiv.org "nonnegative rank" robust classical dimension witness local correlated response optical experiments single photon finite shared randomness
site:arxiv.org coincidence "fooling set" dimension witness Bell inequality triangular zero nonnegative rank constraints
site:arxiv.org "nonnegative rank" lower bounds partial observation nonnegative rank completion "diagonal" approximate identity triangular
site:arxiv.org "beam splitter" number of shared random seeds coincidence efficiency single photon action threshold detectors arbitary response attenuation
site:arxiv.org bright classical field single photon anti correlation detectors attenuation photon threshold no coincidences independent detector loophole classical waves
site:arxiv.org "nonnegative rank" collision probability distribution shared randomness distinguishability lower triangular approximate sensing
site:arxiv.org "Hardy ladder" chained Bell inequalities approximate transitivity detector efficiency event inclusion
site:arxiv.org nonnegative rank completion triangular matrix partial matrix chain fooling set upper bidiagonal zeros lower bounds latent shared randomness
site:arxiv.org "Restricted Hidden Cardinality Constraints" hidden common cause observational inequalities binary shared randomness support bounds follow-up
site:arxiv.org "Self-scaled bounds for atomic cone ranks" followup approximate rank fooling set robust rectangle covering quantitative bound shared randomness
site:arxiv.org reusing local settings approximate anticorrelation Hardy noncommunication shared randomness dimension observable causal model Bell finite latent alphabet
~~~
