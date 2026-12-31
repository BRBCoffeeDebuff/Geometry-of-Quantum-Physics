# 46C · Does one missing difference count recover a pure state?

30 December 2026 UTC · [Source 9fc3a9b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9fc3a9bdd8b0ef1423848d829ea3a4e6eccfbe7a) · [Plan](../RESEARCH_PLAN.md)

## Prior results and scope

Test two independent copies in a balanced mixer. Require an ideal quiet probability scan and use one faint tap on the difference output. Suppose a main silence accompanied by a tap response has no linear term in tap power. Can that fact alone, with ordinary smooth scans and the stated marginal rule, imply the pure-state form? Avoid assuming either a wave Gram space for unknown preparations or a density matrix. Try to recover [46B](emptyrow-proof.md) with a fixed mixer and threshold tests.

* [Van Herstraeten and Chabaud, preprint, Theorem 1 on p. 2 and discussion after Theorem 3 on p. 3](https://arxiv.org/pdf/2609.29388#page=2) give the exact single-mode rank theorem for jointly entire Bargmann kernels and the second displaced minor as a logarithmic curvature. Thus zero second minor implies rank at most one in that class. Credit this implication to prior work. [Chabaud et al., PRL](https://doi.org/10.1103/PhysRevLett.124.063605) study the stellar function of pure optical states.
* [Moroianu and Moroianu, Ann. Sc. Norm. Super. Pisa 14 (2015), Theorem 1.3 p. 1094 and Theorem 4.6](https://journals.sns.it/index.php/annaliscienze/article/download/402/392/621#page=2) ([DOI](https://doi.org/10.2422/2036-2145.201206_007)) prove the decisive result about zeros. On a simply connected planar domain a smooth nonnegative function whose logarithm is harmonic wherever defined is the squared modulus of a holomorphic function. The result is about scalar functions, with an application to isometric immersions. It needs no optical Hilbert space. The theorem in the journal PDF was checked. One author mirror was unavailable.
* [Two-copy quadrature coherence scale, Eqs. (7)–(8)](https://arxiv.org/pdf/2211.12992#page=2) ([DOI](https://doi.org/10.1103/PhysRevA.108.023730)) identify swap with the parity of the difference mode and give the standard purity test. [Bu and Li, Eq. (5)](https://arxiv.org/pdf/2507.10272#page=3) use two-copy interference as well. [36K](parity-protocol.md) covers the earlier parity reconstruction. [36M](silent-proof.md) derives the weak-tap operator from threshold statistics, then uses arbitrary circuits. [36R](missing-proof.md) uses a missing slope in a single reference as a resource for more elaborate tests.
* Checked subsequent optical and mathematical work including Husimi differential tests, rank, common displacements, zeros, two-copy measurements and conditional purity. Some papers accessible only as abstracts and excerpts. No priority claim. The difference of interest is whether the unconditional missing event gives a direct route from smooth probabilities to a pure amplitude, bypassing the global matrix and many-port tests.

## Comparison before calculation

1. Work first in a single complex amplitude plane. Derive constants through direct mixing and an independently attenuated number distribution. Identify the role of the integral over the ignored tap, common preparation statistics, smoothness and scan area. Check zeros explicitly. Apply the result to a surviving branch with no vacuum and the 46A return. Try a finite-smoothness radial power and a shared random source as controls.
2. Test a pure superposition, a mixture, the false return of [46B](emptyrow.md), phase changes and distinguishability, and compare finite tap power with the limiting derivative. Independently evaluate the angular and radial integrals and vary the resolutions. Use $10^{-9}$ absolute error after convergence for resolved polynomial cases. Test stability against a separated pair of waves of increasing power and incomplete coverage.
3. Keep one prospective finite decision with all launches. Compare a calibrated pure state and a mixture with the same populations. Account for detection loss, dark events and tap error and state the limits of a null. Finite data cannot prove an exact zero. No funding or experimental performance is presumed.

## Queries

~~~text
1 site:arxiv.org Husimi representation differential hierarchy displaced Fock minors pure rank iff second determinant vanish Van Herstraeten Chabaud
2 site:arxiv.org antisymmetric one photon output two copies balanced beam splitter purity test Husimi function zeros determinant generalized pure state optical
3 site:arxiv.org purity witness two identical copies balanced mixer vacuum displacement sum port Fock antisymmetric photon difference mode even parity quantum optics purity
4 site:arxiv.org "two copies" measurement odd parity optical quantum state purity single photon non gaussianity two port beam splitter
5 site:arxiv.org quantum pure states wave functions characterization Bargmann Husimi density log harmonic rank phase space positive function stellar factorization differential relation
6 site:arxiv.org Husimi "log-subharmonicity" purity pure state rank bound Wehrl entropy Van Herstraeten 2026
7 site:arxiv.org balanced beam splitter overlap of density matrices mixed quantum states parity independent copies experiment 2025 2026 photonic single mode swap parity
8 site:arxiv.org boson modes two copies purity via exactly one photon in output port subharmonic curvature criterion Husimi rank one state tomography mixed states beam splitter vacuum
9 site:arxiv.org "antisymmetric" displaced Fock "Husimi" quantum optical determinant minors optical instruments two copies
10 site:arxiv.org analytic two variable kernel rank one generalized functional determinant differential mixed derivative purity separability criterion Wronskian pure state Gaussian function
11 site:arxiv.org "Fock minors" coherent states vacuum pure rank one determinant finite number of displacements preprint 2026
12 site:arxiv.org probability one photon difference mode purity two copy single mode balanced beam splitter output projection measurement of overlap determining pure state
13 site:arxiv.org zeros of a Husimi function mixedness rank optical quantum tests second differential log-subharmonicity bounds multimode
14 site:arxiv.org purity test with optical beamsplitter odd difference port angular resolution weak limits mixed pure binary one photon probability 2026
15 site:arxiv.org pure quantum states entangled rank mixed derivative criterion complex analytic partial log derivatives separable tensors Bargmann
16 site:arxiv.org finite-dimensional quantum state pure subspace coherent displacements matrix rank tomography local Husimi interpolation diameter phase fourier sampling
17 site:arxiv.org Husimi Q log subharmonicity Laplacian pure equality electromagnetic coherent representation rank entropy Fisher information Husimi
18 site:arxiv.org "differential hierarchy" two copies displaced Fock projector measurements determinants Wronskian positivity no click
19 site:arxiv.org two copies beamsplitter one photon difference mode purity zeros photonic partial distinguishability output statistics paper overlap parity 2025
20 "log-harmonic" smooth nonnegative function log harmonic outside zeros absolute square holomorphic function Ricci surface Moroianu Moroianu zero set theorem
21 site:arxiv.org smooth real function log-harmonic outside zeros isolated zeroes Ricci surfaces Moroianu squared holomorphic functions theorem
22 site:arxiv.org generalised Ricci surface functions absolute value holomorphic zeros smooth log harmonic flat metric C-infinity power
23 site:arxiv.org smooth log pluriharmonic away zeros nonnegative function absolute square holomorphic several variables removable singularities
24 site:arxiv.org characterizing pure coherent Husimi function via log harmonic smooth function differential criterion zero set Ricci surface
25 site:arxiv.org smooth nonnegative function logarithm subharmonic zero set harmonic outside zeros log squared holomorphic smooth nonanalytic examples
26 "Ricci surfaces" "Moroianu" DOI published 2015 log-harmonic smooth theorem
27 "Ricci surfaces" Moroianu log harmonic "zero" Laplace holomorphic analytic function arXiv 2016 corrected zeros isolated proof Bär 2025
28 "Ricci surfaces" Moroianu "simply connected" "Theorem" log harmonic F equals holomorphic theorem 1.3 arxiv 1205
29 site:arxiv.org "Ricci surfaces" "log-harmonic" "Moroianu" Theorem function zero set
30 site:arxiv.org Husimi function Fisher information Weiss Wehrl pure proportional harmonic determinant quantum pure states coherent 2026
~~~
