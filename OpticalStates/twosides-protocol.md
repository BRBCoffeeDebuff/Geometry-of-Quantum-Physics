# 43X · Can a three-dimensional harmonic problem encode the projector cost?

30 December 2026 UTC · [Source b036bee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b036beeff433346a0274f2a651de841421a55b30) · [Plan](../RESEARCH_PLAN.md)

## Screen

Take the phase-independent calibration of [43W](raycost-proof.md). Evaluate its quadratic form in three ways, by the meter, by local fields meeting at the state sphere and by weighted pairs of points. Test whether a simple interior ball suffices. Identify an operational limitation of the pair implementation.

* **The spherical operator is known exactly.** [Pham and Tran, p. 475, (ii) following (2.5)](https://doi.org/10.1017/S0004972709000069), published in the Bulletin of the Australian Mathematical Society, list $l(l+1)/(2l+1)$ as the positive hypersingular Laplace symbol. [Pham and Le, (1.2) and (2.29)](https://arxiv.org/pdf/1901.03826#page=9), [Acta Mathematica Vietnamica 45](https://math.ac.vn/acta/2020-volume45/3/a-posteriori-error-estimates-for-hypersingular-integral-equation-on-spheres-with-spherical-splines), give the two normal derivatives, sign and spectrum. They regularize the constant for solving an integral equation. Keep the nullspace here. The later paper points to earlier boundary-integral treatments in §2.4. The harmonic double layer, its energy, its jump relations and its spectrum are prior mathematics.
* The comparison concerns the specific two-control angular average, pure-state overlap kernel, factors and a measurable statistic. [43W](raycost-protocol.md) includes references for the comparison measurement. Public search for the conjunction was limited by indexing and access to full books. The bibliographic and indexed literature search establishes no priority.

## Frozen checks

1. Solve a constrained Dirichlet problem on both sides of the unit sphere with the Bloch response as the trace difference and a decaying exterior. Compare with a filling inside only and with a sealed outer boundary at finite radius. Check constants, signs, rigid modes and arbitrarily high harmonics. Derive the positive kernel for the difference form and test small chords. Specify if a uniformly sampled unregularized pair measurement has finite variance.
2. Check scalar harmonic modes zero, one, two, three and held-out seven by numerical minimization in radius with mesh and outer size varied separately. Include the rigid map, $\pi$ twist and held-out scale-four squeeze of 43W. Compare a fresh chord quadrature and actual phase scans, with $10^{-6}$ tolerance for the resolved pair calculation and $10^{-4}$ relative error for resolved nonconstant radial modes. Include an intentionally wrong boundary condition. Do not infer physical extra space from agreement.
3. Compare the rigid map and $\pi$ twist with random equal-law pairs of chord length at least one, sampled with the derived positive weight. Use independent two-copy antisymmetric readout, .01 size and miss, total probability bias .1 of contrast. Use a single rejection statistic and report what short distances it leaves untested. Separate statements about the unrestricted cost from this cutoff observation.

## Queries

~~~text
1 sphere Laplace hypersingular operator eigenvalues l(l+1)/(2l+1) jump energy double layer Dirichlet exterior interior potential sphere
2 site:arxiv.org hypersingular operator sphere Laplace eigenvalues n(n+1) unit sphere energy density layer potentials boundary elements spherical harmonics
3 site:arxiv.org Galerkin double layer jumps harmonic energy exterior interior Dirichlet Steklov hypersingular operator jump traces
4 site:arxiv.org qubit Bloch fractional Laplacian averaged angular momentum isotropic rotation ray sphere double layer
5 Laplacian hypersingular operator spectral decomposition spherical harmonics boundary element energy jumping traces harmonic functions
6 site:arxiv.org Brownian winding subordination sphere hypersingular spherical jump kernel Calderón energy random axes angular average Cauchy
7 "hypersingular" "sphere" eigenvalues Laplace n(n+1) integral equation spherical harmonics Steinbach Sauter pdf
8 "hypersingular" Laplace sphere eigenvalues unit sphere "2n+1" BEM PDF
9 site:arxiv.org "hypersingular" "double layer" energy identity Laplacian jump Dirichlet traces integration by parts gradient hypersingular
10 site:arxiv.org "hypersingular" "sphere" exact eigenvalues Laplacian boundary integral operator spherical integral eigenvalues double layer Helmholtz
11 site:arxiv.org hypersingular regularization Laplace 3d Maue formula Laplace variational form normal derivative weakly singular jump energy 2025
12 "hypersingular operator" unit sphere "Laplace" eigenvalues Hsiao Wendland Laplace spherical harmonics singular integral poles
13 "solutions to pseudodifferential" sphere hypersingular order 1 eigenvalues "l" Le Gia Tran Sloan spherical radial basis functions Laplacian
14 hypersingular equation on the sphere spherical splines Tran Pham eigenvalues boundary integral (l+1) Laplace arxiv sphere
15 site:arxiv.org "hypersingular integral equation on the sphere" Laplacian spherical harmonics eigenvalues energy
16 site:arxiv.org "on the sphere" "hypersingular integral equation" Laplace spherical order 1 Pham
17 "hypersingular" "sphere" Pham Tran adaptive spherical spline Laplace 2024 2025 boundary elements energy
18 site:arxiv.org hypersingular boundary operator harmonic double layer field energy identity norm gradient hypersingular Maue Laplace single jump potentials domains coercive Steinbach 2025
19 "hypersingular" "sphere" "Bloch" jump fractional spherical harmonics rotation angle sampling projective quantum average angular frequencies
~~~
