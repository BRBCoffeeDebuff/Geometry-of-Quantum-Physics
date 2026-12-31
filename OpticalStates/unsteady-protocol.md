# 57Y · Can internal fluctuations counterfeit the common amount?

31 December 2026 UTC · [Source 1c5b9ce](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1c5b9ce66e5c0ab5850bce84a174cb0bfed7a182) · [Plan](../RESEARCH_PLAN.md)

## Smallest question

In [57X](commonheight-proof.md) replace deterministic readings in the occupied subspace by a uniform upper bound $\sigma$ on their standard deviations. Keep the same complex ray space, exact zero outside that subspace, positive fixed total, nonnegative outputs, consistency under completion and access to all bases. Can an order-one difference of aligned **means** persist as the noise tends to zero while one balanced output still reaches half the mean per full mode? Seek an explicit inequality tending to the exact one as $\sigma\to0$, or give a counterexample. A result requiring multiple empty modes must say so. Check whether subtracting the input variance alone suffices.

## Nearby work and distinction

* [Gleason (1957)](https://doi.org/10.1512/iumj.1957.6.56050), as stated in [Wallach, Theorem 1](https://arxiv.org/pdf/quant-ph/0002058), gives the positive frame representation. Wallach, Theorem 2 (Contemporary Mathematics 305, 2002), uses the set of product vectors with factor dimensions at least three. [Lebl, Shakeel and Wallach](https://arxiv.org/pdf/1701.06069) follow up on product bases. Here one output fixes a complementary space. There is no product assumption. The [57X literature record](commonheight-protocol.md) covers the variance bound with deterministic full readings.
* [Semenov, Turchin and Gomonay, Phys. Rev. A 78, 055803 (2008), corrected version, Eqs. 12–13](https://arxiv.org/pdf/0710.4949#page=3) at zero noise counts give photocount variance equal to squared efficiency times input variance plus efficiency times inefficiency times mean input photon number. This is the ordinary comparator with number statistics supplied. [A subsequent photon-number study, Ref. 33](https://arxiv.org/pdf/2112.07028#page=15) cites that calculation. [Patri et al., Phys. Rev. B 114, 055117 (2026), Eq. 1](https://arxiv.org/pdf/2509.25322#page=2) weight separate spinon and holon noises by squared resistive fractions in an electronic transport model. Neither model posits the operational family tested here.
* [Kunjwal and Spekkens, Phys. Rev. A 97, 052110 (2018), Eq. 18](https://arxiv.org/pdf/1708.04793#page=5) bound source and measurement correlation under universal noncontextuality. This question only imposes consistency of actual output laws on overlapping settings. No hidden assignment to all the settings is required.
* December 31 UTC. Searched article metadata, full-text search, accessible manuscripts, references and citing work on frame functions and measurement noise. Coverage of subsequent papers and non-indexed literature is incomplete. No matching distribution-free comparison found in the examined sources. This does not establish priority.

## Comparison before testing

The record is the entire nonnegative vector in linear units, including every zero. A deterministic wave gives power in each output and zero variance at fixed input. A classical mixture adds fluctuations. A filled fermion reference gives the projection determinant law with zero aligned fluctuations and maximal balanced spread. A fluctuating choice of occupied orbitals or a bunched pair can defeat exact steadiness. Allow the noise to come from the preparation and conserved redistribution, separately from electronics or losses. Never infer an action scale from the chosen total.

Use two full modes first. Examine mixtures of waves, full and partial projection occupations, and changed complementary bases. Challenge the uncorrected inequality, subtract the input contribution and recheck, then compare any repaired statement with constructions. Test balanced mixing and 70/30, variable noise tending to zero, global rescaling, complex rotations and one blank at higher rank. Use direct event sums or independent number-state expansion. Freeze seed 55725 and numerical tolerance $10^{-9}$. Reject a candidate for one admissible counterexample. Keep analytic necessity distinct from numerical examples. Specify a one-comparison finite-precision design or identify the missing observable.

## Queries

~~~text
1 quantum Gleason theorem noisy frame functions joint probability distributions conserved measurement outcomes covariance orthogonal subspaces approximate detector variance
2 partition noise nonuniform illumination unitary mixing variance covariance shot noise identity multiple channels charge conservation input fluctuations splitter
3 mixed fermion modes number covariance inequality bounds fluctuations quantum occupation basis noncontextual Gleason pair probabilities
4 two-point frame function Gleason orthogonal pairs noncontextual real state space variance extension characterization quantum probability 2026
5 quantum optics unbalanced input fluctuations moment inequality beam splitter variance conserved total maximum shot noise bound
6 Gleason orthogonal measurements noisy hypotheses frame functions robust theorem probability joint extension 2025 arxiv
7 site:arxiv.org frame functions conditional Gleason joint effects probability compatibility covariance measurement sequences positivity orthogonal rays
8 site:arxiv.org shot noise covariance current splitter multi-terminal conductors non-equilibrium input correlation matrix fermions partition Blanter Buttiker
9 site:arxiv.org photon beam splitter photon statistics noise excess Mandel Q transmitted reflected covariance formula number variance
10 site:arxiv.org joint probability Gleason orthogonal bipartite product bases frame functions unentangled Wallach
11 beam splitter partition noise photon number theory fluctuations input transmitted reflected covariance variance equation binomial thinning expression experimental shot noise conservation photons
12 site:arxiv.org photon counting statistics photons Fano factor binomial detection variance noise photon number n eta^2  Mandel
13 site:arxiv.org 'Gleason' theorem conditional operator probabilities frame functions conditional states joint events conditional probability projectors Gleason theorem derived Born
14 site:arxiv.org 'Robust' Gleason's theorem noisy frame measurement statistics orthogonal noncontextual stability 2026
15 site:arxiv.org noncontextual photodetection conserved amounts joint frame functions orthogonal rays covariance reverse loss splitter thinning shot noise quantum detector bounds
16 site:arxiv.org variance partitioned current fermions input fluctuations output covariance beam splitter shot noise mixing occupation fermionic Hong Ou Mandel noise identical statistics 2025 2026
17 site:arxiv.org positive bilinear forms joint probabilities orthogonal vectors Gleason theorem product unentangled function POVM conditional Wallach references
18 site:arxiv.org semenenov "Detection of quantum light in the presence of noise" statistics photocounts variance 2025
~~~
