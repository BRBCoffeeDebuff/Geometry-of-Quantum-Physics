# 52R · What can a relative rotation tell us without a period for the common phase?

30 December 2026 UTC · [Source 1af13af](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1af13af9267cec71c886b87da299d2df966947b7) · [Plan](../RESEARCH_PLAN.md)

## Claim to check

Drop the assumption of [52Q](blankscan.md) that the entire representation descends to $U(2)$. Assume strongly continuous controls on its universal cover. Keep only special unitary rotations for the first comparison. Estimate the weight on spin one, magnetic weight $+1$, irrespective of common charge. Use an independent random rotation, one phase-adjusted interference bit and its unweighted mean. Require a linear score with **zero** on every other spin and magnetic weight, valid even on coherent superpositions. Find its largest coefficient on the desired subspace. Compare with known coherent wave optics and ordinary two-photon optics on the same inputs. Look for an exact imitation with a continuously shifted total.

## Overlap with established methods

* [Angular momentum projection, Eq. 9](https://arxiv.org/pdf/nucl-th/9506007#page=6), [journal](https://doi.org/10.1016/0375-9474%2895%2900387-8), already gives the rotation integral. [Korbicz and Lewenstein, Eq. 5](https://arxiv.org/pdf/quant-ph/0601189#page=2), [PRA](https://doi.org/10.1103/PhysRevA.74.022318), express density matrices by group characteristic functions. [Theorem B.1 here](https://arxiv.org/pdf/1110.2961#page=17) states the Peter–Weyl orthogonality used for inversion. Uniqueness on finite measures needs uniform density of matrix coefficients, which can also be shown directly.
* [Binary fidelity estimation, Theorems 4.1–4.2](https://arxiv.org/pdf/2409.04189#page=24) treats Wigner measurements. [2026 resource study](https://arxiv.org/abs/2606.16336) considers structure in the noise. These are arXiv versions. Estimation by sampling coefficients is established. Our narrow question is the best contrast for exact isolation by one randomized rotation per trial and no postselection. No originality is claimed for group projection or generic estimator design.

## Frozen checks

Compare full rotation matrices by direct quadrature with group inversion. Require absolute error $10^{-9}$ through twice-spin 12 and at 23 and 34, with coherent inputs and wrong orientation. Deliberately use the wrong radial density. Use seed 5218 for a separate sampling check. Plan one prospective test at 6,000 launches of $w\le.9$, size .025 plus .025 for simultaneous calibrations, assuming independently bounded absolute probability error .003 inclusive. Power below .9 is a design failure. Report when these controls could never determine an absolute deposit.

## Queries

~~~text
1 quantum fidelity estimator single spin coherent state random rotation matrix element controlled SU(2) Schur orthogonality group tomography optimal quasiprobability l1
2 site:arxiv.org compact group quantum state tomography irreducible matrix element spin Wigner rotation D wave function inversion SU(2) characteristic function group Fourier transform operator
3 site:arxiv.org direct fidelity estimation with few measurements importance sampling Weyl unitary Pauli coefficients L1 norm optimal bounds 2025
4 site:arxiv.org irrep projection projection operator compact Lie group Schur orthogonality Haar random project quantum state symmetry restoration 2025
5 site:arxiv.org randomized interferometry project spin and angular momentum sector linear combination unitary Wigner D rotation matrix hadamard test weighted Haar
6 site:arxiv.org SU(2) coherent states matrix elements tomography identity bounded coefficients random overlaps controlled Hadamard projector representation 2026
7 site:arxiv.org Symmetry restoration angular momentum projection Wigner D function integral projector matrix elements spin rotation particle nuclear Haar Euler angles
8 site:arxiv.org Compact group Fourier inversion Peter Weyl theorem density matrix coefficient Schur orthogonality tensor operator quantum characteristic functions
9 site:arxiv.org direct fidelity estimation optimal sample complexity l1 phase space lower bound Wigner norm tight Fawzi tomography
10 site:arxiv.org tomography characteristic function group positive definite irreducible SU(2) inverse spin rotations trace angular momentum Wigner functions covariant
~~~
