# 81M · How similar can all five waves be with only three affordable answers?

1 January 2027 UTC · [Source 25963433](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2596343398b5b3647ebd7d615575b2deed98f5dc) · [Plan](../RESEARCH_PLAN.md)

## Smallest remaining question

[81L](onebudget.md) reduces every perfect payment to the three records $+-, -+, --$. It leaves a reduced upper bound .7357023 and a failed physical construction. A preliminary numerical search keeping inner products in all three branches suggests a value near .73519. That search is exploratory. Keep its tip separate from an exact certificate. Maximize the mean target overlap under the same rates, product preparations, early recording and full payment on every check. Include mixed tags and arbitrary receivers before specializing to real pure states. Require a physical converse, including the reserve itself.

## Prior work

* [Chefles, Jozsa and Winter, Theorem 3](https://arxiv.org/pdf/quant-ph/0307227), [DOI](https://doi.org/10.1142/S0219749904000031) use Gram matrices to characterize multi-outcome transformations. [Transformations between symmetric sets, Lemma 1](https://arxiv.org/pdf/1206.5093#page=3), [DOI](https://doi.org/10.1088/1751-8113/45/36/365304), specialize this method. No new transformation criterion is claimed.
* [Quantum 9, 1622, Theorem 3.2](https://arxiv.org/pdf/2311.17047#page=10), [DOI](https://doi.org/10.22331/q-2025-02-04-1622), connects perfect exclusion to positive matrix decomposition with allowed supports. [2026 preprint, Theorems 2–3](https://arxiv.org/pdf/2609.17411#page=2) gives bounds on perfect classification by subsets. Here the permissible sets are fixed and asymmetric, input Gram entries are variables with a qubit product factor and the target frequencies are prescribed.
* [81K](raterestriction-protocol.md) and [81L](onebudget-protocol.md) cover measurement programs, the overlap observable and the resource assumption. Indexed searches included subsequent work through available abstracts and preprints. No identical optimization identified. This does not establish priority.

## Proof and checks to attempt

Symmetrize the problem by using unnormalized projections of the purified target. Include one positive matrix per output and another for the input tags. For a proof require a feasible lower witness and a global upper certificate differing by less than $10^{-8}$ with all sign tests outside floating point. A small numerical optimizer residual alone fails. Cross-check with a separate direct wave construction, independent variation or discrete search, an infeasible high score, and sampled calibration, reserve and target sign distributions. Seed 81013, operator tolerance $10^{-7}$ on a separate numerically reconstructed isometry and .004 sampling tolerance. Retain any failed certificate. This is the zero-error question. Use [81L's two-probe rule](onebudget.md) for noisy data unless a stronger test is established.

## Search log

~~~text
site:arxiv.org "Gram matrix" pure states exclusion "incoherent" antidistinguishability distinguishability state discrimination perfectly non-excludable SDP
site:arxiv.org projective distinguishability non-orthogonal quantum states linear independence "Gram matrix" PSD decomposition optimal probabilistic state transformations prescribed transitions
site:arxiv.org "Gram matrix" quantum measurement prepare and measure feasible output probabilities overlaps SDP perfect discrimination postmeasurement information 2026
site:arxiv.org "state exclusion" "Gram" noncommutative graphs SDP antidistinguishability dual certificates linear matrix inequalities conic classical predicates output list
site:arxiv.org pure state exclusion error-free discrimination allowed outputs excluding subsets projective coarse-grained outcome discrimination with partial information Gram decompositions
site:arxiv.org quantum state exclusion Gram product pure states multiple measurements maximum fidelity "antidistinguishability" geometrically uniform overlap bound
site:arxiv.org compatibility with side information joint measurements orthogonal tags dual semidefinite programming Gram overlap approximation
site:arxiv.org sharp bound sequential classical guessing arbitrary mode qubit product input fidelity Gram matrix energy discrimination exclusion 2026
site:arxiv.org "state exclusion" projective measurement prescribed output distribution symmetric states pure states rank Gram quantum state discrimination arbitrary labels
site:arxiv.org "state exclusion" list exclusion subset antidistinguishability via positive semidefinite Gram matrix decomposition 2026
~~~
