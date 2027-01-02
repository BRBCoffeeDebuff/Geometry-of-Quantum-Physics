# 91A · How much can three averages tell us about individual deposits?

2 January 2027 UTC · [Source e2c49c4a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e2c49c4a51b3cfbfca3310475bbd7b4f3516d81b) · [Plan](../RESEARCH_PLAN.md)

## Minimal aim

Replace [90Z](firstbill.md)'s continuous calibration curves and exact spare pulse by three separately measurable averages. Seek a guaranteed upper bound on the individual full-exposure squared deviation from a reference energy, including imperfect uptake. Determine whether a mean slack correction is necessary. Inputs can be statistically dependent except for the stop choice.

## Search

* [Groeneboom, Jongbloed and Witte, 2011 manuscript §2](https://arxiv.org/pdf/1102.1875#page=3) describe the same random inspection data structure for an event and its mark. [Bayesian follow-up](https://arxiv.org/abs/1911.10387) estimates a joint law. The detector variant admits atoms and can use just the mean energy when estimating one functional. Random inspection and integral identities are prior work.
* [De Klerk and Laurent, survey manuscript §1.1 (1)–(4)](https://arxiv.org/pdf/1811.05439#page=3) describe optimization over measures and the dual pointwise bound. Here the support restriction is mechanical, requiring enough available action when the mark commits. [90P](beforetheend.md) uses an early stop to test a final histogram. [90Z](firstbill.md) gives the exact-budget result. The narrower target is a robust upper certificate needing only aggregate final load energy. No priority claim from the targeted public search.

## Before testing

Normalize by reference energy, use one arm, an unannounced stop uniform on admitted energy 0 to 1, a possibly random first response and an immediate nonnegative payout limited by the arrival so far plus an initial balance between zero and one. Compare a fixed step, variable loading, unused energy and delayed assignment. Include endpoint atoms, nonuniform thresholds, and a pulse with no response. Test integrated identities by direct piecewise integration and hidden-support linear programs, tolerance $10^{-8}$. Refine a separate numerical inspection grid and report error. Hold out a discrete threshold and a smooth biased source. Seed 91001.

Independent groups measure the initial balance via a second-order scalar, full mean payout, and a weighted flag together with total payout at uniform stopping. Use 200000 attempts per group and one-sided risk .005. Allow .005 combined systematic upward error in the credit toward concentration. Seek certification that the mean squared deviation is below .03. Distinguish what failure of this sufficient test can exclude. One primary rule. Compare an ideal photon under the same shutter and an engineered classical implementation.

## Search log

~~~text
site:arxiv.org current status data linear functional integrated distribution random inspection time marked failure time joint moments doubly censored
nonparametric current status data mark observed event before inspection mean mark current status competing marks Groeneboom linear functionals
site:arxiv.org generalized moment problem dual polynomial inequalities robust bounds unknown joint measures semidefinite Bertsimas Popescu slack second moment inequality
site:arxiv.org randomized truncation survival integral mean failure time current status estimator event time integrated indicators moments stop loss
optical measurement estimate calorimetric pulse energy variance from integrated mean photon shutter measurement first passage threshold energy reserve alternate calibration measurements
site:arxiv.org "current status continuous mark model" distribution observed mark linear functional censoring Groeneboom
~~~
