# 50G · What would a finite test cost with uncertain input phases?

30 December 2026 UTC · [Source c5573d6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c5573d6a1936263b817b02eefea0e31f076f3e75) · [Plan](../RESEARCH_PLAN.md)

## Estimand

Use the [two trines](turncut-proof.md) and the [same trusted-input model](separatecut-proof.md). Test the null of at least $c=1/16$ classical-only probability at the mixed input, conditional on any previous history. Individual device branches are hidden. A single decoder seeing all three settings can achieve this share on every preparation for the ideal channel. Separated readers share only resources allowed in 50E. Independent preparation and question control with no side channels is essential.

## Overlap

[Steerable weight, Eqs. 4–6](https://arxiv.org/pdf/1311.4590#page=2) ([published](https://doi.org/10.1103/PhysRevLett.112.180404)) optimizes the unsteerable fraction of an assemblage. [Tavakoli, Eq. 2 and Lemma 1](https://arxiv.org/pdf/2308.15356#page=2) ([published](https://doi.org/10.1103/PhysRevLett.132.070204)) treats imprecision in trusted measurement operators through fidelity. Here the trusted *preparations* are qubit states in spherical caps, and the targeted resource is a conditional nonsignalling branch. [Elkouss and Wehner, Eq. 20](https://arxiv.org/pdf/1510.07233#page=5) ([published](https://doi.org/10.1038/npjqi.2016.26)) derive the binomial tail for a bounded conditional win probability. Use its complement. [Converting Bell scores to games](https://doi.org/10.22331/q-2020-10-28-353) is established. The geometry determining a conservative payoff for these settings needs a separate argument. Indexed backward and forward coverage is incomplete.

## Freeze before calculation

Allow infidelity up to $\sin^2(0.5^\circ)$ for each tested input, permitting all three Bloch components. First derive a valid correction for the angular coverage of the two trines and for their zero-sum step. Compare direct trace-distance subtraction. Sample one of the 48 tests with probability proportional to its corrected nonnegative coefficient. Score one on the specified answer or **any missing record**. Predeclare 250,000 launches, one lower-tail test at 0.04 plus 0.01 reserved for calibration. Seek at least 90% power at ideal rates. Report calibration cost, IID power with additional misses, common phase shifts and random signs as a broken control. Do not claim the power is uniform over all imperfections. Check the critical tail independently within $10^{-10}$ and simulate validation batches without treating them as experiments.

## Queries

~~~text
1 broadcast steering inequality optimal number input settings finite equatorial qubit trine steering robustness detection noise analytic bounds steering weight 2026
2 site:arxiv.org steering weight distance classicality qubit input trusted nonsignalling optimal settings steering fraction concentration statistical P value
3 site:arxiv.org finite sample steering witnesses optimized sampling coefficients quantum verification statistical strength channel certification randomized games binomial test
4 site:arxiv.org no signalling assemblage local content weight channel steering qubit prepare measure broadcast incompatible quantum memory postmeasurement information 2026
5 site:arxiv.org optimizing Bell inequalities ratio white noise local fraction steering finite number measurements robustness applications heralded steering game coefficients experiment
6 site:arxiv.org Bell inequality nonnegative weights conversion nonlocal game probability of success optimal game Araújo finite statistics
7 site:arxiv.org fewest trials Bell inequality game Elkouss Wehner p value Bernoulli memory
8 site:arxiv.org robust prepare measure dimension witness trusted preparations imperfections side channels trace distance steering bound qubit calibration errors 2026
9 site:arxiv.org imperfect trusted quantum inputs quantum steering imprecision fidelity robust witness systematic error qubit measurements Tavakoli bound
10 site:arxiv.org robust semi device independent prepare and measure experiment imperfect preparations fidelity lower bounds probabilities quantum overlap coherent state confidence measurement errors trusted inputs 2026
11 site:arxiv.org angle quantum fidelity arccos probability inequality measurement quantum speed limit Landau Pollak inequality Bhattacharyya distance bound arbitrary effects
~~~
