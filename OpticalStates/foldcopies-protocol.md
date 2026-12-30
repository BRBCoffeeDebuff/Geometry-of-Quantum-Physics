# 43K · Does time folding imitate extra spin copies?

30 December 2026 UTC · [Source 5bc946c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5bc946c61e0ebfbc4ede3932a0fe406c10611a41) · [Plan](../RESEARCH_PLAN.md)

## Observed equality and closest results

[43J](pulsecurve-check.md) found matching finite overlaps for two equal copies at the first harmonic and one at the second harmonic. Fix the level spacing of the ring. Ask for an equivalence for every pulse and every ordered product built by the allowed controls. Test smooth maps of the time circle to itself of positive degree $d$, including nonuniform winding. Check a converse from two calibrated quadrature variances. Find a measurement outside this control family and check whether it always breaks the equivalence.

* [Rehren and Tedesco](https://doi.org/10.1007/s11005-012-0582-5), published 2013, [Proposition 2, Eq. (2.13)](https://arxiv.org/pdf/1205.0324#page=7), already give the vacuum-preserving CAR isomorphism for powers of the circle variable. [Bouwknegt, p. 2](https://arxiv.org/pdf/q-alg/9610013#page=2) gives the affine winding embedding by multiplying mode indices, citing Kac and Wakimoto. [Nguyen Duc, Theorems 0.1 and 0.2](https://arxiv.org/pdf/2507.04145#page=2), preprint, studies branching. Treat mode folding and level multiplication as prior.
* [Chattopadhyay and Das, Eq. (3.1) and discussion](https://arxiv.org/pdf/2110.12453#page=7), manuscript, decompose the two-sided Fourier space by powers of an inner function, separating the two Hardy spaces. Apply that known operator identity to occupied and empty levels. [40Y §2](chargecost-proof.md) gives the conventional energy formula and harmonic filling for a matrix loop. [43C](twodrives-proof.md) gives the current implementation. The question here is the boundary between the **restricted observable equivalence** and a fixed-clock measurement.
* Searches covered winding embeddings, finite Blaschke multipliers, fermionization and pump records. Open texts and indexed citations only. No priority claim.

## Fixed comparison

1. Compare $d$ identical rings driven by the same matrix function $U(z)$ with one driven by $U(B(z))$, $z=e^{-it}$. Include $1/\sqrt d$ in the template angle when calibrating to one unit of variance. Match the vacuum, current operations, phase-insensitive overlaps, crossing eigenvalues and repeated operations. Specify which instruments and phases are identified, and whether an arbitrary reparametrization works. Compare absolute energy, time shifts, and the line with no periodic clock. Check a stationary signal and a constant rotation.
2. Use $d=2$, the pure power, a Blaschke product with a real zero .45 and a zero at the origin, and a nonanalytic phase warp $e^{-i(2t+.6\sin t)}$. Hold out a complex zero and $d=3$. The primary waveform is a spin rotation of peak $1/\sqrt d$ times the cosine, followed by the inverse on a perpendicular axis. Check the predeclared normalized amplitude against 43J separately. Compare actual filled-edge determinants, spectra and energy to Fourier or time integrals. Refine angular and level cutoffs separately. Target absolute errors below $10^{-8}$ for resolved finite examples.
3. Select one energy-resolving record for uniform winding and a physical way to count it. Design for independent trials with one-sided size and miss .01, hard bias under one tenth the contrast. Include incompleteness or dark records and compare to additive waves with a calibrated clock. Do not equate internal copies with a change of physical propagation distance.

## Queries

~~~text
1 site:arxiv.org affine Kac Moody winding subalgebra embedding level multiplication mode k n currents loop algebra scaling z^n
2 site:arxiv.org cyclic permutation orbifold twisted representation loop group nets covering z^n level k diagonal embedding vacuum subnet
3 finite Blaschke product pullback H1/2 index Toeplitz composition model space fermion determinants multiple copies Hardy subspaces
4 site:arxiv.org finite Blaschke multiplication isometry wandering shift Hardy multiplicity Toeplitz model space Cuntz representations composition
5 site:arxiv.org Hardy Blaschke product quantum Hall fermion FCS shot noise degree multiply minimal pumping counting statistics winding
6 site:arxiv.org current algebra chiral free fermion multilocal fermionization Rehren Tedesco symmetric intervals z powers conformal maps n copies
7 site:arxiv.org Virasoro Kac Moody algebra winding map level root of unity mode decomposition characters
8 "winding subalgebra" affine level currents branching subalgebra Kac Moody Wakimoto
9 "Blaschke" "Cuntz" algebra basis wandering subspace Hardy unitary equivalence finite inner functions weighted composition operators Ball
10 site:arxiv.org composition operator inner function wandering Hardy space orthonormal basis B^n finite Blaschke Wold decomposition model spaces functions powers
11 site:arxiv.org multiple winding subalgebras affine weights branching function level current algebra
12 site:arxiv.org 'finite Blaschke product' 'Cuntz relations' Hardy space Alpay Beurling weighted composition
13 site:arxiv.org Blaschke commuting multiplication operators L2 Wold decomposition reducing subspace finite Blaschke basis Hardy Bk
14 !Blaschke composition operator B inner function orthogonal sum model space Wold multiplicity Powers Hilbert space L2 circle
~~~
