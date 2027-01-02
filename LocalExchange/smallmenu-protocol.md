# 81C · What is the smallest number of axes forcing a mean reserve above one?

1 January 2027 UTC · [Source 50bf6cfe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/50bf6cfe918b7ace3b2b37b3e1da307da451c012) · [Plan](../RESEARCH_PLAN.md)

## Scope and earlier results

Use the identical [81B](allpreloads.md) model. Minimize the number of **binary settings**, with fixed port wiring at each setting chosen to reduce the mean of the two maximum preload demands. The controller can know the hidden point but not the selected setting. A witness must tolerate every fixed wiring. A smaller menu needs a proof of insufficiency across all axes. A common balance threshold, or conventional projectors with a separately specified supply circuit, remain essential comparisons.

* [Padmanabhan et al., SIAM J. Optimization](https://doi.org/10.1137/21M1442504), [§2.1, initial LP and Theorem 2.1](https://arxiv.org/pdf/2109.01591#page=5), optimize probability bounds with given marginals. Their unrestricted joint table is a useful relaxation. We minimize over output wirings and require geometric realizability for a positive example.
* [Phys. Rev. Lett. 101, 190402 (2008)](https://doi.org/10.1103/PhysRevLett.101.190402), [finite measurement construction, pp. 2–3](https://arxiv.org/pdf/0805.1728#page=2), and [Schlösser and Kleinmann, arXiv preprint (2026), Result 1](https://arxiv.org/pdf/2603.01255#page=4), concern hidden states and communication cost. These do not bound energy ready at two sites. The communication comparison follows the [related 81B work](allpreloads-protocol.md).
* [81A](unequalpads.md) already gives the two-setting geometry. [81B](allpreloads.md) proved sufficiency of twelve and the same bound there also works for eight. The numerical checks on six did not settle the minimum. Searches by joint law, measurement models, cost, stochastic optimization and detector thresholds found no matching proof in this sample. No claim of priority.

## Comparisons set before exploration

Start with arbitrary binary joint tables for small numbers of settings. Explore fixed marginal probabilities and the effect of relabeling by enumeration and linear optimization. Seek a short analytic certificate or exact finite inequalities. Try equal splitting and a combination of balanced and biased directions. For a candidate witness derive the disk probability independently, enumerate every fixed wiring and check a deliberately broken control, free switching of wiring depending on the hidden point. Report failed sizes or bounds and distinguish optimal cardinality from optimal effect.

Seed 81003. Use at least 300,000 independent points, tolerance .004 in mean pulse units, also refine deterministic integration separately. Keep exploration separate from inference. Retain all trials in any finite test, bound supplies, mistiming, calibration, and losses as in [81B](allpreloads.md). If a smaller test exists, compare its predictive power and simplicity with the longer one.

## Search log

~~~text
site:arxiv.org "Kochen-Specker model" hidden qubit probability energy threshold tests projective measurements many axes geometry reserve minimal detector energy
site:arxiv.org qubit energy-constrained measurement classical detector model threshold time hidden deterministic minimal directions reserve ability pulse grounded probabilities
site:arxiv.org minimizing maximum capacity energy storage binary uncertain demand relabeling fixed two bins assignment distributionally robust stochastic programming expected maximum
site:arxiv.org minimum mean reserve classical hidden variable detector measurement discrete choice finite settings hemisphere resource cost direction qubit sequential
site:arxiv.org cost for simulation qubit by classical model measurement hidden variable geometric maximum overlaps hemisphere a few settings binary projective qubit cost 2025 2026
site:arxiv.org sphere symmetries trine classical hidden variable models single qubit sign partition Kochen Specker minimum cardinality prepare measure resources
site:arxiv.org binary random variables minimization expected maximum sums joint Bernoulli marginal inequalities Frechet LP 3 4 variables coupling overlap
site:arxiv.org classical resource costs single qubit random access codes signed masks row complemented binary variables average maximum objective small number settings
site:arxiv.org "Kochen-Specker" measurement energy classical storage threshold rule qubit Malus law budgets finite energy hidden variable 2026
site:arxiv.org event based quantum measurements detector model memory classical threshold energies probabilities hidden variables qubit 2025 2026
site:arxiv.org hidden measurement qubit average capacity energy classical apparatus resource initial reserves geometric constraints joint sector probabilities inequality
site:arxiv.org number settings qubit deterministic classical measurement simulation hidden variable energy capacities observables storage interference sign probabilities 2026
~~~
