# 83B · Can tuning to a finite count beat the exact-threshold triangle?

1 January 2027 UTC · [Source 7ed68a0c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7ed68a0c4f14d87d6ff0d38e65a1aae525a34e4b) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

[83A](thresholdcurve.md) assumes zero error at a continuous threshold. The beam in [82Z](brighter.md) has integer photon numbers. Try a fixed early receiver tuned to a hypothetical final count *below* threshold. Choose its target using only the known source distribution. Keep all real outcomes and both sides of the threshold. Compare leading relative cost against the optimal exact-threshold design. Check whether a gain is possible even when all actually perfect counts stay perfect. Any lower bound on more general devices is a separate claim.

* [Nakahira, Kato and Usuda, Theorem 2](https://arxiv.org/pdf/1806.08784#page=4), [published](https://doi.org/10.1103/PhysRevA.99.022316), reduce an optimal sequential measurement for symmetric ternary inputs to specific local choices for unambiguous identification. [Sentís et al., pp. 8–9](https://arxiv.org/pdf/2107.02127#page=8), [published](https://doi.org/10.22331/q-2022-02-21-658), directly treat an unknown number of copies, with an online identification objective.
* [Diebra et al., Eqs. (5)–(6)](https://arxiv.org/pdf/2503.02568#page=3), [published](https://doi.org/10.1103/2k5d-bprn), determine the global target readings. [Bisio et al., Proposition 3](https://arxiv.org/pdf/1112.3853#page=6), [published](https://doi.org/10.1103/PhysRevA.85.032333), give rank and refinement constraints for memory. [Earlier searches](thresholdcurve-protocol.md) include matrix decompositions, local exclusion and post-measurement information. These tools do not give the optimal target of a one-qubit exclusion receiver for a fluctuating total near the boundary. Title, robustness, communication and cited-work searches are incomplete, including some metadata-only hits. No priority inference.

## Planned checks

Use the same signal means, proportional cut, measurement rules and all-launch error as 82Z. Compare a target displaced by order $1/R$ in overlap with no displacement and a displacement of opposite sign. Check equality at the chosen target from actual amplitudes and eigenvalues. Test the first perfectly excludable integer ending independently. Try exact alignment and a partial integer offset. Verify any proposed expansion with more than one early share and at least two signal strengths. Separate the error due to truncating a sum from large-power and finite-count corrections. Require equality at the intended target to absolute $10^{-10}$, and check asymptotic coefficients on conditional branches before drawing conclusions from averages. A filter on observed late counts, an implicit dependence on the realized ending or evaluation of the fallible counts alone would invalidate the comparison.

## Search log

~~~text
"antidistinguishability" near threshold robust stability quantitative error bounds exclusion trine pure states Gram matrix
approximate state exclusion measurement near perfect robustness antidistinguishability lower bound quantum "Gram"
quantum state exclusion "robustness" trine unambiguous exclusion approximate noise pure states exclusion error near tight optimality
sequential discrimination with fixed quantum memory pure states local asymptotic optimal measurement coherent compression hypothesis testing trine accuracy memory bounds
"approximate" "antidistinguishability" lower bound optimal pure state exclusion asymptotic Chernoff exponent online measurement
"online" trine unknown copies suboptimal sequential adaptive multiple pure state discrimination quantum memory asymptotically perfect
"Quantum state exclusion for group-generated" weak signal odd phase optimal approximation trine receiver collective coherent phase counting
quantum communications "antidistinguishability" rank-constrained memory critical threshold approximate sequential Schmidt number lower bound trine phase measurement
stability saturation equality triangle exclusion pure states near optimum robustness Caves Fuchs Schack Gram quantum measurement
"quantum state exclusion" optimal probability bound error adaptive three pure states coherent state analytic 2026 2027
"sequential measurements" "symmetric" ternary optimum discrimination approximate phase coherent states minimum error quantum communication state exclusion memory
"online" measurement unknown number of copies near optimal average Bayesian quantum discrimination one way quantum memory fixed trine
~~~
