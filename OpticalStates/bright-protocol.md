# 39E · Can rare bright classical pulses hide the discrepancy?

29 December 2026 UTC · [Source cd3014a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cd3014a03ebfd57bae59f6a16958b1d591e2aab5) · [Fixed action](smooth-proof.md)

## Originality screen

Allow an arbitrary joint classical distribution of wave action and phase, keeping initial receiver momentum zero, and first constrain only mean action. Is a classical half-step possible as often as the existing 39B quantum benchmark? Can the instrument instead test a bounded tail probability? This comparison concerns a specified canonical wave and receiver, with independently calibrated response.

* [39D](smooth-protocol.md) credits the single-wave reduction to established plasma mechanics and the contrast with recoil to previous work. The starting action in that comparison was fixed. Applying the first-passage inequality with another wave amplitude is a small extension, with Markov's inequality giving a conventional first-moment bound.
* [Rigovacca et al., PRL 2016](https://doi.org/10.1103/PhysRevLett.117.213602), [classical bound and Eq. (15)](https://arxiv.org/pdf/1604.07588#page=3), constrain intensity correlations. [Sperling et al., PRA 2017](https://doi.org/10.1103/PhysRevA.96.013804), [Eq. (13)](https://arxiv.org/pdf/1701.07642#page=4), and [Bohmann et al., PR Research 2019](https://doi.org/10.1103/PhysRevResearch.1.033178), [Eq. (4)](https://arxiv.org/pdf/1905.12645#page=2), treat multiplexed measurements of optical nonclassicality. Their positive optical mixtures and measurement hypotheses differ from a necessary input energy for one specific classical momentum change. Do not claim detector independence here.
* [Bahadur and Savage, Ann. Math. Stat. 1956](https://doi.org/10.1214/aoms/1177728077), nonexistence results for inference on means, motivate trying a rare-contamination example. Treat the impossibility of a uniform nontrivial upper mean limit without tail restrictions as known. Check whether it actually obstructs the proposed test. Search was limited to available indexed, preprint and abstract material, with no priority inference.

## Frozen test

1. Keep $q=0$, $g=1/128$, initial pitch $r=-1/4$ and the matched linear ramp of 39D. Use a first crossing of $d=1/4$ as a necessary condition for the final $k\ge1/2$ indicator. Allow arbitrary phase conditional on nonnegative input action $J$. Try mean at most one. Compare with just the [previous quantum prediction](chirp-data.csv) at zero offset, without reinterpreting a random classical intensity as a photon property.
2. Primary finite proposal uses independent random assignment of identically prepared launches either to the receiver or to an energy monitor. Score a receiver crossing at the end and a monitor flag above 2.5 initial energy units. The monitor is a separate, destructive check with three or more quanta in the ideal number measurement. Define the contrast as receiver rate minus monitor rate. Use threshold 0.25, total adverse bias in that difference at most 0.04, and 0.01 for the sum of two one-sided decision errors. If a classical bound, a viable calibration or a gap fails, document the failure. Do not demand a finite upper mean estimate if the monitor suffices. Consider clipping, source drift, heavy tails and monitor blindness.
3. Check inequalities by a separate level-set calculation, phase sampling and two forms of the classical equations. Try bright actions below and above the necessary cutoff, a dark input, an energy-phase correlation, an offset or coupling error and an adversarial distribution. Require $10^{-9}$ agreement on resolved crossing thresholds. Test numerical convergence of classifications separately from extreme phase sensitivity. No new statistical decisions for diagnostic variants.

## Search ledger

~~~text
n10024  classical wave energy distribution rare large pulses response threshold single photon detector lower bound nonclassicality energy constraints semidefinite Markov inequality photon anticorrelation experiments
n10025  classical single particle wave self consistent capture resonance threshold autoresonant adiabatic monotonic frequency variation upper bound initial wave action momentum gain integrated work
n10026  nonclassicality witness classical stochastic radiation models mean optical power measured energy detector response optimized distribution moment bounds photodetection
n10027  classical stochastic wave detector energy threshold probability upper bound mean energy rare pulses classical single photon nonclassicality measurement semiclassical light
n10028  sharp bounds probability generalized moment problem Markov inequalities radiation classical stochastic optical energy response photodetector
n10029  single wave Hamiltonian momentum capture initial wave action phase threshold monotone detuning plasma Tennyson scaling trapped particles
n10030  finite sample impossible upper confidence bound mean nonnegative distributions unbounded tail Bahadur Savage theorem construction rare outlier 2026
n10031  inequality Markov upper bound probability photon statistics nonclassical state classical coherent state mixture upper bound single photon at fixed mean 1/e
n10032  pulse energy nonclassicality bound classical probability response no click detector efficiency sub Poissonian coherent state quantum mechanical absorber single photon input energy measurement
n10033  Bahadur Savage nonexistence certain statistical procedures nonparametric problems 1956 DOI Theorem 1 mean upper confidence interval
n10034  bounded mean testing quantum measurement statistics calibration classical pulse energy threshold adversarial fair sampling nonclassicality detector independent witnesses calibration randomly split launches intensity nonlinear response
n10035  classical light detector measurement independent bound click probability on brighter pulses singles laser settings comparison monitor energy thresholds nonclassicality optical fields photon number witnesses single detector 2026
n10036  detector independent verification quantum light correlation inequality sub multinomial criteria calibrated energy threshold compare bright pulse probability classical source 2026
~~~
