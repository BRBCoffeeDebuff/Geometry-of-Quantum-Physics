# 65F · What can two separate energy histograms tell us together?

31 December 2026 UTC · [Source 1c9f4c80](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1c9f4c80b2232d2ad8eb640f11410da03bbd9c58) · [Plan](../RESEARCH_PLAN.md)

## Exact overlap with prior mathematics

Keep [65E](tworeceipts.md), with arbitrary independently calibrated level populations $p_j$. Allow coherent preparation with those weights for attainment. Only the marginal distribution of each of the total and the retained energy is used on each of the two band calibrations. Can we give the exact best beat and realize it without access to hidden input information?

* [Bertschinger and Rauh, Propositions 15 and 16, Lemma 17](https://arxiv.org/pdf/1401.3146#page=8), [ISIT](https://doi.org/10.1109/ISIT.2014.6875280), establish the binary-input Blackwell order by containment of attainable decision regions. The least common refinement in this order is the convex hull of the two polygons. [Mages, Anastasiadi and Rohner, §2, p. 6](https://doi.org/10.3390/e26050424), Entropy, give the construction and study information quantities based on decision regions. Treat the statistical geometry as known.
* [Kolchinsky, §5.4, Eq. (31), Appendix G](https://arxiv.org/pdf/1908.08642#page=21), [Entropy](https://doi.org/10.3390/e24030403), relates optimizing over finer channels to optimizing joint laws with fixed marginals for mutual information. The same postprocessing argument applies to affinity. [Later Gaussian comparison](https://arxiv.org/abs/2610.07360), preprint, deals with a different class of channels. Followed the binary result and work on marginal couplings in both directions with indexed and accessible texts only. No originality claim for combining the known order and channel monotonicity.
* [65E's physical screen](tworeceipts-protocol.md) includes the compatible observable inequality and the finite battery construction. Check explicitly that a statistical refinement gives a conserving amplitude map on the two prepared bands. The occupied clock levels may have holes. Distinguish those from missing levels in the actual output spectrum. The claim is only for a complete output ladder.

## Before computing

Use four levels with probabilities $(.005,.495,.495,.005)$ and exchange probabilities .10 each. Compare the proposed ceiling with both separate overlaps, the allocation that ignores total energy in the interior and a control that secretly selects a phase-optimized device for the superpositions only. Use a supporting plane at this calibration for one primary test, 100,000 fresh launches per family and seed 65006. Reject above the plane by .06 with .015 combined bias including uncertainty in the reference weights. Check power. Verify the hull against a direct common measurement built from stochastic maps, independently optimize small cases or check a dual inequality, and test random asymmetric weights, a hole and a uniform ladder. Require agreement within $10^{-7}$ and normalization to that precision. Record ill-conditioned cases.

## Search log

~~~text
site:arxiv.org "The Blackwell relation defines no lattice" Proposition binary lattice Bertschinger Rauh zonotope
site:arxiv.org "Blackwell" "union information" Kolchinsky least upper bound joint channels optimal coupling multivariate marginals theorem
site:arxiv.org "A novel approach to the partial information decomposition" Kolchinsky binary target least upper bound minimum mutual information
"binary" "zonogon" join union information Mages f-information Blackwell pointwise convex hull f-divergences information decomposition 2026
"union information" Blackwell order zonotope PID binary 2025 2026 coupling joining channels least informativeness
site:arxiv.org partial information lattice binary random variables marginal problem coupling maximum Hellinger affinity experiments f divergence channels least informative upper bound
~~~
