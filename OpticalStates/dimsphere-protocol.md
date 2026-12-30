# 46G · Can a mixture impersonate a pure state on a dim sphere?

30 December 2026 UTC · [Source 3d8641c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3d8641c40f4dcd8e8d7c2fb194a0c7dd8307cada) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Assume ordinary normalized positive optical states, full complex reference settings of fixed squared amplitude $t$ and $d\ge2$ paths. Given agreement with a pure target throughout that surface, test whether **every** mixed alternative is excluded for $0<t<d$. At and above $d$ seek an explicit ambiguity. The pure versus pure question is [46F](oneshell-proof.md).

* [Chen et al., introduction on UDP and UDA](https://arxiv.org/pdf/1212.3503#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.88.012109)) distinguish uniqueness within pure states and within all states. [Baldwin, Deutsch and Kalev, Definition 2, Eq. (2)](https://arxiv.org/pdf/1605.02109#page=3) ([PRA](https://doi.org/10.1103/PhysRevA.93.052105)) formalize strict completeness in finite dimension, allowing a failure set. The optical question uses a continuum of binary tests plus known trace. Check every pure target with no cutoff.
* [D'Angelo, §2 at Eq. (1)](https://arxiv.org/pdf/1705.06193#page=2) ([Illinois J. Math.](https://doi.org/10.1215/ijm/1506067297)) studies rational sphere maps. Multiplication by the coordinate vector is an elementary norm-preserving operation on the unit sphere. The ratio of a vector-valued amplitude to a scalar factor may have zeros in its denominator, and neither factor is assumed polynomial here.
* [Ahn et al., Thms 1.1 and 1.2](https://arxiv.org/pdf/1812.02114#page=2) ([Involve](https://doi.org/10.2140/involve.2019.12.855)) review the spherical harmonic decomposition and Folland's eigenvalues $2q(p+d-1)$ of the tangential Cauchy–Riemann Laplacian. Also checked [recent spectral work](https://arxiv.org/abs/2509.11463). [Merker and Porten, Thm 3](https://arxiv.org/pdf/math/9902039#page=1) ([published](https://doi.org/10.1016/S0764-4442%2899%2980285-7)) concern removability with different measure and integrability hypotheses. Do not assume their exceptional-set bound for a general nodal slice. Prove the bounded case required here.
* Searched rigidity, norm-preserving quotients, Hardy spaces, optical measurements, purity verification, strict completeness, earlier sources and subsequent work. Some papers accessible as excerpts or abstracts. No priority claim. Locate precisely what the trace adds to the known boundary geometry.

## Comparisons before calculation

1. Test whether the surface quotient can transfer degree only upward while preserving surface weight. Compare ordinary coherent-state projection with this geometric argument. Allow zeros, infinite mixtures, nonuniform mode populations and missing global phase. Try counterexamples after removing the mode condition, positivity, normalization or the dimness condition. Check whether one surface ever determines *all* mixtures.
2. Generate explicit states just below, at and above the proposed transition, including nonintegral strength and nodal targets. Directly sum coefficient probabilities and integrate on the sphere independently. Hold out three and four modes. Check exact examples to $10^{-9}$ absolute error and vary radial order separately from phase resolution. Keep failed controls and distinguish conditioning from nonuniqueness.
3. Design a finite launch test in two modes at nominal $t=1$, using a new independent uniform reference direction for each launch. Compare blank against states orthogonal to blank. Bound common independent pure loss with transmission at least .93, after-loss strength [.98,1.02], independent dark probability per arm no more than .001 and absolute residual bias .01 including imperfect directions. Fix one midpoint test, .01 error per direction. No selection and no assumptions about the population distribution within the orthogonal sector. Check the effect of a very dim reference on nonblank targets.

## Queries

~~~text
1 Tomography rank one strictly complete coherent quantum measurement single sphere fixed brightness Husimi Q function pure state among mixed states
2 vector inner function ball several variables equal sum of squares sphere quotient scalar rational sphere maps reduced denominator positive Hardy space proper holomorphic D'Angelo
3 bosonic quantum pure strictly complete Husimi coherent projections reference single intensity displacement tomography incomplete phase retrieval coherent states
4 site:arxiv.org holomorphic mapping ball into sphere rational maps denominator no zero open ball D'Angelo proper maps equal length denominator sphere maps
5 site:arxiv.org Hardy space holomorphic functions ball inner vector-valued ratio absolute value bounded sphere rational inner maps lifting holomorphic extension Hartogs
6 site:arxiv.org pure states strictly complete quantum tomography UDA rank bounded POVM positivity Baldwin Flammia Heinosaari
7 site:arxiv.org strict complete quantum tomography unique among mixed states coherent detection optical modes phase retrieval low rank homodyne
8 site:arxiv.org D'Angelo rational sphere maps homogenization signature sums of squares sphere quotient denominator holomorphic extension ball denominator zero
9 site:arxiv.org Hardy space ball decomposition homogeneous polynomials coefficient factorial norm sphere multiplication contraction inner functions
10 site:arxiv.org CR removable sets bounded CR functions zero Hausdorff codimension removable sets hypersurface almost everywhere extension Merker Porten
11 site:arxiv.org CR functions sphere harmonic decomposition polynomials Hardy extension ball Fourier series tangential derivatives Bochner Hartogs boundary values L2
12 site:arxiv.org singularities bounded CR functions across closed sets removability hypersurface continuous CR functions Harvey Polking H dimension
13 bounded CR functions removable sets zero Hausdorff measure codimension 1 CR distribution cutoff Harvey Polking theorem
14 site:arxiv.org Fatou Hardy ball L2 boundary weak CR functions holomorphic extension sphere Cauchy-Szego Fourier homogeneous expansion
15 site:arxiv.org Hardy sphere CR functions Hopf Fourier homogeneous polynomial coefficients L2 boundary sphere holomorphic monomials orthogonal
16 D'Angelo sphere map bounded ratio of holomorphic functions unit sphere several variables removable singularities denominator zeros sphere Hardy infinity holomorphic mapping
17 site:arxiv.org UDA characterization kernel rank strictly complete Carmeli Heinosaari Milz Kech pure mixed states eigenvalues
18 site:arxiv.org purity certification coherent state tomography Fock single sphere unique pure among mixed density matrix phase retrieval fixed energy heterodyne optical
19 holomorphic sphere CR boundary functions Fourier series Hardy space extension unit sphere function L2 Rudin ball boundary values tangential Cauchy Riemann mathematical theorem
20 site:arxiv.org unit sphere in Cn L2 CR functions Fourier Hardy space tangential Cauchy Riemann decomposition harmonic polynomials Hardy space zero kernel Kohn Laplacian
21 site:arxiv.org homogeneous monomials sphere ball norm Hardy d-1 factorial reproducing kernel integral Rudin complex unit sphere
22 site:arxiv.org proper holomorphic mapping two concentric spheres rational proper balls denominator zero D'Angelo unit sphere equal norm
23 site:arxiv.org low rank quantum state tomography strictly complete infinite dimensional phase retrieval coherent vectors displaced Gaussian reference measurement 2026
24 site:arxiv.org threshold intensity state certification Husimi Q uniqueness infinite quantum state rank mixed coherent probes verification pure states
25 site:arxiv.org Kohn Laplacian sphere H p q eigenvalues Folland unit spheres spectrum antiholomorphic functions kernel
26 site:arxiv.org spectrum Kohn Laplacian sphere Hp,q Folland eigenvalues orthogonal decomposition L2 sphere tangential Cauchy Riemann CR functions holomorphic extension
27 site:arxiv.org homogeneous complex polynomials complex sphere unit monomial norm factorial product L2 Szego Hardy spaces reproducing orthonormal basis
28 "Spectra of Kohn Laplacians on Spheres" Ahn DOI published 2019
29 "On the classification of rational sphere maps" D'Angelo John published doi Illinois
~~~
