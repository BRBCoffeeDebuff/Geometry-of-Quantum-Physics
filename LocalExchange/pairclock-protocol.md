# 75F · Can the same two analyzers check timing without knowing which clock leads?

1 January 2027 UTC · [Source 59f01324](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/59f01324383f6116a2215c471733e0b3e8656091) · [Plan](../RESEARCH_PLAN.md)

## Screen before calculation

Use two independent launches stopped at the same randomly chosen local angle. Use the same randomly chosen Pauli product on both launches, recording the two binary products separately. Compare with a swap measurement. Seek an equivalence between low disagreement of products and a single repeatable monotone clock, with a quantitative error for imperfectly matched angles. Remove the fixed lead of [75E](turnjitter.md).

* [Ekert et al., Eq. (2)](https://arxiv.org/pdf/quant-ph/0203016#page=2), [Phys. Rev. Lett. 88, 217901](https://doi.org/10.1103/PhysRevLett.88.217901), and especially [Schwarz and van Enk, Eqs. (2)–(3)](https://arxiv.org/pdf/1102.4560#page=1), [Phys. Rev. Lett. 106, 180501](https://doi.org/10.1103/PhysRevLett.106.180501), already compare pairs using overlap and detect source drift. Independent preparations matter. There is no new swap principle.
* [Elben et al., Sec. on purity estimation](https://doi.org/10.1103/PhysRevA.99.052323) use correlations between repeated randomized measurements. See also the [randomized measurement review](https://doi.org/10.1038/s42254-022-00535-2). The present restriction to two real quadratures permits a direct version on a small state family. The question concerns stability in clock angle under monotonicity, a discontinuous clock response and shared schedule noise.
* Searches included drift, purity tests, common phase fluctuations, two-copy comparison, overlap estimation and phase spread. Public papers and some search abstracts only. No priority claim. No test of an unmeasured trajectory is implicit.

## Comparison

Use $ZZ$ or $XZ$ with fresh equiprobable choice for each **pair** of launches. Use a fresh uniform Alice angle per pair, the same angle on both launches except for calibrated deviations at most .005 radians each. Alice and Bob can overtake, wait and catch up while individually advancing from 0 to $\pi$. Assume ideal real rotations and Bell input as in 75D. Include fixed smooth schedules, a sharp wait, the lead reversal from 75E, independent rare waits, correlated waits and mismatched sampling. Retain the same setting on both launches and test the wrong choice as a control.

Compare matrix probabilities and a direct swap calculation, exact extremal samples and simulation. Use absolute tolerance $10^{-8}$ on analytic examples and .006 on 150,000 independent pairs per simulated control. Test a held-out irregular schedule and sensitivity to a small angular error. One primary rejection for 8,192 independent pairs with .01 additional absolute error on the event probability including misses, one-sided Hoeffding level .001, 20,000 replicates, seed 75006. Reject fixed timing for excessive product disagreements. Count every pair, including missing records as zero successes, and keep their individual timestamps. Any attribution to jitter needs independent calibration of other sources of mixedness and basis misalignment.

## Search log

~~~text
direct measurement of purity two copies swap test experimentally overlap two qubit state Bell analyzer Ekert Filip 2002
local swap test many body purity Bell two copies product of parity singlet overlap experiments quantum interference entangled pairs
"purity" randomized measurements same setting repeated trials shared phase noise randomized state verification sine cosine moment estimator arxiv
test phase diffusion purity correlated noise two successive photons Hong Ou Mandel temporal drift distinguishability common jitter
"two-copy" purity estimation sample complexity optimal pure vs mixed unknown orthogonal subspace projection Schur Weyl independent states
monotonic clock repeatability two qubit swap phase lag synchronization randomized angles phase distribution overlap 2026 distinguishability
sequential swap testing drift time varying Bell states independent copies failure purity estimation source instability quantum tomography Van Enk Blume-Kohout
randomized measurements local purity estimating qubit state two Pauli X Z sample complexity 2025 2026
site:arxiv.org "overlap" Ekert direct estimations nonlinear functionals density operator controlled swap Eq
site:arxiv.org "Detecting drift" quantum sources swap measurements van Enk purity drift time averages
site:arxiv.org "purity" Bell sampling measurement two copies transversal swap parity local singlets estimation sector lengths
site:arxiv.org "ancilla-free" destructive swap test Cincio algorithm states overlap
site:arxiv.org "compare" unknown pure quantum states different antisymmetric optimal Barnett Chefles
V statistics repeated randomized measurements estimating purity qubits unitarity Elben same basis randomized measurements correlations Eq 2019
"swap" "purity" correlated pairs shared loss common phase fluctuations randomized measurement identical basis copy assumptions phase drift
average squared phase distance monotone functions bounded variation translation inequality phase noise clock misalignment indistinguishability measurements
sharp stability circular variance bounded arc variance squared distance circular mean angle resultant Cauchy phase distribution
~~~
