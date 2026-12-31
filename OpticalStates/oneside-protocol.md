# 44R · One-sided setting dependence for the singlet

30 December 2026 UTC · [Source 6c6285e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6c6285e3419d655a0db49715b325564a3f4769bf) · [Plan](../RESEARCH_PLAN.md)

## Screen

For independent uniform analyzer directions $X,Y$ and a factored classical response given a shared variable $\Lambda$ with law depending on $X$ only, ask for the least $I(X;\Lambda)$ consistent with the full singlet table. Check equality cases with [44M](lean-proof.md). Separate two-valued settings, continuous directions and imperfect visibility. No communication or dependence on $Y$ is allowed in the factorization. Dependence on $X$ is an explicit departure from measurement independence.

* [Degorre, Laplante and Roland, Theorem 4](https://arxiv.org/pdf/quant-ph/0507120#page=4), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.72.062314) give the density biased by absolute projection. [Barrett and Gisin, p. 4](https://arxiv.org/pdf/1008.3612#page=4), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.106.100406), and [Banik et al., Eq. (15) through the discussion after (17)](https://arxiv.org/pdf/1204.3835#page=6), [J. Phys. A](https://doi.org/10.1088/1751-8113/45/20/205301), give the .28-bit example. Their variational distance results do not directly optimize mutual information over all directions. [Hall and Branciard, one-sided calculation pp. 8–9 and discussion p. 14](https://arxiv.org/pdf/2007.11903#page=9), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.102.052228) distinguish the sharp CHSH problem and the known singlet upper bound.
* [Montina and Wolf, Corollary 2, Eq. (34)](https://arxiv.org/pdf/1312.6290#page=8), [New J. Phys.](https://doi.org/10.1088/1367-2630/18/1/013035) already connect nonlocal capacity of maximal entanglement to the corresponding channel cost minus one per qubit. See also [their lower-bound paper](https://arxiv.org/abs/1401.4126). Treat the reduction itself as prior. Test a continuum proof for the specified prior, measurable records and correlations alone. The additional question is how much freedom remains in the equality model.
* The visibility threshold for projective Werner correlations already has a [Grothendieck formulation](https://doi.org/10.1103/PhysRevA.73.062105). See [Designolle et al., Eq. (4)](https://arxiv.org/pdf/2302.04721#page=4), [Phys. Rev. Research](https://doi.org/10.1103/PhysRevResearch.5.043059) for a certified local range. Do not infer the mixed answer by equality in the ideal reduction. Searches included subsequent work and citations. Manuscripts and indexed passages were used where needed. No priority inference.

## Comparison

* Standard two-qubit singlet with outcomes $A,B=\pm1$ predicts zero means and $E[AB|x,y]=-x\cdot y$. Compare a classical simulation with setting-independent shared directions, the published biased model, and a broken model with detectable dependence of an unconditional marginal on the remote setting. Analyze randomized outputs and free auxiliary variables. Check noisy visibility against a construction and a lower bound, keeping any gap.
* Compare direct spherical averaging and Monte Carlo at multiple resolutions. Hold out noncoplanar pairs, $\pi/3$, the CHSH settings, .95 visibility and deliberately reflected signs. Verify all four frequencies and local marginals separately. Aim for $10^{-7}$ on resolved integral identities and six marginal standard errors plus .001 for stochastic checks.
* A single proposed decision uses the finite 128-direction grid in 44O, all events and a .002 absolute error budget on the binary disagreement probability. Seek size and miss below .01 against one-sided information at most .05 bits. Keep raw local times and flags. Never condition on coincidences. The conditional resource is not directly observable.

## Queries

~~~text
1 site:arxiv.org exact minimum measurement dependence information one-sided singlet full table .279 bits Gisin Banik communication Bob all settings one party 2026
2 site:arxiv.org Hall Branciard singlet one-sided dependence mutual information optimal cost full measurement sphere one-way 2025 2026 0.28 bits
3 site:arxiv.org classical simulation singlet one bit one sided dependence channel capacity Degorre Laplante Roland conditional rejection sampling bits
4 site:arxiv.org comparison classical simulation qubit singlet correlations asymptotic nonlocal capacity plus one bit exact projective channel Montina equivalence
5 site:arxiv.org 0.27865 nonlocal capacity lower bound asymptotic communication complexity correlations qubits Montina singlet minimum upper Shannon Werner states
6 site:arxiv.org Bell inequality information lower bound measurement setting dependence mutual information local hidden variable one party all measurements relaxed no-signaling sharp bound CHSH
7 site:arxiv.org Gisin Werner projective visibility local model 0.6875 Grothendieck correlation 2026 exact dimension 3
8 cost of one-sided measurement dependence singlet correlations constrained information hidden-variable minimum 0.279 mutual information simulating qubit same result
9 site:arxiv.org Montina Wolf nonlocal capacity relation quantum channel communication asymptotic capacity maximally entangled noiseless qubit lower bound 0.238 bits
10 site:arxiv.org nonlocal capacity asymptotic 0.279 bits singlet 0.238 Montina 1.28 projective correlation lower bound infinite axes simulation one-way
11 site:arxiv.org improved local model Werner 0.6875 Designolle Iommazzo Grothendieck constant 3 2026 from Bell inequalities
12 site:arxiv.org singlet one sided measurement dependence optimal 0.28 mutual information Banik Gisin Hall arxiv all projective correlations one-sided measurement-dependence 2025 2026 free will
13 site:arxiv.org classical information cost of nonlocal correlations singlet mapping perfect anticorrelations exact equality 1 bit Montina asymptotic cost
~~~
