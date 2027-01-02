# 60U · Can a choice of signs certify both a single pair and contamination by extra photons?

31 December 2026 UTC · [Source 54c00e91](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/54c00e91b0804f97b69474a1e0f06a679ff62ca6) · [Plan](../RESEARCH_PLAN.md)

## Screened question

Use the three-axis threshold readout of [60T](handed.md) on arbitrary optical inputs with two modes in each lab. Restrict to fixed corresponding axes and choose a sign convention in advance. Bound the joint one-photon-per-lab Bell projection for reversed orientation. For preserved orientation bound the probability of at least three photons in one lab with the other lab nonempty. Check tightness including vacuum. Distinguish the state after common losses from the emitted state.

## Prior results

- The sign-preserving ceiling with **one qubit partner** is already implicit in [Gittsovich et al., Eqs. 40–43 and Appendix D](https://arxiv.org/pdf/1310.5059#page=11), [PRA 89, 012325](https://doi.org/10.1103/PhysRevA.89.012325). In their Choi test, after a change of Pauli convention, the minimum eigenvalue of $(I-\lambda\sum_i D_i\otimes\sigma_i)/4$ is nonnegative for $\lambda=2/3$. Eq. 42 gives the three-photon obstruction. [60T's prior screen](handed-protocol.md) covers the local three-axis operators and threshold squashing literature.
- [Kueng and Gross, Theorem 2 and Corollary 1](https://arxiv.org/pdf/1510.02767#page=2), arXiv preprint, give the stabilizer 3-design result. Its one-qubit case is the octahedron. The spin coupling spectrum and Bell projection are textbook identities. Remaining task is to connect the design to the **two arbitrary optical partners**, both orientations, and tight unconditional sector probabilities. Limited searches and citation checks, no claim to priority.

## Tests

Check spectral bounds by explicit bosonic projectors on all nonvacuum sectors through $(8,8)$, plus unequal larger sectors. Compare the third moment to direct sums, preserve all equality cases and a loss counterexample, and hold out random orthogonal recombinations and a distant sector. Fail for excess above $10^{-9}$. Address both finite trial tests as one family.

## Search log

~~~text
site:arxiv.org optical multiphoton detection witness non-positive reconstructed density matrix qubit polarization threshold detector non physical squashing map eigenvalue negative GHZ three photons
site:arxiv.org squashing map six state optical multiphoton photon number witness entanglement nonphysical tomography n photon bound Choi map eigenvalues three Pauli measurements polarization
site:arxiv.org squashing map six state noise bound maximal eigenvalue negative n photons coherent state octahedron Pauli correlation spectrum
site:arxiv.org spin coherent octahedron angular momentum symmetric products projector linear dependence threshold polarization photon number maximum eigenvalues Gram matrix Pauli states
site:arxiv.org witness photon number beyond one photon using polarization threshold measurements dimension witness tomography multi-photon weight estimating three Pauli observables
"squashing" "negative eigenvalue" six-state 3-photon threshold detector map sharp bound 2025 2026 Moroder Beaudry
site:arxiv.org 6-state measurement squashing photons octahedron complementary polarization symmetric states reduction noise 1/6 universal squashing model
site:arxiv.org octahedron spherical design three-design six states qubit mutually unbiased bases projective t design Clifford POVM octahedral
site:arxiv.org entanglement witness single photon fraction lower bound polarization threshold arbitrary multiphoton fidelity one pair Stokes tomography spontaneous parametric source experimental bound Bell state overlap
site:arxiv.org threshold polarization detector measurements single pair contribution estimate squashing multi photons fidelity n photon subspace six-state entanglement verification counting loss 2025 2026
site:arxiv.org "squashing" "photon number" lower bound single photons quantum optics dimension estimation multiple detector photon number witness decoy state tomography
~~~
