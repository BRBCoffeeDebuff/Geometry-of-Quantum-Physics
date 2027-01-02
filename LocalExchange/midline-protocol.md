# 80T · How smooth can the response across the first decision be?

1 January 2027 UTC · [Source 97860991](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/978609919fc516bb168f25e7be9dc5b31d868298) · [Plan](../RESEARCH_PLAN.md)

## Scope and priority check

Drop the assumed turn cap of [80S](onepair.md). Fix one pure direction $s$ perpendicular to the first axis $n$. Let the device know that preparation, keep private randomness and use any update on the arrow before the choice of a last axis. Require the full two-sign law. Can the **mean axial component** of the outgoing direction vary smoothly with the old direction across the first decision boundary? Use chord distance on the unit sphere. Seek the best possible Hölder exponent and the constant for that scalar response. The question is about a single law across both signs.

* [80J](readturn.md) used a square root starting with uniform area. [80K](mandatory.md) forced a redraw for an update ignorant of the preparation. [79Y](polememory.md) considered an area-preserving smooth flow with different thresholds. Here even noninvertible stochastic updates and knowledge of the input are allowed. [32F](../Receivers/hemisphere-proof.md) already determined the conditional output law. The lower-tail comparison uses the [Lieb–Loss bathtub principle, Theorem 1.14](https://www.math.toronto.edu/almut/MAT1000/LL-1.pdf#page=28), also used in [66I](redexit-protocol.md).
* [Patra, Pironio and Massar, PRL (2013)](https://doi.org/10.1103/PhysRevLett.111.090402), [definition of delta continuity and Theorem 1](https://arxiv.org/pdf/1211.1179#page=2), constrain support overlap of preparations. Our continuity is that of the conditional mean of one post-measurement coordinate as a function of the old arrow. [Vérine et al., arXiv version, Theorem 6](https://arxiv.org/pdf/2107.07232#page=6) discuss limits of bi-Lipschitz generative maps, a stronger requirement in a different domain. [Ruebeck et al., Eq. (16)](https://arxiv.org/pdf/1812.08218#page=6) allow jumps at a sign change.
* Screened hidden-variable continuity, state updates, boundary density, transport regularity and Lipschitz sampling. The sharp scalar threshold below was not found in that limited sample. Quantile sampling and rearrangement are standard and no priority is claimed.

## Pre-computation decisions

The conventional second conditional sign mean is $y\,n\cdot b$ for first result $y$. The incoming height has nonzero density at zero and the target signed height has vanishing density there. Test whether a square-root change of height is forced in regularity, including when only the mean projected response obeys a continuity bound. Distinguish a necessary regularity cost from uniqueness of the rule. Exhibit a discontinuous control and test alignment as a boundary case. Directly check the last answers with at least 240,000 draws, seed 80020, absolute joint tolerance .005 including an oblique held-out last setting. Check the tail comparison by an independent finite assignment or linear program and by quadrature down to small heights. Test a regularization with bounded slope and record its failure. Exact inversion of all signs is not an apparatus calibration.

## Search log

~~~text
"Kochen-Specker model" continuous ontic update post measurement qubit Lipschitz singularity threshold discontinuity stochastic reset
site:arxiv.org ontological qubit continuous state update sequential measurement hidden variables continuity assumptions Lipschitz perturbation minimal invasiveness sign
site:arxiv.org single qubit "continuity" ontological models post-measurement state update measurement dynamics deterministic collapse Montina Lipschitz
site:arxiv.org "epistemic" "continuous" measurement model hemisphere real qubit update state transition discontinuity hidden measurement spherical model
site:arxiv.org Born rule hidden variables sign response Malus law "discontinuity" disturbance sphere Kochen-Specker state update continuity first sign repeatability
site:arxiv.org "Kochen-Specker" "continuous" epistemic state preparation continuity ontological no go Patra Pironio Massar model post measurement
site:arxiv.org Lipschitz maps optimal transport boundary power law density vanishing boundary Holder regularity degenerate Monge Ampere square root transform
site:arxiv.org measurement reset classical pure qubit deterministic dynamical process hidden variable smooth response repeatable disturbance boundary all axes entropy Montina Wolf 2026
site:arxiv.org "qubit" hidden variables continuous transformations measurement deterministic response Markov transitions Lipschitz universal cosine hemisphere
site:arxiv.org "ontological models" "smooth" measurements transformation law post measurement qubit Lipschitz support sequential state-update 2026
site:arxiv.org transport maps "boundary" power distance Holder estimate optimal transport weights vanish near boundary global Hölder regularity
site:arxiv.org measure concentration deterministic sampling transformation normalizing flow Lipschitz impossibility density support boundary Hölder maps 2026
site:arxiv.org "Wasserstein" "qubit" measurement disturbance sign response ontology conditional continuity coupling Hellinger disturbance ontic
site:arxiv.org hidden measurement models continuity lower bound angular disagreement repeated measurements Kochen Specker no-go smooth measurement under Markov map sign ontological states ontology qubit model
site:arxiv.org continuous normalizing flows boundary density Lipschitz vanishing density near boundary Jacobian size bi-Lipschitz Lipschitz lower bounds discrete variable mixture edge
site:arxiv.org "normalizing flows" Lipschitz lower bound density vanishing support connected discontinuity total variation geometric separation bi-Lipschitz boundaries
site:arxiv.org "probability" "bathtub principle" integrate minimum mass indicator quantile Lieb Loss theorem 1.14 probability event continuous
site:arxiv.org "quantile" Hardy Littlewood inequality conditional lower quantile expected shortfall event rearrangement uniform
site:arxiv.org steering inequality single qubit sign response continuity hemisphere hidden state conditional update measurement-dependent angular deviation Lipschitz
site:arxiv.org "measurement" post-measurement ontological models "discontinuous" time evolution qubit measurement disturbance hemisphere Spekkens
site:arxiv.org continuous ontological models quantum theory post measurement "continuity" no-go Patra Pironio Massar 2013 ontological dynamics
site:arxiv.org lower bounds discontinuous response Lüders sign qubit projective measurement kernel transformation hidden state montina Wolf 2026
~~~
