# 58J · How much feedback is already a measurement law?

31 December 2026 UTC · [Source da0897f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/da0897f7ae2f3efc95fddbc1a6c48daa2aff87e2) · [Plan](../RESEARCH_PLAN.md)

## Claim and comparison

Use [58I](fairplane-proof.md) with a fixed local meter reporting one of $k$ distinct positive squared gains $\lambda_y$. Its local input $q$ lies in $[0,1]$. The coordinate stretch and normalization fix the post-reading. Assume the **report frequencies alone** at $q$ match those for randomized endpoints with the same mean. This is an extra preparation-equivalence premise. Require also that ignoring the report leaves the mean post-reading unchanged. Does this force the same conditional probabilities as an ideal diagonal occupation measurement? Count how many interior mean checks are needed. Compare an aggregate check against preserving the report label when checking the response. Allow almost coincident gain values, repeated labels and a state-dependent alternative.

## Prior results

- [Jordan & Korotkov, PRB 74 (2006), Eqs. 7–9](https://arxiv.org/pdf/cond-mat/0606676#page=3) give a quantum Bayesian update and a possible phase backaction. [Bauer & Bernard, Eq. 3](https://arxiv.org/pdf/1106.4953#page=2) and the [previous screen](fairplane-protocol.md) cover the ordinary occupation probe. The question reverses the inference using only reported gains and the mean condition.
- [Ozawa, Ann. Phys. 259 (1997), p. 6 around the affine transformation argument](https://arxiv.org/pdf/quant-ph/9706027#page=6) treats outcome-resolved operations on density operators. That stronger affine premise already constrains joint statistics. Distinguish a check on the report distribution alone.
- [Liesen & Luce, Linear Algebra Appl. 493 (2016), §1](https://arxiv.org/pdf/1412.2681#page=1) review reciprocal-difference matrices and study recovery of their points. Here gain values are fixed independently. Rational interpolation and the Cauchy determinant are standard. No priority claim. Coverage limited to the public texts and related indexed results. Searches on neighboring statistics and classical posterior calibration were inconclusive.

## Tests before computing

Count the exact checks for known distinct gains spanning one. For any necessity claim require a positive normalized counterexample with one fewer check. Compare direct row stretching to the analytic mean and a separate fit from several interior preparations. Hold out interior points, vary gain separation and deliberately abandon affine reports. Use exact rational arithmetic for a small witness and $10^{-9}$ tolerance away from ill conditioning. Repeated labels indistinguishable in the recorded gain should be grouped. No identification of hidden phase shifts from powers alone.

## Queries

~~~text
1 site:arxiv.org nondemolition quantum measurement Bayesian update diagonal Kraus derive from average preservation measurement probability consistency no signalling quantum trajectory Born rule mixture
2 site:arxiv.org derivation Born rule no signaling quantum measurement preparation mixture affine instruments post measurement probabilities Gisin steering
3 site:arxiv.org Bayesian persuasion splitting lemma Bayes plausibility posterior martingale update likelihood ratios calibration mixtures binary experiments Blackwell
4 site:arxiv.org identification mixing distribution binary likelihood ratio prior posterior constraints Stieltjes transform finite mixture rational interpolation Cauchy matrix rank
5 site:arxiv.org Born rule weak measurement local density probes generalized nondemolition Kraus operators posterior consistency diagonal instrument calibrated qubit continuous update 2025 2026
6 site:arxiv.org measurement update rule derived from no signalling weak values Kraus affine mixed states quantum instruments Ozawa Davies Lewis conditional probabilities
7 site:arxiv.org Cauchy matrix rational interpolation ill conditioning inverse determinant Cauchy 1/(x_i+y_j) singular values clustering
8 site:arxiv.org Stieltjes transform measure determines measure positive reals uniqueness weak convergence inversion theorem Stieltjes transform
9 site:arxiv.org qubit measurement information gain disturbance dephasing measurement efficiency Bhattacharyya diagonal Kraus detector Korotkov Bayesian measurement outcome
~~~
