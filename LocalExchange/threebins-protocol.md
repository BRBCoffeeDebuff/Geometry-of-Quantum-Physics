# 71F · Can two bounded meters reveal the obstruction with a single preparation?

1 January 2027 UTC · [Source bf938138](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bf93813860a3dafadadbe19e6e15bad9107016dc) · [Plan](../RESEARCH_PLAN.md)

## Claim and literature

Keep [71B](onebit.md) and consider simultaneous binned readings at two spatially separated sites in the same invariant state. Does a failure of [70Z](sharpcriterion.md) force a rank bound of two on the limiting joint frequency matrix? Seek a test requiring no knowledge of V, no postselection and no specially tilted states. Challenge the finite-separation use explicitly.

[Identifying Finite Mixtures of Nonparametric Product Distributions, UAI 2013, Theorem 1 and (4)](https://auai.org/uai2013/prints/papers/110.pdf#page=2) uses full-rank conditional distributions for identification. [Kwon and Mbakop, Ann. Statist. 49 (2021)](https://doi.org/10.1214/20-AOS2032), [Proposition 2.1](https://arxiv.org/pdf/1908.03656#page=5), give the operator rank upper bound without that extra assumption and equality with it. Rank and singular-value tests are prior work. [Bonhomme, Jochmans and Robin](https://doi.org/10.1214/15-AOS1376) discuss identification in multivariate latent models. Here one must first derive the two alternatives and large-distance product structure from field assumptions. No inference about Hilbert-space dimension or number of particles.

Search followed mixture, rank, clustering, order parameter and dimension witness references, including subsequent work. Limited to indexed material and available full texts. No priority claim.

## Before calculation

Compare two independent quadratures conditional on a common Gaussian squared scale. With equal weights choose scales .0001, .02, 2.9799 (mean one). Bin absolute readings at .035 and .4. Compare the analytic matrix with independent integration and sampling. Remove the middle scale for a two-component control. Challenge with a single fixed scale and residual within-pair correlation .97. Retain every joint reading. SVD tolerance $10^{-10}$ for exact rank, use independent matrix determinant and direct Gaussian pairs, five-standard-error sampling checks at two sizes with seed 71006. Bins and scales chosen for clear separation.

One proposed comparison estimates the third singular value in a 3 by 3 table of 30,000 independent pairs. Reject rank at most two above .06, assuming systematic operator-norm discrepancy from the limiting matrix at most .01 including finite range, losses, gain and threshold errors. Require Hoeffding union bounds below .001 for both null and registered separated alternative. Independently characterize channels, tags, loss and residual correlations with reference shots. If there is no finite-distance error certificate, report only a finite-table test. No general finite-distance claim.

## Search log

~~~text
site:arxiv.org rank covariance distant correlations vacuum sectors algebraic quantum theory spacelike long range order parameters central decomposition phases
site:arxiv.org "cluster decomposition" vacuum sectors correlation matrices long range order parameter rank two mixed phases variance
site:arxiv.org "Hankel" mixture binomial identifiability finite exchangeability rank number components moments de Finetti mixtures
site:arxiv.org hidden variable "rank" "mixture" joint probability matrix latent class independence number of latent states rank statistic
site:arxiv.org "nonnegative rank" dimension witness correlation complexity probability matrices two classical hidden states measurement device independent witness
site:arxiv.org "dimension witness" two independent measurements shared randomness rank nonlinear determinant classical quantum statistics
"asymptotically abelian" "center" long range correlations dimension GNS field correlation matrix rank vacuum decomposition algebraic QFT
"correlation matrix" "rank" mixed phases long range order two equilibrium states extremal decomposition observables KMS ergodic theorem
site:arxiv.org "rank test" number of components mixtures grouped samples exchangeable measurement analog identification probability tensors two views singular value
site:arxiv.org hidden variable rank "two views" conditional independence latent class model singular values hypothesis test finite samples
"rank" "two" "finite mixtures" grouped heterogeneous samples detection moments Bernoulli dependency fixed number mixture binomial z test
site:arxiv.org measurement local quantum fields detectors unbounded smooth measurement covariance clustering moments long distance 2026
"Identifying Finite Mixtures of Nonparametric Product Distributions" rank theorem smallest singular value grouped data journal
"Estimating multivariate latent-structure models" matrix rank latent classes observable probabilities theorem matrix decomposition Bonhomme Jochmans Robin journal
"number of mixture components" "rank" conditionally independent operators identification Kasahara Shimotsu rank identification theorem two measurements 2024
"nonnegative rank" "latent class models" matrix rank hidden variables conditional independence two views rank result Allman et al probability matrix equation
"number of components" "mixture" rank independence grouped measurements singular values 2025 Kwon estimating integral operator
site:arxiv.org quantum dimension determinant experiment hidden states rank 3 probability matrix dimension witness two outcome devices prepared independent assumptions 2026
~~~
