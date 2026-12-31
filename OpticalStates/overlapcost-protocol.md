# 59F · Can the same meter optimize on overlapping groups?

31 December 2026 UTC · [Source 5bfdcdf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5bfdcdf6dfd9d422046224cb6709f22fc8c836e8) · [Plan](../RESEARCH_PLAN.md)

## Candidate

A meter is designed once for $m$ paths. The adversary can illuminate any $s$ of them equally, with $s$ chosen after design. Try averaging over all such groups at fixed $s$. Does the average cost already force the upper price of the adjacent list meter in [59E](anyinput-proof.md)? Seek an explicit counterexample, especially at the gap for eight paths and $C=1/3$. Keep the no-phase, fixed-coherence and fixed-height assumptions.

## Search checkpoint

The nearest results remain the probability norm extrema of [Sakai & Iwata, Theorem 1, Eq. 246](https://arxiv.org/pdf/1605.00019#page=22) and the list operators of [Johnston et al., Lemma 11, Eq. 23](https://arxiv.org/pdf/2609.17411#page=7), both manuscripts screened in [59D](shortlist-protocol.md). The former applies directly to a single fully illuminated group, the latter supplies feasible measurements. The [minimax screen](anyinput-protocol.md) covers worst-prior channels. Additional searches on random subsets and extremal simplex bounds returned other uses of partial information, including [Saad & Nosratinia, §IV](https://doi.org/10.1109/JSTSP.2018.2834874) on graph recovery with some labels known, and [Şaşoğlu, Theorem 1](https://doi.org/10.1109/ISIT.2010.5513502) on channel polarization. Neither supplies a bound on the average fractional quadratic expressions here. This is a limited indexed search, including later list and entropy work, without a priority claim.

## Predeclared tests

Try to minimize the average contribution of one report after removing its overall intensity. Where symmetry allows, reduce the conjecture to an inequality on that vector. Compare direct evaluation across all face choices, an independent optimization over mixtures and nonuniform candidate reports. Check singularities at dark subsets. Use five through eight paths, hold out a larger dimension, and deliberately compare one- and two-support and nearly tied cases. Retain failed steps of any extremum argument. Reject the conjecture for a verified feasible cheaper device. Target absolute numerical tolerance $10^{-9}$ on exact comparisons. Different input groups share one set of likelihoods. Their calibration is the main issue in a device test.

## Queries

~~~text
1 site:arxiv.org extremum probability vector smallest two coordinates elementary symmetric sums fractional ratios convexity harmonic simplex sharp subset sum average entropy
2 site:arxiv.org minimum average posterior collision probability random subset side information generalized triangular discrimination sharp inequality subsets maximal correlation channel conditional q-ary symmetric
3 site:arxiv.org random subset prior Bayes risk fixed Bhattacharyya Hellinger coefficient minimax information contraction list posterior collision channel capacity sharp bound
4 site:arxiv.org limiting q-ary erasure channel subset distribution revelation lower bound fixed Bhattacharyya parameter q-ary entropy symmetric channels list channel
5 site:arxiv.org extremal symmetric functions simplex merging two smallest probabilities inequality Renyi entropy support two unequal components convex concave
6 site:arxiv.org pairwise information geometry Lai Robbins random subset channel conditional purity noisy labels symmetric experiment discrimination minimax worst case prior equiangular unknown subset
~~~
