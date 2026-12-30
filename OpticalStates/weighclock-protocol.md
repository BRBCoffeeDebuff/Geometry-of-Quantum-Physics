# 52C · Can a good six-phase score force a narrow band of total order?

30 December 2026 UTC · [Source 46d02b7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/46d02b70e807cc7262403c43a0fd79edb9cd209b) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and assumptions

Invert [52B](insideclock-proof.md) for the same switched phase receiver. Charge the total $K=Q+R$ at the input. Keep the three signal orders, but let the reference have **any nonnegative spectrum**, including continuous bands and unknown offsets. A conserved total means commutation with all its spectral projections. Assess how small the probability of $2\le K<2+w$ can be given an all-launch error, a signal mean cap and an upper bound on the mean of the total clipped at $2+w$. Start with $w=1$, signal cap 0.5 and clipped cap 2. Test exact mass at two and the limit of narrower windows. A common clock shift is unobserved. Compare with a direct measurement of total order, a monitor alone, a mean with no interference constraint, and a drive that leaks phase. No inference about a detector payment is allowed without a separate argument.

## Closest results

[51G](countback-proof.md) already uses a clipped count with a continuous sign task to infer one photon. That argument charges photons in both arms with signed phase slopes, a different signal space and reward. [52B](insideclock.md) solves a forward three-order problem. [Van Himbeeck et al.](https://doi.org/10.22331/q-2017-11-18-33) give the bounded-observable framework. [Prepare-and-measure scenarios with photon-number constraints](https://doi.org/10.1103/glty-kkbp), [Fig. 1 and the discrimination example](https://arxiv.org/pdf/2412.13000), study sector constraints and discrimination. [Benchmarking single-photon sources](https://doi.org/10.22331/q-2022-12-13-875), [Eqs. 7 and 28](https://arxiv.org/pdf/2112.11370), use detector coincidences. [A 2026 preprint, Fig. 1](https://arxiv.org/pdf/2608.27357#page=3) addresses adversarial randomness. Here the input statistic is an energy window for a possibly nondiscrete spectrum and the readout has two compatible order constraints. These examples and indexed forward searches do not establish novelty.

## Checks declared before calculation

Derive a distribution-free bound. Seek tight adversaries with real offsets, deterministic orders, missed sectors and unbounded tails. Independently solve numerical allocation problems at widths 1, 0.5, 0.1, holding out 0.037 and off-target weights 0.23 and 0.79. Require optimum errors within $10^{-7}$. Test exact equality separately from a near optimum. For a prospective instrument use one target window and an independent monitor with bounded outcomes. Include calibration uncertainty, a sample-size calculation and an explicit comparator under the same resource assumptions. Numerical grids are never trials.

## Queries

~~~text
1 phase estimation self testing entanglement photon number fixed total number certification average energy unwanted number sectors optimal interference robust tritter
2 site:arxiv.org certification fixed total number with energy constraints prepare measure self testing mean photon number coherence probability single photon variance dimension phase guessing
3 site:arxiv.org robustness quantum state verification spectral gap self testing fixed particle number GHZ energy bounded phase estimation converse distinguishability cost constraint variance-free photon statistics
4 site:arxiv.org single photon purity certification by interference phase visibility mean photon number lower bound fixed total probability without photon counting number sector interferometry
5 site:arxiv.org robust self-testing sub-Poissonian distribution Fock probabilities mean energy constraints receiver agnostic semi-device-independent prepare measure 2026
6 site:arxiv.org phase sharpness fixed total optimal state certification self testing coherences modes quantum resource theory U(1) covariant pure state robustness quantum reference frames 2026
7 site:arxiv.org photon number constraints prepare measure 2412.13000 state discrimination dimension witnesses photon number average statistics 2026 bound probabilities
8 site:arxiv.org Fock state population certification lower bound from limited measurements photon number 2 average phase shift steering multiphoton witness quantum optics certification
9 site:arxiv.org robust self testing phase kick qudit phase shift unitary discrimination energy constraints tight certificate number occupation 2026 prepare measure
10 site:arxiv.org nonclassicality single photon sources lower bound two photon probability autocorrelation measurement loss threshold detectors Fock states calibration
~~~
