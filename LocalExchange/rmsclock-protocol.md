# 75P · Does a limit on energy spread suffice for one fixed drive?

1 January 2027 UTC · [Source 82b078e3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/82b078e3278d71e3e1f351d431438b74b6f0366c) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Test the same three interrupted readings and arm endpoints as [75O](staticturn.md). Drop the bound on occupied frequency range. Keep one constant drive on each realization. Assume only the mean over launches of the energy variance within each launch is at most one in scaled units. Seek a certified ceiling below .600 and, if possible, .424264. Allow arbitrarily large hidden systems and energy tails.

* [Manos, Weilenmann and Navascues, Timed demolition measurements, Eq. (13), §III E, Eqs. (82)–(87)](https://arxiv.org/pdf/2507.06912#page=12), arXiv v2, 4 March 2026, already give a converging hierarchy for timed data with bounded energy variance. Their measurement effects are unknown. Here all three signs act on the same two arms and satisfy a known linear relation and Pauli algebra. A short, independently checkable certificate for this particular score is the target. Their Eq. (14) and [Jones et al., Eq. (8)](https://arxiv.org/pdf/2506.14526#page=4), [published version](https://doi.org/10.1103/bnrq-sp5w), describe the simpler two-time restriction.
* [Smolić, Spectral measures and sharpness of quantum speed limits, Eq. (8)](https://arxiv.org/pdf/2611.05462#page=3), arXiv, 3 November 2026, uses the Fourier representation of a survival amplitude. This identity is standard spectral theory. [Recent mean-energy work](https://arxiv.org/abs/2608.22658), arXiv v3, 25 December 2026, treats a different resource.
* Followed the previous search on measurement timelines, clocks, cutoffs and coupled modes with the variance, stability and spectral-measure searches below. Public papers and index records only. Coverage of subsequent work is incomplete. No claim to priority.

## Checks fixed before computing

Use a constant generator with the same arbitrary partner as in 75O and no cutoff. Either exhibit a counterexample with explicit energy weights and dynamics or give an upper bound for all permitted energies. Try the small matrix inequality obtained by treating the overlaps of the five time samples as Fourier moments. Require a check of the whole real frequency axis, independent of optimizer success. Test the certificate with an analytic transfer and a wide spectrum at fixed variance. Check direct propagation against spectral phases and endpoint constraints to $10^{-8}$. Include the switched model and an over-budget control. Retain loose bounds and failed comparisons.

One prospective test uses $a=.30$, 16,384 independent launches per setting, .001 scaled timing error, residual probability bias .003 and one-sided risk .001. Record all trials and loss flags and include calibrated endpoint leakage, aiming for an average wrong-arm probability below $10^{-4}$ at each endpoint. Generate 20,000 independent synthetic experiments per control, including adverse bias, seed 75016. This test would constrain the stated autonomous apparatus. It cannot certify a fundamental action unit.

## Search log

~~~text
"Timed demolition measurements" variance "energy uncertainty" semidefinite program measurement statistics Navascues derivatives multiple times
"energy variance" "time series" quantum speed limits multiple times higher moments Mandelstam Tamm saturation stability geodesic
stability Mandelstam Tamm bound near optimal state transfer spectral measure quantitative closeness geodesic quantum uncertainty
"orthogonalization time" variance spectral moments "Mandelstam" qubit higher dimensional observable distinguishability autonomous speed limit
quantum speed limits expectation value without bounded Hamiltonian energy variance multi-time measurements moment problem Gram matrix sine fidelity observables
"quantum speed limits" simultaneous constraints several times energy variance projective speed orthogonalization positive definite functions trigonometric inequalities 2026
~~~
