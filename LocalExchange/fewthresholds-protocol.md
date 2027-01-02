# 86N · How many shared settings do two monotone threshold detectors need to hide a split wave?

2 January 2027 UTC · [Source ef0df01a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ef0df01a717323845e980bf4454b498d7f13ff6b) · [Plan](../RESEARCH_PLAN.md)

## What remains after earlier work

For a fixed pulse randomly divided in fractions $p,1-p$, [30N](../Absorption/locality-proof.md) and [66W](watchedtap.md) already reproduce every ideal two-counter table with one shared continuous threshold and its complement. [45K](../OpticalStates/quietshare-proof.md) solves minimum mutual information between local records for a triangle of allowed gains, [45L](../OpticalStates/onecut-proof.md) minimizes common entropy for an ideal full splitter with arbitrary responses. Neither information quantity is the number of possible values of a common label. Here require nondecreasing response to local power at each fixed common label and **independent** private inputs thereafter. Test the best possible unconditional double rate with a limited number of common values.

* [Scetbon & Cuturi, Prop. 9 and Eq. (6)](https://arxiv.org/pdf/2205.12365#page=6), [NeurIPS 2022](https://papers.neurips.cc/paper_files/paper/2022/hash/2d69e771d9f274f7c624198ea74f5b98-Abstract-Conference.html), reduce a finite, identical-marginal transport problem with negative-type cost to a clustering problem. [Scetbon et al.](https://arxiv.org/abs/2103.04737) treat factorized transport. [Schmidt et al., 2026 preprint](https://arxiv.org/abs/2603.03578) continue the comparison with clustering. [Kumar, Li & El Gamal](https://arxiv.org/abs/1402.0062) discuss conditional independence and common entropy. Credit the factorization and symmetrization ideas. The remaining question is an optical error or efficiency threshold with a finite common label, unequal private thresholds and no conditioning on detected events.
* [45K screen](../OpticalStates/quietshare-protocol.md) includes Grangier, Roger & Aspect Eq. (7), Fig. 2 and subsequent classical and click tests. [30N screen](../Absorption/locality-protocol.md) includes threshold models with selected data, and the [86M benchmark](checktherate.md) includes an occupied spare input. Search extended to quantization, classical resource costs, correlated rounding, one-dimensional low-rank transport and threshold detectors. Selected full texts, abstracts and related citations. No priority claim.

## Fixed comparisons

Start at unit marginal efficiencies. For uniform $p$ require exact unconditional singles including the doubles in each marginal. Minimize the integrated probability of both, also keeping neither. Allow unequal weights and unlimited private randomness. Then determine the largest common efficiency permitting **zero doubles at every setting**, with exact linear marginal curves and possible permanently silent thresholds. Check $K=1,2,3,4,8$, hold out 7 and unequal weights. Compare explicit local thresholds to independent numerical optimization on finite ordered grids and a fresh stochastic implementation. Include a nonmonotone response and perfect common randomness as broken controls. Target $10^{-8}$ on exact calculations, distinguish discretization and sampling. Record the additional calibration needed for a finite-precision optical witness. No claim about Bell locality of all wave models.

## Search log

~~~text
site:arxiv.org single photon antibunching threshold local detectors classical beamsplitter anticorrelation Grangier hidden variable threshold model source shared randomness efficiency
site:arxiv.org detector threshold classical wave model beam splitter anticorrelation singles doubles normalized probability Khrennikov La Cour local
"beam splitter" anticorrelation classical wave two detectors variable thresholds hidden variable detectors how much shared randomness single photon
site:arxiv.org "shared randomness" "anti-correlation" "dimension" classical shared randomness number of variables local correlations detector efficiency
site:arxiv.org "shared randomness" classical correlation complexity nonnegative rank conditional independent prepare measure number of values independent local simulation
site:arxiv.org "threshold" shared variable detectors single photon classical field anti-coincidence beam splitter wave model variability
"beam splitter" "anti-correlation" Fock state threshold detector event-by-event single quantum Grangier model inefficiency detectors waves
site:arxiv.org "common randomness" "uniform" threshold quantization optimal quantization uniform error finite bits shared variable local stochastic rounding
site:arxiv.org "shared randomness" "Bernoulli" correlated sampling rounding distributed uniform thresholds scalar quantization maximal coupling
site:arxiv.org "minimal shared randomness" "cardinality" simulation bipartite correlations input dependent superlocality nonnegative rank
site:arxiv.org CDF discrete Kolmogorov distance approximation uniform distribution finite support largest atom constraints quantile
site:arxiv.org simulating single photon path entanglement classical local field emulation shared randomness detection thresholds loss no detection models
"common randomness" "cardinality" optimal coupling two uniform random variables minimize absolute difference nonnegative rank conditionally independent quantization
site:arxiv.org approximate coupling of uniforms common source size low non-negative rank optimal transport equal marginals conditional independence quantization
site:arxiv.org low rank optimal transport "quantization" 1D Wasserstein lower bound self coupling cost shared mixture k Scetbon
site:arxiv.org "low-rank optimal transport" "self" cost clustering equal marginals quantization absolute
site:arxiv.org distribution-preserving quantization "no common randomness" scalar absolute deviation uniform distribution optimal reconstruction randomized encoder
site:arxiv.org "energy distance" Gini absolute difference empirical CDF negative type kernel Székely
site:arxiv.org rank-constrained optimal transport dimension approximate diagonal joint distribution self-transport latent variables conditionally independent Monge 2025 2026
site:arxiv.org "low rank optimal transport" one dimensional monotone couplings partitions k-median absolute costs self loss quantization
"nonnegative rank" "absolute distance" self coupling finite monotone transport quantization shared common information copula finite mixture
"uniform distribution" "low-rank" "optimal transport" lower bound partitions common randomness one dimensional monotone metric
site:arxiv.org "low-rank" "self-transport" clustering low rank optimal transport mean Euclidean k means 2025
site:arxiv.org "nonnegative rank" "low rank optimal transport" 1D absolute value optimal partitions equality characterization centroid cost
site:arxiv.org optimal scalar quantization distribution preserving Wasserstein "common randomness" 2025 "uniform" centroid equal cells
site:arxiv.org "Gini" "energy distance" nonnegative absolute difference 2E Cramer distance theorem
site:arxiv.org "exact common information" Wyner common entropy nonnegative rank generation conditional independence discrete support Kumar Li El Gamal
"Low-rank Optimal Transport: Approximation, Statistics and Debiasing" publication NeurIPS theorem 2022
site:arxiv.org "low-rank optimal transport" "one-dimensional" optimal clustering pyramidal coupling Monge low rank nonnegative rank continuous 2026
site:arxiv.org "ordered" "low-rank optimal transport" "monotone" one dimension optimal co-clustering
site:arxiv.org "one-dimensional" "transport rank" cost extreme points ordered supports quantiles Forrow
site:arxiv.org optimal piecewise constant couplings low rank transport wasserstein nonnegative quantile partitions principal curves
~~~

### Extension of the loss comparison

Also check the least average and worst-setting double rates at intermediate loss for fixed label weights. The reflected threshold marginals are displaced, so the identical-marginal argument from Proposition 9 alone does not settle this. A supplementary search on the displaced problem, 2 January 2027 UTC, yielded related transport and clustering results, without a verified matching formula.

~~~text
"low-rank optimal transport" uniform shifted measures "absolute" transportation one dimensional self bias finite label sharp lower rank
"low-rank" coupling shifted uniform distributions one-dimensional positive part Wasserstein distances exact bounds monotone rank
"nonnegative rank" "optimal transport" Wasserstein 1D uniform measures shifted quantiles factored coupling approximation explicit formula
site:arxiv.org "low-rank" "optimal transport" closed form solution uniform translation absolute value shifted distributions
site:arxiv.org joint mixability uniform thresholds fixed marginals low-rank mixture independence Frechet bounds one sided optimal coupling finite mixtures
site:arxiv.org rank constrained Wasserstein explicit one-dimensional optimum uniform distribution L1 monotonicity shifted intervals absolute loss finite mixtures
~~~
