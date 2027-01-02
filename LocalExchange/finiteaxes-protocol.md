# 77Q · Can finitely many splitter settings suffice for a meter that resolves both intensities?

1 January 2027 UTC · [Source 7c1af409](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7c1af4090abf5ace33640736d024e61f392ba901) · [Plan](../RESEARCH_PLAN.md)

## Claim and domain

The [finite impossibility in 77P](turnbefore.md) uses unrestricted angular dependence. For two complex modes only, assume the common receiver sees two intensities and can respond arbitrarily but nondecreasingly in each. This allows a threshold on the highest peak or either component separately. Seek a finite scheme using a latitude and longitude grid for combined pulses and a different distribution of splitting fractions for individual pulses. Both choices must be independent of the pulse. Try coupling them by a hidden uniform projection. Challenge ideal zero transfer into a nominally dark component and equal-throughput designs.

## Prior comparison

* [Strassen's stochastic domination theorem as presented by Lindvall, p. 1 and statement](https://doi.org/10.1214/ECP.v4-1005), Electronic Communications in Probability. An ordered coupling gives an inequality for all increasing functions. Here we need an optical realization, with different distributions for the singles and totals and no knowledge of the direction. Compare [60Y](angles-filter.md).
* [Aistleitner, Brauchart and Dick, pp. 1–2](https://arxiv.org/pdf/1109.3265#page=1), [Discrete & Computational Geometry](https://doi.org/10.1007/s00454-012-9451-3), on spherical cap discrepancy, and [Heitsch and Henrion, Theorem 1](https://arxiv.org/pdf/2012.10303#page=12), arXiv version. A spherical projection is uniformly distributed for a random axis. A covering bound is enough here. No optimal grid claim.
* [The 77P screen](turnbefore-protocol.md) includes uniform optics, randomizing finite moments, and multiplexed detection. Moment matching alone cannot handle the whole class. The possible difference is a finite pointwise comparison using transmission margins and component ordering. Indexed sources only. Subsequent mathematical discrepancy work includes [arXiv:2502.15984](https://arxiv.org/abs/2502.15984). No priority inference.

## Design before proof and tests

Keep [77P's fixed trial comparison](turnbefore.md#quantum-reference-and-fixed-decision) including nominal transmissions (.96, .98, .50), intrinsic efficiencies (.98, .94), dark probability at most .01, .01 arbitrary contamination, 30,000 scheduled gates and total .004 conditional score bias. Seek .95 power and .001 sampling plus .001 calibration risk. Require $s/b,s/(2h)\le.982$. Try 256 polar bands and 512 azimuths at cell centers, weighted by area, with 256 equally likely single fractions deliberately stretched towards the edges. Try tolerances .0008 radian total analyzer-axis error and .0001 absolute single fraction error. Include a separate allowance for randomized weights and shape leakage. If either fails, keep the failed case. No adaptive choice of angle from the signal or of windows from detector outcomes.

Seed 77017. Compare a direct field integration with a bound from a coupled construction. Vary axis grid and hidden pulse distribution separately. Use hard thresholds, both intensity components, and at least one deliberately broken implementation. Compute the reference quantum probabilities by number amplitudes, compare independent analytic moment integration to $10^{-9}$. Check exact binomial tails against synthetic batches.

## Search log

~~~text
optical mode detector unknown monotone response randomized mixing finite unitary approximate Haar via spherical cap discrepancy polarization detector classical nonclassicality test
sphere S2 spherical cap discrepancy equal area partition unit vectors stratified point sets upper bound maximum discrepancy zonal collar Leopardi
coupling multivariate stochastic dominance componentwise order probabilities Strassen theorem quantile coupling finite product upper sets monotone functions
spherical cap discrepancy uniform projections sphere equal area pixels jittered 2025 rigorous explicit constant S2 projection inverse cdf
site:arxiv.org optical interference detector device dependent monotone modes saturation ordering response unknown unequal splitting nonclassicality indicators reference beam random attenuations
site:arxiv.org spherical discrepancy projections uniform distribution sphere deterministic directions cap coverage S2 Fibonacci grid explicit deterministic bounds Leopardi
mode mixing single detector multichannel photonics detector nonlinearity peak threshold anti-correlation positive P function hidden variable intensity arbitrary response monotone mode dependence
Strassen stochastic order coupling theorem increasing functions order stochastic domination a short proof Lindvall random variables Strassen 1965 theorem
spherical cap discrepancy sphere equal area diameter order theorem cap discrepancy Aistleitner Brauchart Dick projections quadrature numerical separation 2026 optical axes
"monotone" "detector" multimode optical fields intensity nonlinear response nonclassicality detector insensitive random quantum optics multiplexing criterion arxiv 2026
~~~
