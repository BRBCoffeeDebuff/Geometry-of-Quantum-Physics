# 32X · Before testing approximate purity

28 December 2026 UTC · Source [b5436bd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b5436bd63990b685bfda416d0eb1e864aaf79800). Keep the [32W threshold](purity-proof.md). A rate-optimal energy eigenstate gives poor purity. Does that conclusion survive an arbitrary coherent superposition or mixture whose **measured rate** is close to optimal? Seek a finite upper bound on the largest eigenvalue and the purity of the resolved single using its yield alone. Avoid assuming the exact rank-one result is stable.

## Closest work

* Wei and Goldbart, [PRA 68, 042307 (2003)](https://doi.org/10.1103/PhysRevA.68.042307), [discussion of Eq. (5) before §II A](https://arxiv.org/pdf/quant-ph/0307219), identify the largest product overlap of a bipartite pure state with the maximal Schmidt coefficient. [High-dimensional entanglement detection, Appendix H](https://arxiv.org/pdf/2305.07413) addresses optimized overlaps with prescribed reference states. This supplies established geometry. A probability of a count is an additional scalar constraint in the proposed test.
* Meyer-Scott et al., [PRA 96, 053842 (2017)](https://doi.org/10.1103/PhysRevA.96.053842), [Eqs. (22)–(23) and discussion near (24)](https://arxiv.org/pdf/1702.05501), compare spectral purity with heralding efficiency in filtered pair sources. Here the source family, missed waves and threshold weights differ. [32W](purity-protocol.md) records the basis law, exact geometric condition and independent-copy interference.
* Looked for frequency anticorrelation witnesses, weighted Hankel stability, maximal product overlap under energy concentration, filtering and fractional allocation bounds. Sorting bounded masses by value is the usual continuous knapsack argument. No priority claim on this technique. Did not identify the precise coefficient bounds on this collective-mode source in the passages available. References, indexed abstracts and publication records give incomplete coverage.

## Frozen test

Work with the ideal full ladder. At each grade bound any product overlap by the largest allowed entry squared for that grade and use orthogonality across grades. Explore a weighted Cauchy bound using the overall single rate, allowing positive auxiliary parameters $2^j$ for integer $-24\le j\le 8$. A minimum of simultaneously valid upper bounds is still an upper bound. Bound the remaining infinite grades analytically, use exact rational arithmetic for the main result, and aim for a large-ring stability theorem. Check against direct amplitude matrices, translations, nonlinear phases, dephased mixtures and the pure geometric recipe. Use $K=16,64,256$ and hold out 37. Reject any claimed bound violated above $10^{-9}$ by a direct check.

The primary design uses first resolved index 64. Assuming probability at least .820 of a single resolved quantum per launch, predict a **lower** bound on opposite-output coincidences per attempted pair, for two independent identical sources and a calibrated balanced beam splitter with .9 efficiency per arm. Use 524,288 independent singles trials and a separate 524,288 attempted pairs. Test both inequalities together. Reject if measured singles exceed .824 and measured pair coincidence fraction is below the derived lower bound by more than .004, allowing .001 absolute residual error per fraction. Retain the conclusion even if this is too weak. Check power on a pure directly prepared single mixed with silence, matched to the best grade's single rate. Use seed 3224000. Count all launches. Quantify dark and missed records, common sources of correlation and imperfect number heralding as calibration conditions.

## Search ledger

~~~text
n7002  Schmidt coefficients maximum product overlap fixed total energy subspace projection entanglement photon pair bandwidth purity spectral concentration caps Cauchy inequality
n7003  robust entanglement witness energy correlation near fixed total energy frequency anti-correlated photons purity bound Hong Ou Mandel sum-frequency stability energy conservation overlap Schmidt number
n7004  rate purity tradeoff heralded single photon sources spectral filtering maximal overlap single mode transmission quantum optics upper bound purity fidelity
n7005  quantitative stability near rank one Hankel geometric sequences approximate exponential convolution product stability trace Schmidt rank circle Hardy space Hankel operator extremal inequality
n7006  singular values bounds sums of orthogonal matrices sorted coefficients maximal product overlap subspace entanglement geometric measure coarse grained number states
n7007  entanglement dimensionality quantum systems overlap with set entangled states density constraints fidelity witnesses maximum Schmidt coefficient projection onto multiple states
n7008  heralded single photon spectral purity tradeoff heralding efficiency Schmidt mode bound filters Meyer Scott Hong Ou Mandel photon interference limits purity formula
n7009  geometric measure entanglement maximum overlap pure bipartite largest Schmidt eigenvalue product subspace projection bounds sum of Schmidt coefficients arxiv
n7010  linear knapsack fractional optimization largest ratios bathtub principle theorem Lieb Loss weighted rearrangement interval discrete inequality
~~~
