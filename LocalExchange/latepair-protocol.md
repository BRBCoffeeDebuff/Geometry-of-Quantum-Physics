# 69P · If we choose partners late, can we drop source independence?

31 December 2026 UTC · [Source a290499f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a290499f5f030310b9644aba635998b8f6b310dd) · [Plan](../RESEARCH_PLAN.md)

## Conditional test

[69O](crossedpairs.md) assumes two independent values of an action ratio. Replace this with a uniform pair chosen after preparation from N possibly correlated slots with a setting-independent joint spectral law. Spectators stay inaccessible. Clarify which steering would violate this. Seek a finite-population statement and the strongest counterexample to inferring a common constant across launches. Separately test whether a bound on the correlation of local bin indicators can replace independence. Include imperfect recoil support and the limit of widely separated sources. Separate a dynamical cluster property from an abstract count of boundary states.

## Screen

* [Simpson, Nature 163, p. 688](https://doi.org/10.1038/163688a0), gives the same-type probability without replacement. [Bouman and Fehr, Theorem 3](https://arxiv.org/pdf/0907.4246#page=11), [conference paper](https://doi.org/10.1007/978-3-642-14623-7_39), compare sampling physical quantum systems with classical population sampling. Here only the pre-existing joint spectral law is sampled. No estimate of a postmeasurement state is sought.
* [Maximal correlation, §1.1](https://arxiv.org/pdf/1307.2747#page=2), [Commun. Math. Phys.](https://doi.org/10.1007/s00220-014-2105-y), credits Hirschfeld, Gebelein and Rényi. [Agreement of noisy binary sources, Theorem 1](https://arxiv.org/pdf/1007.2315#page=4), manuscript consulted, concerns extraction with entropy constraints. [Rahimi and Recht, Figure 2 and surrounding text](https://proceedings.neurips.cc/paper_files/paper/2007/file/013a006f03dbc5392effeb8f18fda755-Paper.pdf#page=4), NeurIPS proceedings, give the triangular kernel by shifting bins. Treat each tool as known.
* [Hastings and Koma, Theorem 2.8](https://arxiv.org/pdf/math-ph/0507008#page=6), [Commun. Math. Phys.](https://doi.org/10.1007/s00220-006-0030-4), bound connected correlations for local operators under gap and other hypotheses. A shared preparation in a laboratory is not necessarily a clustering vacuum. [Marolf and Maxfield, discussion of superselection pp. 62–63](https://arxiv.org/pdf/2002.08950#page=63), [JHEP](https://doi.org/10.1007/JHEP08%282020%29044), distinguish fixed sectors from averages in a holographic model. Also checked [2026 discussion, §2.1](https://arxiv.org/pdf/2602.15120#page=6), preprint. Use the distinction only. No gravitational interpretation is implied.
* Indexed search across physical and statistical names with prior and subsequent citations where accessible. The target is the scope of the crossed-pair inference under weaker premises. No claim of priority for a sampling identity or clustering.

## Protocol

Analytically average the 69O success bound over pairs and check it against independent pair enumeration. Use a population of 20 for the primary test. Keep all trials including loss. Compare fresh populations with exactly 16 copies of one value and 4 of another, randomly permuted, against a single draw for the entire batch with the same marginal probabilities. Include fixed-pair and adaptive cheating, a long-tailed distribution, a correlated Markov source and continuous dithering. Check the indicator bound by explicit random shifted partitions and integration. Algebraic tolerance $10^{-9}$, seed 69016, five standard errors for sampling.

Primary null — in every prepared batch of 20 with zero extra momentum, no individual value occurs more than 16 times. Draw one uniformly random distinct pair per independent batch and a fair sign. Reject with 15 or fewer failures out of 300 batches. Allow .005 absolute bias and .01 true error for the shared-scale alternative. Require both tails below .001. Count other comparisons as stress tests.

## Search log

~~~text
cluster decomposition fluctuating constants quantum field theory superselection sectors random Planck constant alpha parameters Coleman wormholes shared randomness holography factorization
"cluster decomposition" alpha parameter superselection baby universes ensembles observers distinguish couplings correlations finite measurements 2025 2026
"cluster decomposition" "Planck's constant" fluctuating global constant local fields randomness observables coupling stochastic hbar
"cluster decomposition" principle measurement quantum symmetry breaking long-range order variance central charges algebraic QFT factorial vacuum superselection sectors
quantum de Finetti source independence common cause arbitrary random pair test probability identical samples concentration empirical distribution exchangeable extremal ergodic
"common randomness" Gacs Korner agreement probability alpha mixing noninteractive correlation distance identical outputs robust bound correlated sources
"alpha mixing" bounds interval probabilities coupling equality almost identical random variables concentration marginals maximal probability strong mixing
quantum network independence witness sources common latent field independence measurement settings Bell test no independent sources Finner theorem
site:arxiv.org holography "cluster decomposition" ensemble average superselection states baby universes gravitational correlations boundary factorization Marolf Maxfield
site:arxiv.org wormholes "factorization" alpha states baby universes boundary observer distribution state ensemble 2026
site:arxiv.org "cluster decomposition" "superselection" vacuum mixture principle correlation irreducible factor algebraic quantum field theory
site:arxiv.org quantum field theory cluster property exponential decay correlations observables theorem vacuum gap clustering short quantum
site:arxiv.org "common random" non-interactive agreement probability maximal correlation Gacs-Korner approximate extraction
site:arxiv.org without replacement random pairs equality collision probability samples population diversity concentration Simpson index exchangeability finite de Finetti
site:arxiv.org "strong mixing" dependence coefficients Bradley alpha rho covariance definition bound characteristic function
site:arxiv.org quantum sampling arbitrary states classical sampling Bouman Fehr Hamming weight phase error quantum random pair permutation finite
site:arxiv.org cluster decomposition holographic interpretation random coupling quantum gravity amplitude superselection parameters observable 2025
"agreement probability" "maximal correlation" upper bound equality arbitrary alphabet Gacs Korner common information discrete source
"cluster decomposition" "alpha-states" "factorization" Marolf Maxfield holography superselection expectation value of variance
"cluster property" "extremal states" quantum decomposition translation invariant correlation extremal states superselection class statistical mechanics
"maximal correlation" "strong data processing" probability agreement non interactive simulation two random variables symbols maximal equality probability arbitrary distributions
"probability" "randomly shifted grid" distance collision probability locality sensitive hash line random interval Datar p-stable distributions
"Simpson" "without replacement" collision probability unbiased index concentration 1949 Nature diversity two individuals
site:arxiv.org "maximal correlation" definition Pearson correlation centered functions theorem maximal correlation coefficient without independence
site:arxiv.org 2026 maximal correlation probability agreement categorical random variables Cauchy Schwarz alphabet non interactive
"Simpson" 1949 163 688 Nature measurement diversity drawn two individuals probability
"randomly shifted" one dimension binning "collision" probability grid kernel Rahimi Recht random binning features triangular inequality
site:proceedings.neurips.cc Rahimi Recht random binning features hat kernel probability both points hash same bin 2007
"Sampling in a Quantum Population" 2010 DOI Bouman Fehr theorem 3
"Holography" "factorization" fluctuating parameters superselection states theory 2026 comments wormholes factorization observer interpretation
~~~
