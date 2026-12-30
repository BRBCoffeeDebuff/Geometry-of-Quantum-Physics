# 52U · Can two experiments save trials by keeping a dark output dark?

30 December 2026 UTC · [Source e7788a9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e7788a9333f48e6089aa19146ab44b04d100e535) · [Plan](../RESEARCH_PLAN.md)

## Comparisons before calculation

Target the same population as [52S](clockwindow.md) with $d=.1$. Retain a physical independent reference and one controlled turn on a fresh copy per launch. Use the [one-turn law](shortclock-proof.md). First check the relative wave on 12,000 launches with no common turn. Separately check the common order alone on 3,000 launches. The two tests must **both** reject weights at most .95, with conditional size .025 per required test and .025 reserved for joint calibration failure. Allow .0005 total probability bias per test including missing records. Require power .9 for the joint rule at the centered pair. Keep a failure if the registered allocation is insufficient. Compare the joint one-bit test in 52T, a broken implementation that accepts either, and preparation drift between the two tests.

Keep total-order shifts arbitrary. Seek the leading sample cost as $Ld\to0$ at fixed error probabilities in the ideal comparison, and try a lower bound against any sequence of one-query control measurements on independent preparations. Consider both signs of the unknown shift as a single adversarial preparation. Distinguish a coherent repeated query from a fresh launch.

## Screen

* [Choi et al., the probability immediately after Eq. 1](https://arxiv.org/pdf/2009.04092#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.127.040505), give the same conditional phase test in a rodeo cycle. See the [experimental realization](https://doi.org/10.1140/epja/s10050-024-01373-9). We do not condition on passing previous bits.
* [Pallister et al., verification and Theorem 1](https://arxiv.org/pdf/1709.03353#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.120.170502), and [this review](https://doi.org/10.1002/qute.202100126) give relevant verification theory. A perfect acceptance probability on the target changes the sampling cost.
* [Sacchi, Pauli channel discrimination](https://doi.org/10.1088/1464-4266/7/10/018), [abstract](https://arxiv.org/abs/quant-ph/0506072), and [adaptive discrimination](https://doi.org/10.1038/s41534-019-0162-y) are adjacent to the lower-bound construction. Our scope is a restricted common-phase query with no direct access to the source labels. All of these are standard quantum mechanisms. The classical wave phase response alone gives no output bits. No novelty claim.

## Checks

Check the direct two-branch density matrices for coherent controls including correlations with a reference qubit, a wrong two-sided mixture and an explicit calibration floor. Compare small and held-out angles, including $Ld=.007$ and .9. Seed 5221. Require $10^{-9}$ absolute agreement. Compute one-sided binomial tails directly and refine the analytic short-duration limit separately.

## Queries

~~~text
1 quantum overlap ground state verification randomized Hamiltonian evolution spectral gap Bernoulli phase estimation one sided quantum verification sample complexity non destructive test
2 site:arxiv.org quantum state verification one sided spectral gap verification operators fidelity sample size optimal zero failures phase random Hamiltonian controlled time
3 site:arxiv.org detect energy eigenstate with randomized unitary evolution verify energy bound probability cosine Rodeo algorithm phase estimation Gaussian
4 site:arxiv.org quantum eigenstate verification randomized time evolution targeting eigenvalue with spectral resolution probability measurement one ancilla 2026
5 site:arxiv.org distinguish small dephasing channels from identity discrimination error optimal one qubit channel hypothesis testing diamond norm dephasing Pauli adaptive
6 site:arxiv.org phase estimation unentangled quantum phase detection small unknown shift angle lower bound two alternatives single shots amplitudes fidelity 2025
7 site:arxiv.org Rodeo Algorithm Choi projection average success probability controlled unitary time equation cos squared random time eigenstate
8 site:arxiv.org state verification optimal Pallister Linden Montanaro gap target state verification operator sample complexity quantum states 2025
9 site:arxiv.org distinguish Pauli dephasing channels adaptive error optimal discrimination identity dephasing mixture probability Pauli noise
~~~
