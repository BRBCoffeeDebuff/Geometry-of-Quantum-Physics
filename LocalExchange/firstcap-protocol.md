# 87G · Can two delayed settings expose a wave that cannot spread far enough?

2 January 2027 UTC · [Source 510a14a4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/510a14a4182a6db7bdbab14dfbae3e811abbe06d) · [Plan](../RESEARCH_PLAN.md)

## Distinction

Exploit the small **first** cap in [79Y](polememory.md), permitting an analog signal about the first setting unlike [87F](densecommands.md). A deterministic two-mode wave with a calibrated maximum stretch on the first A branch faces two opposite possible later cap tests. Can both joint tail rates match those of independent preparations? Seek a sharp geometric criterion for one rate to vanish, and the optimal product gap within this criterion for an isometry.

* [Bosyk et al., Eqs. (9), (12)](https://arxiv.org/pdf/1308.4029#page=3), [PRA](https://doi.org/10.1103/PhysRevA.89.034101), use the angle triangle inequality for pure-state uncertainty. [Zhang et al., Prop. 5](https://arxiv.org/pdf/2205.03193#page=12), [published](https://doi.org/10.1088/1572-9494/ac6b93), give the full joint law of two qubit expectations for Haar states. It subsumes fixed rotations. [Related 2026 analysis](https://arxiv.org/abs/2610.25196), preprint abstract. The ingredients are prior geometry. Our comparison is between two unconditional rates for late settings with an unknown common, possibly nonlinear motion and a calibrated bound on angular stretch. [Childs & Young, Eq. (9)](https://arxiv.org/pdf/1507.06334#page=3), [PRA](https://doi.org/10.1103/PhysRevA.93.022314), illustrate why nonlinear motion can change separations.
* [80G](equatorgap.md) fixes balanced readings and constrains two halves of a path, [79Y](polememory.md) takes a rare last setting. Searches included later two-observable distributions, cap intersections, uncertainty and temporal correlations. Passages, abstracts and search results only. No priority inference.

## Registered comparison

Primary first-port probability 1/8. Choose the next first-port probability 1/8 or 7/8 after the update. Count AA for the former, AB for the latter, using all independent starts. Ideal product inputs and fresh classical ranks both give 1/64 in each arm. Allow a first-branch geodesic stretch up to 1.05, two degrees of uniform angular error per run from a common map, threshold errors .001, and gross bad-event probability .001 per arm. Test 1,000 starts per arm. Require at least five target events in **each** arm to reject the geometric exclusion. Compute size and power. No scanning on experimental data.

Simulate a rotation sweep, an expanding map, fresh inputs and a deliberately varying rotation. Compare direct uniform unit vectors with an independent angular integral and analytic endpoint limits. Refine sample count and integration separately. Hold back first and last probabilities near .2, unequal caps and an expansion above the limit. Seed 8707. Quadrature target $10^{-8}$, joint empirical deviations within simultaneous two-sided 99% Hoeffding bands. Record any failed variants.

## Search log

~~~text
site:arxiv.org "hidden variable" "sphere" two sequential measurements threshold "memory" spherical caps independence projective rotations finite settings
site:arxiv.org "Bloch sphere" classical wave measurement model threshold spherical cap hidden variable cap model Kochen Specker Bell successive measurements
site:arxiv.org pure random qubit two expectation values joint distribution numerical shadow Bloch sphere correlated probabilities spherical cap nonoverlap
site:arxiv.org uncertainty relation probabilities spherical cap angular distance Landau Pollak overlap qubit two binary projective measurements thresholds
spherical caps minimal intersection distance two spheres circle formula half angle separation area theorem cap probabilities hypersphere rotations
site:arxiv.org "Lipschitz" Hamiltonian quantum speed limit stretching Bloch sphere nonlinear mean field Lyapunov angular divergence transformations
site:arxiv.org "memory" deterministic binary device output in sequence finite conditional probability measurement dimension no-go rotation controlled update
site:arxiv.org low discrepancy on sphere "intersection of two spherical caps" rotation probability formula spherical cap dot product
site:arxiv.org temporal correlations dimension witness three binary settings qubit angular distance hidden dimension memory bounded stretch limited transformation sequential
site:arxiv.org 2025 2026 "joint numerical shadow" qubit pure states Hermitian distribution prolate ellipse density real expectation values
site:arxiv.org "Landau-Pollak" uncertainty angle probability projectors sum of angles qubit Bosyk geometric angle metric theorem
site:arxiv.org "spherical caps" "intersection" angular distance surface area lens two caps hypersphere spherical cap probability 2-sphere intersections
"Spherical cap" intersection "area" lens unit sphere formula two caps Tovchigrechko 2001 posts
site:arxiv.org two-mode ket deterministic "nonlinear" distinguishability exponential distance Bloch sphere Childs Young rate increase angular separation qubits
site:arxiv.org pure state transformations classical probability "trace distance" contraction test proper unitary rotation angular distance qubit 2025 2026 pure evolution
site:arxiv.org random state expectation values joint distribution two observables qubit ellipse support 2025 2026 uncertainty joint numerical shadow pdf
~~~

## Supplemental screen before the checks

2 January 2027 UTC. Specialize the varying-rotation control to an exact finite mixture at the primary settings. [86Y](allthepairs.md) already concerns randomized rotations with uniform cosine for a continuum. [Zhang et al., Proposition 5](https://arxiv.org/pdf/2205.03193#page=12) suffices to compute each rotation component. Finite averaging of density matrices alone does not fix nonlinear tail indicators. Include three axial choices with probabilities 1/8, 3/4 and 1/8 and test the entire binary tables.

~~~text
site:arxiv.org "intersection of two spherical caps" independent random rotations hidden variable "finite" measurement simulation classical memory mixture spherical cap
site:arxiv.org "rotations" "temporal correlations" convex mixtures hidden variables sampling finite sequential measurements classical shared random outcome
site:arxiv.org "spherical" "cap" "random rotations" pairwise independent probabilities exact finite quadrature indicators design rotations reconstruction conditional kernel
site:arxiv.org "random rotations" depolarizing one qubit random unitary channel twirling finite design axes independently depolarizing conditional qubits
~~~
