# 52M · Does the 75/25 mixer alone certify the order-two orbit?

30 December 2026 UTC · [Source cf6c807](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cf6c80729cab2f2b19dfaaeaeecf17f0063cb71c) · [Plan](../RESEARCH_PLAN.md)

## Preselected apparatus

Keep [52L](orbitreturn-proof.md) with $n=2$. Before any nonlinear operation, mix the populated arm with one zero arm at intensity transmission $t=3/4$. This is the same fraction that prepares the pair clock. Seek a gap uniform over higher spins, separately for whole-ray projection and for occupancy zero in the blank arm. Check the same null as before, at least 10% weight outside spin one. Evaluate a calibrated transmission interval $[0.745,0.755]$. Use a balanced splitter as a separate challenge. The exact high-spin bound, a calibrated finite-sample test and a comparison with continuous averaging matter more than optimizing the chosen fraction.

## Prior work and method boundary

* [Haagerup and Schlichtkrull](https://arxiv.org/pdf/1201.0495#page=2), Thm. 1.1 and Eq. 3, discuss uniform Jacobi estimates and quote the sharper Legendre bound for fixed parameters. [Koornwinder, Kostenko and Teschl](https://doi.org/10.1016/j.aim.2018.05.038), [Eq. 1.12](https://arxiv.org/pdf/1602.08626#page=2), also give the classical Bernstein bound. [DLMF §14.12](https://dlmf.nist.gov/14.12) collects integral representations. The diagonal rotation coefficient as a Jacobi polynomial, recurrence identities and the angular momentum decomposition are prior work.
* [52L](orbitreturn-protocol.md) uses a continuous rotation average and distinguishes an entire state from a count projector. Here a single known input weight and the same calibrated two-path angle must work for all higher dimensions including possible very high signed phase orders. The searches did not exhaust angular momentum or optics literature. No priority assertion.

## Independent checks

Compare the Wigner coefficients by direct matrix propagation, polynomial recurrence and an analytic high-order bound. Require absolute error $10^{-9}$ up to spin 30 in independent evaluations. Hold out spin 127 and two additional transmissions in the calibrated interval. Include opposite phase signs, a wrong setting and a detector blind to unexpected signed orders. A finite numerical search cannot supply a uniform certificate. Use a single predeclared count-only test if it survives.

## Queries

~~~text
1 SU(2) spherical functions disk polynomials one angle bound Wigner d matrix d^j_{11} Jacobi uniform bound all j extremal one point angular momentum coherent state test
2 site:arxiv.org Jacobi polynomial bound Bernstein inequality for Wigner coefficients Haagerup Schlichtkrull uniform Legendre entanglement Jacobi (0,2) bound
3 site:arxiv.org Wigner matrix elements unitary SU(2) diagonal fixed weight Jacobi pointwise estimate d matrix bounds uniform spin large angular momentum
4 site:arxiv.org spectral gap spherical averaging fixed angle SU(2) K-bi-invariant rank one Pn Jacobi largest eigenvalues Legendre positive definite circle mean random walk
5 site:arxiv.org one setting certification bosonic state projection SU(2) interference photon number highest weight coherent state Wigner large angular momentum overlap bounds 2026
6 site:arxiv.org spectral gap Gegenbauer Jacobi polynomials maximum over degrees SU2 spherical harmonics circle coherent states Hopf representation Jacobi estimates
7 d^j_11 Legendre polynomial helicity jacobi d11 Wigner identity derivative small d functions spin-weight spherical harmonics representation
8 Legendre polynomial Bernstein inequality Laplace integral formula DLMF 18.10 14.12 site:dlmf.nist.gov
9 site:arxiv.org SU2 uniform Wigner matrix small d function Jacobi polynomials Legendre d11 combination exact spin polarisation maximum moduli bounds 2026
10 site:arxiv.org finite rotation angle test irreducible representation certification using single matrix coefficient SU2 Wigner d highest weight spectroscopy distinguishing photon phase sign
~~~
