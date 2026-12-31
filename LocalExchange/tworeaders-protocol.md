# 67N · Can one thermometer choose a receiver and another check its heat?

31 December 2026 UTC · [Source a3712451](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a37124512688c8779c77e6a8d7bd02c8dbcfe9ad) · [Plan](../RESEARCH_PLAN.md)

## Prior result and target

A [67M](reserve.md) meter can conserve the total and be correct at each port on average while inventing the apparent evidence for storage. Keep its apparatus and full total. Try two readings of a single irreversible local withdrawal. The first may be inaccurate. For direct gates let it select at most one lamp. Charge the check reading there and deduct $K$ for each run of one selected lamp, ignoring gaps. Score the bright check on mixed gates and deduct $K$ per block. Retain signed check readings below zero. Seek a bound using only conditional control of the check error after the selection.

* [Van Hasselt, Theorems 1 and 3](https://arxiv.org/pdf/1302.7175#page=6), preprint, already establishes maximization bias and the potential downward bias from separate estimation. [Jung et al., Fig. 1 and training dataset](https://arxiv.org/pdf/2603.06319#page=2), revised preprint, separate training and tests in optical nonclassicality classification. [67M's screen](reserve-protocol.md) covers optical witnesses and interval costs. Treat selection followed by independent estimation as established.
* [Jordan and Büttiker, Eqs. (10)–(12)](https://arxiv.org/pdf/cond-mat/0505044#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.95.220401), study cross-correlations with independent continuous detectors, including the effect of coupling them. [67L's calorimetry screen](alltheheat-protocol.md) describes physical losses. A second readout channel need not remove shared fluctuations in heat collection. The specific test uses one gated selection followed by a signed measurement and an interval funding penalty. Search by optical, physical and statistical names in accessible papers and indexed excerpts. No priority claim.

## Design before derivation and simulation

Fix 192 gates per block, 4,000 blocks, .5 capacity, 1/3 direct probability. Gate by gate allow check noise with nonpositive conditional mean and conditional range contained in $[-.5,.5]$, given true withdrawals, current selector and past. Clip check readings **only above** at 1.5, with signed baseline subtraction. Verify the charge in terms of arbitrary withdrawals, including demands above the cap and near zero, gaps and arbitrary current selectors. The physical budget is untruncated. Reject above .013 after averaging the excess over all launches, allowing .003 adverse systematic shift. Require risks below .001 for false rejection and .05 for a miss. Include controls for shared noise from 0 to 100%, a positive floor at zero and a meter that labels a balanced input randomly. Require exact or numerical checks on deliberately broken models separately from null simulations.

Independent photon model and exits as in [67M](reserve-protocol.md). Pilot readings are true heat plus independent Gaussian errors of standard deviation .20 per direct receiver. Select the larger if above .5, skip otherwise. Use independent uniform check errors in $[-.5,.5]$. Integrate the pilot rule with adaptive quadrature and refine a separate grid. Validate simulated mean within five standard errors, deterministic error $10^{-8}$ after refinement. Hold out .35 pilot noise and .95 absorption separately. Seed 67014. Test a noisy calibration with the same balanced input on every gate and determine what has to be separately bounded.

## Search log

~~~text
site:arxiv.org "double" "maximization bias" independent estimator double Q learning selection evaluation maximum double estimator bias
site:arxiv.org nonclassicality optical witness unbiased different datasets training testing selection optimization entanglement witness independent samples overfitting
site:arxiv.org unbiased second detector independent readouts calorimeter noise photon energy TES repeated nondemolition readout of heat energy single photons calorimetry
site:arxiv.org energy resolution independent readout "cross" noise second thermometer bolometer two independent readouts calorimeter crosstalk thermodynamic fluctuations
site:arxiv.org independent detectors conditional independence repeated measurement inference common signal additive error single photon noise calorimeter cross spectrum shot noise correlation separate
site:arxiv.org 2026 nonclassicality conditional noise covariance witness calibration coherent light classical measurement stochastic local crosstalk threshold detectors response
"Double Q-learning" "double estimator" "Proposition" van Hasselt 2010 maximum expected value paper NeurIPS
site:arxiv.org data splitting "entanglement witness" finite data two subsets witnesses select separate verification statistics confidence selection bias
site:arxiv.org van hasselt cross validation estimator maximum expected value underestimator biased double estimation proposition
site:arxiv.org conditional mgf subgaussian Gaussian Lipschitz concentration theorem Herbst Gaussian measure norm bounded
~~~
