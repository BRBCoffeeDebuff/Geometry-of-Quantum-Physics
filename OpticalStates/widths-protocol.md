# 41X · How many different decay rates does a source of rank r require?

29 December 2026 UTC · [Source 9d1cefa](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9d1cefacd2a80e002a4f6ddcdc445db6cd4f1c13) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

For the [41W single-deadline scan](polescan-proof.md), sweep pitch continuously on an open interval at each of finitely many chosen positive amplitude decay rates. Both candidate density operators have rank at most $r$. No fixed spectral support dimension. Count decay rates separately from samples or launches. Aim to prove or break a sharp $2r$ design. Do not infer that the data certify the rank promise.

* [Mallat and Waldspurger, Theorem 2.1, Eqs. (9)–(10) and Corollary 2.2](https://arxiv.org/pdf/1404.1183#page=7), Cauchy wavelet phase retrieval. Equality of the moduli on two parallel lines determines a scalar Hardy function up to phase. By translation and reflection this covers the pure two-width upper bound. The signal transform here is injective by [41W](polescan-proof.md). A sum of several squared moduli is a different problem.
* [Baldwin, Deutsch and Kalev, Definition 1 and the kernel criterion immediately below](https://arxiv.org/pdf/1605.02109#page=2), crediting Carmeli et al., explain the eigenvalue counts for differences of rank-bounded states. Definition 2 distinguishes strict completeness against arbitrary competitors. Use the former distinction, with no exceptional states, for a trace-class setting with infinitely many pitch readings.
* [Halburd, Korhonen and Tohge, p. 6, Casorati determinant](https://arxiv.org/pdf/0903.3236#page=6) gives the shifted-column construction for entire functions, involving independence over periodic functions. Here the transforms live on a slit plane. Any use of shift independence must justify why ordinary independence suffices.
* [Kiukas and Schultz, Theorem 1](https://arxiv.org/pdf/1308.2083#page=5) concerns Gaussian observables. The [December 2026 preprint on finitely many quadratures, Theorem 1.1](https://arxiv.org/pdf/2612.01046#page=2) discusses orthogonal partners in another measurement family. Neither result concerns scanning a causal resonator's pitch at a few widths. Prior results on gaps in phase retrieval and finite tomography motivate explicit failures.
* Followed analytic wavelets, parallel lines, later extensions, finite quadrature obstructions, low-rank tomography and difference determinants in public papers and search excerpts. No complete citation database or priority claim. The specific question left is a uniform count under the rank promise for positive-frequency pulses and these physical effects.

## Comparison fixed before calculation

1. Check an arithmetic progression of $2r$ decay rates. Compare with **any** $2r-1$ choices. Attempt a finite-rank invisible difference using compactly supported pulses and moment cancellation. Require two trace-one positive states. Check orthogonality and whether the timing histogram helps. Include $r=1$ and distinguish a width from a pitch. A repeated setting must add no information. A finite set of pitches should still fail without a mode bound.
2. Use $r=1,2,3,4$ where conditioning permits. Start with support $1\le x\le3$, centered Legendre polynomial of degree $2r$ as the common factor. Decays $.2,.4,\ldots,(2r-1)\times.2$ and a separate irregular set. Compare direct quadrature on the eigenmodes against an analytic transform with polynomial division. Increase quadrature at fixed pitch and refine pitch separately. For well-conditioned tests require trace and equality errors below $10^{-8}$, rank threshold $10^{-10}$ relative to the largest eigenvalue. Record breakdowns, including removing moment cancellation. Seed 4132.
3. Primary held-out diagnostic for rank two is the additional rate .8 at pitch 1.5. Bias budget is .001 in the stored probability. If the two predictions' bias intervals overlap, declare this test impractical. Otherwise give launch counts at .01 risk. Also give a separate direct support comparison of the two candidate states if orthogonal. Same receiver as [41W](polescan-check.md). Standard quantum and classical coherence models predict the same stored fractions.

## Queries

~~~text
1 Cauchy wavelets phase retrieval two parallel lines Hardy upper half plane modulus theorem Jaming Perez Mallat Waldspurger energy
2 phase retrieval Hardy half plane two horizontal lines analytic functions modulo constant reflection zeros theorem Pohl wide band signals
3 quantum state tomography mixed states finite lines Husimi Q function informationally complete arbitrary trace class Pauli partners rotated quadrature finite set
4 Cauchy transform mixed states tomography Berezin transform finite curves sampling complete quantum homodyne Pauli partners density operators
5 all pass phase retrieval spectrogram intensity Lorentzian one linewidth two linewidths inverse problem fixed time temporal spectrum quantum tomography finite widths
6 Cauchy wavelets phase retrieval two parallel lines modulus analytic function Hardy stability Mallat theorem recent extensions analytic wavelets
7 quantum homodyne tomography finite angles pure states rank indistinguishable density matrices orthogonal states Carmeli Kiukas finite coherence rank Pauli pairs
8 density matrix coherent state Q symbol vanishing polynomial curves finite lines rank sampling lower bound pure informationally complete infinite-dimensional
9 matrix valued phase retrieval rank r mixed states analytic vector functions finite parallel lines Hardy space Cauchy wavelet low rank density matrix tomography Casoratian
10 vector-valued Hardy space phase retrieval analytic norm on parallel lines modulus rank tomography finite rank positive semidefinite Hilbert Schur functions
11 Casoratian criterion linear dependence shifts meromorphic periodic linear functions complex difference equation Casorati determinant theorem
12 rank constrained state tomography 2r measurement settings low rank density states finite rank informational completeness Carmeli Heinosaari perturbations kernel rank
13 generalized Cauchy wavelet phase retrieval vector-valued Hardy matrix norm finite lines wavelet scalogram phase ambiguities 2r tomography
14 Casorati determinant meromorphic functions linearly independent over periodic functions difference equation criterion analytic theorem Chiang Halburd
15 rank r quantum state tomography minimal 2r observables finite parallel lines rank constrained wavelet transform Hardy analytic function operator low rank
16 Blaschke condition upper half plane zeros Hardy functions necessary theorem sum imaginary part bounded analytic functions divergent
~~~
