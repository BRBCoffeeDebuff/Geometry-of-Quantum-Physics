# 57Q · Can two averages reveal excess information despite noisy directions?

31 December 2026 UTC · [Source e0a5632](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e0a5632984f0be5b648f502035114099ae921e56) · [Plan](../RESEARCH_PLAN.md)

## Decision and comparator

For uniform pure qubit inputs, allow an arbitrary classical record made before choosing either a binary measurement or a rotated three-output trine. All downstream shared information counts in the record. Test the small claim that **two bounded scalar scores** force information above the binary optimum at the same noisy visibility. The angle settings can be continuous and independent of the record. This is a finite-precision test of means, not a finite setting list. Strengthen the measurement menu from one fixed trine to random orientations, and state this cost. Use the exact [44N](contrastcost-proof.md) binary dual as one score and try a linear plus quadrupole function of the selected trine mark and the input as the second. Include only oriented marks, trine plane, input and label in that score. Seek a one-sided lower bound for arbitrary tables. A target at or below the classical envelope kills this variant.

Standard quantum rates use a single excitation in two paths, projective or trine effects and common visibility γ. Ordinary waves have the same mean normalized intensities. To test a bound on single labels, assume the stipulated record is the sole preparation information reaching a stochastic reader. Mutual information is with the uniform input, in nats. No record law or budget is an apparatus observation. Compare sensitivity with [57I](sixtrine-check.md), which attacks the specific cosine law for six fixed preparations.

## Literature before calculation

* [Montina & Wolf, PRA 90 (2014), Eqs. 16–18, Theorems 1 and 2](https://arxiv.org/pdf/1402.6299) give the communication dual and equality conditions. The [earlier theorem, Eq. 9](https://arxiv.org/pdf/1401.4126) and [subsequent algorithm, PRA 93 (2016), Theorems 1–2](https://arxiv.org/pdf/1512.03257) concern the information optimization. We seek explicit bounded continuum averages and a calibrated gap, using [44L](bias-proof.md), [44M](lean-proof.md), [44N](contrastcost-proof.md) and [57P](blurredglobe-proof.md). No claim of novelty for duality or estimating such a score.
* [Informationally restricted quantum correlations, Quantum 4 (2020), Sec. II](https://arxiv.org/pdf/1909.05656) uses guessing probability as information constraint. [Robust Certification of Non-projective Qubit Measurements without Inputs, preprint p. 2](https://arxiv.org/pdf/2611.33559) studies projective simulation on a bipartite source. Neither comparison is this shared classical record with arbitrary response and uniform input mutual information. See also the [57I screen](sixtrine-protocol.md).
* Followed references and searched for later uses, angular stability, neighboring communication games, noisy certification and optimal simulation. Public manuscripts only. No exact matching two-score comparison identified. Priority remains open.

## Tests fixed in advance

Try the linear moment alone first, retain its failure, then allow a single quadratic penalty with coefficient selected by minimizing the classical envelope **before** sampling. Use γ=.90 as the primary case and .10, .50, .99 as checks. Compare analytical integration with independent deterministic quadrature to absolute error below $10^{-8}$ using splits at changes of winner if needed. Use independent uniform directions and direct sampling for the two measurement types and the upper envelope, seed 55717, at least 200,000 draws per check and six standard errors plus five ranges per sample size. Keep all outcomes. Give conservative independent-trial requirements using bounded scores at total false-rejection risk .005, include systematic errors in score units and report when impractical. No experimental facts inferred from the samples.

## Queries

~~~text
1 noisy qubit POVM trine cost classical simulation minimum mutual information lower bound projective binary depolarizing channel spherical Montina
2 site:arxiv.org minimum mutual information classical prepare measure information inequality noisy qubit trine POVM binary Montina wolf optimal simulation channel capacity
3 site:arxiv.org prepare measure trine POVM qubit simulation noise projective spherical information witness communication game simultaneous binary trine scoring visibility
4 site:arxiv.org mutual information bounded prepare measure communication cost games information constraints Tavakoli simulation nonprojective measurements quantitative robust
5 site:arxiv.org robust Kochen Specker ontological qubit classical simulation cost POVMs cosine model nonprojective finite inequality
6 site:arxiv.org Montina wolf lower bound classical simulation asymptotic quantum channels infinite constraints duality classical cost 2026
7 spherical rearrangement stability quantitative entropy discrepancy hemisphere Burchard Riesz spherical cap moment bound
8 site:arxiv.org 'Montina' 'Wolf' classical simulation of quantum channels sharp entropy Kochen Specker dual simulation qubit 2026 POVM asymptotic cost bound
9 site:arxiv.org POVMs classical qubit 'trine' noisy simulation classical one bit randomized projective protocol Renner communication 2026
10 site:arxiv.org 'spherical' convolution quadratic inequality robust rearrangement sphere Riesz quantitative caps
~~~
