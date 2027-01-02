# 86O · Can a finite list of splitters test the shared instruction limit with calibration errors?

2 January 2027 UTC · [Source 1ac1169a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1ac1169a0b251ed72756fc6f3bab1e5dec78640e) · [Plan](../RESEARCH_PLAN.md)

## Remaining question and comparison

Keep the [86N](fewthresholds.md) conditional independence and ordering of one response at each common label. Drop the continuum, exact linear marginals and known efficiency. Test a lower bound on the largest and on a weighted sum of coincidence probabilities from measured finite tables alone. Compare to a single photon entering one port, vacuum in the unused port, independently calibrated in-window losses and dark probabilities. Include pulse mixtures and every missed trigger.

* [Scetbon & Cuturi, Proposition 9](https://arxiv.org/pdf/2205.12365#page=6) ([NeurIPS 2022](https://papers.neurips.cc/paper_files/paper/2022/hash/2d69e771d9f274f7c624198ea74f5b98-Abstract-Conference.html)) and [86N](fewthresholds-protocol.md) address clustering and continuous response curves. [Donohue and Wolfe, pp. 2–3](https://arxiv.org/pdf/1506.01119#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.92.062120)) count shared random values. [Chen, Wu & Chen, v2, Eq. (19)](https://arxiv.org/pdf/2611.31941#page=8), preprint, give a rank test for different settings, a hybrid resource and vanishing local means. We have complementary powers, strongly varying means and no full table over independent settings.
* [Sekatski et al., Eqs. (27–31)](https://arxiv.org/pdf/2112.11370#page=6) ([Quantum](https://doi.org/10.22331/q-2022-12-13-875)) give confidence bounds on single-photon weight given detector physics. Use established finite-sample methods. Here the null concerns a finite resource in a classical detector model. Searches included follow-ups, latent-class tests, sampled transport, error bounds and dimension witnesses. Coverage by excerpts and selected full passages, no priority claim.

## Registered checks

Primary comparison has at most four labels, nine interior settings $p=0.1,\ldots,0.9$, 80,000 independent gates each in randomized order. Use a simultaneous 99% two-sided Hoeffding band for all 27 probabilities A, B and both. Allow a further 0.001 absolute residual bias in each statistic. Reject if a lower bound on the largest coincidence from the marginals exceeds every upper coincidence limit. Use the weighted bound diagnostically. Report a sufficient size for 99% power. No scanning over inequalities. Source benchmark has 0.001 two-photon gates and otherwise one, 95% efficiency and dark probability 0.0001 per gate per counter. Compare to four ordered shared bins, a continuous shared threshold, a coarse menu, depressed efficiency and removal of conditional monotonicity. Hold out irregular settings, unequal weights, asymmetric loss, nonmonotone B and a repeat setting. Test inequalities to $10^{-10}$, seed 8615. Separate design effects, finite sampling and physical calibration.

## Search log

~~~text
"shared randomness" dimension witness finite measurement settings imperfect "nonnegative rank" monotone latent class
site:arxiv.org lower bound "shared randomness" monotonic response finite marginals anticorrelation coincidence witnesses detection threshold
site:arxiv.org "beam splitter" anticorrelation classical threshold detection noisy counts anticorrelation test distinguish classical wave detectors efficiency single photon
site:arxiv.org independent latent class monotone conditional response tests finite observed margins inequalities monotone rank
finite grids "low rank" optimal transport one dimensional lower bound discrete shift Wasserstein low rank coupling shared randomness
site:arxiv.org coarsening quantization Wasserstein discrete low rank coupling monotone rank approximation discrete error bounds Scetbon
site:arxiv.org "nonnegative rank" "monotone" finite support common noise lower bound coincidence latent marginal dimensional witnesses
site:arxiv.org "shared randomness" witness cost robust noise inefficient detectors train probabilities multiple settings limited shared randomness
site:arxiv.org optical anticoincidence multi-splitter finite sample test coincidences inefficiency threshold incident single photon measurements heralded no fair sampling
site:arxiv.org nonparametric tests monotonicity finite latent variable conditional independence latent classes bound observable inequalities quantitative binary responses
"Benchmarking single-photon sources" extension clicks confidence detectors photon efficiency coincidences Sekatski
"Hybrid correlation generation with finite shared randomness" citations label complexity local dimension witnesses
site:arxiv.org "dimension" "shared randomness" "local" Bell inequalities minimum number of hidden variables Donohue nonconvex cardinality
site:arxiv.org "latent class" monotonicity "binary data" finite mixtures monotonic item response theory conditional independence association inequality
site:arxiv.org sharp trapezoid error semiconvex function lower curvature quadrature error bounds convex generalized midpoint rule
~~~
