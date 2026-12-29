# 42G · Is the pair state determined by one chamber?

29 December 2026 UTC · [Source 16edc1a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/16edc1a2af205e5171f2d32e10d393db35209801) · [Plan](../RESEARCH_PLAN.md)

## Prior results

Use the [41W](polescan-proof.md) positive-frequency input and [42B](randtime-proof.md) pair. This time keep the setting labels. Measure storage of **both** in one chamber over an open stop interval and an open set of complex decays $b+ia$ at each time. Does the image determine an arbitrary pair? If it fails, find the smallest number of components in a density matrix that can hide. Include occupation zero and one as further checks. Compare two independent chambers.

* [Carmeli, Heinosaari, Schultz and Toigo, Theorem 1(a)](https://arxiv.org/pdf/1308.5502#page=8) give precisely the positive and negative rank test for identifying a low-rank state against all states, also in infinite dimension. [Baldwin, Deutsch and Kalev, §III](https://arxiv.org/pdf/1510.02736#page=4) discuss strict completeness. [41X](rankrow-protocol.md) treated the **one-body** problem. The question here is the inertia of the null operators for repeated identical two-body rows.
* [Kasman et al., Eq. (3)](https://arxiv.org/pdf/math/0510093#page=2) discuss the classical rank-six Plücker relation on the six pairs of four indices. [40-series fermion calculation](quiet-proof.md) already used minors. Test if this same identity, in a representation by two times, can hide a difference between valid symmetric positive-frequency optical states. [Hardy Spaces, Theorem 3.8](https://fac.iitg.ac.in/rksri/MA650%20Advanced%20Hardy%20Spaces%20Notes.pdf#page=11) is the boundary uniqueness theorem on the circle. Passage to a half-plane is by the Cayley transform.
* [Mallat and Waldspurger, Theorem 2.1](https://arxiv.org/pdf/1404.1183#page=7) recover phase under strip modulus conditions for holomorphic functions. [MacLean et al., Fig. 1](https://arxiv.org/pdf/1901.11116#page=2) use several two-photon intensity planes for phase retrieval. [Review, Figs. 10–11](https://arxiv.org/pdf/1911.12460#page=10), [frequency-bin tomography](https://doi.org/10.1038/s41467-022-31639-z) and [stimulated emission tomography](https://doi.org/10.1103/PhysRevLett.111.193602) give neighboring physical methods. Distinguish independent filters, source intervention, iteration and finite bins from the proposed diagonal scan on a continuum.
* Consulted indexed abstracts, open preprints, references and related later work. Access to publisher versions was uneven. Neither the algebraic identity nor the general rank test is new. No claim of priority for the application.

## Frozen comparison

1. Try slicing the causal two-photon integral along constant sums of times. Test whether four endpoint times force at least three eigenvalues of **each** sign in any nonzero invisible difference, and whether this is sharp. Treat arbitrary square-integrable symmetric amplitudes. Audit evaluation at a point, null sets and the roles of the spectral edge and positivity.
2. Construct six waves from four disjoint bands or pairs of bands near a common carrier. Use compact spectral bins and real time envelopes up to common carrier, then break that common phase or change one sign. Check positivity, normalization, orthogonality, all three occupancies and the null dimension on the six-mode test space. Compare frequency-domain propagation with time-domain propagation, refine nodes and settings separately. Target absolute error below $10^{-7}$ for refined probabilities, seed 4206. A finite grid cannot establish injectivity.
3. Find a setting for two independent chambers that separates the alternatives. Allow an exploratory scan with settings frozen once chosen from theory. Compare with a direct coherent projection and a binary receiver consuming the same pair input. Use efficiencies .70 and .60, independent gated dark rates .001 as in [42E](twopoles-check.md), bounded score bias $10^{-5}$ per hypothesis and one-sided risk .01 for one decisive follow-up test. Record infeasibility if the discrepancy is too small. Retain failed controls. All predictions assume ordinary bosonic quantum optics.

## Queries

~~~text
1 biphoton wavefunction reconstruction identical filters complete two photon quantum tomography temporal modes time frequency gating coincidence intensity spectral phase ambiguity
1 biphoton single mode projections two photons coherent state Husimi informational completeness bosonic quantum tomography
2 two photon photon-pair spectral tomography stimulated emission phase retrieval biphoton coincidence identical filters reconstruct density matrix time frequency gating spectrogram quantum tomography
2 two photon wavefunction time frequency coincidence projection measurement Lorentzian resonator same detector completeness
3 phase retrieval continuous wavelet transform Cauchy analytic Hardy space modulus all complex arguments phase irretrievable two dimensional diagonal spectrogram
3 phase retrieval biphoton spectrogram quadratic time frequency FROG ambiguity marginal two-photon state reconstruction nonuniqueness
4 quantum optical time frequency photon correlation identical frequency filters Lorentzian N photon tomography spectral temporal modes two photon mixed state density matrix two dimensions
4 quantum tomography two bosons identical modes diagonal coherent measurements rank one symmetric squares frame POVM complete pure mixed state
5 phase retrieval all pass factor analytic continuation common phase exact same single photon marginal orthogonal biphotons two photon measurement spectral phase ambiguity coincidence
5 projection on identical wavepacket two photons indistinguishable phase tomography frequency entanglement quantum pulse gate full joint spectral amplitude tomography
6 phase retrieval Cauchy wavelet transform Mallat Waldspurger theorem analytic continuation phase holomorphic open set wavelet modulus uniqueness
6 quantum optical phase retrieval conditional wave functions mixed state phase function of time entangled tomography spectrogram
7 two boson state tomography pure biphoton density matrix two photon same mode projections coherent states permutationally invariant tomography collective rotations
7 two photon temporal frequency correlation measurement complete tomography joint wavefunction mixed density matrix experimental only coincidence
8 "two-photon" complete tomography frequency resolved correlations Lorentzian filtering equal frequencies single filter time cavity JSA two photon spectrogram
8 "biphoton" mixed state frequency-time tomography density matrix joint temporal spectral coherences informationally complete POVM
9 covariant phase space observable informational completeness products of local informationally complete quantum measurement bipartite density tomography
9 phase retrieval of bivariate signals from slices independent phases connectivity graph symmetric quantum wave function uniquely determined continuous STFT
10 operator valued kernel tomography diagonal subfamily symmetric tensor analytic continuation wavelet quantum state phase retrieval holomorphic space polarisation complex projective symmetric tensor phase retrieval
10 phase recovery two particle wave function uniqueness tomography Schmidt hidden correlation same reduced density matrices two photons purity spectrogram measurements
11 single cavity identical filters biphoton complete tomography pure state amplitude integral projection temporal endpoint Laplace mixed states density operator kernel indistinguishable pair
11 biphoton phase retrieval second order correlation mixed state full density operator two photon interferometry time bin Q function mixed-state tomography identical filters
12 rank-one complete pure state tomography not strictly complete pure mixed ambiguous quantum states bounded rank measurement Baldwin Deutsch Flammia Heinosaari Wolf
12 recovering pure quantum states measurements kernel rank strict complete boson symmetric state phase retrieval
13 Hardy analytic continuation positive spectrum boundary distribution edge of wedge theorem fourier laplace upper half plane uniqueness open interval tempered distributions
13 time band limiting Paley Wiener edge of wedge positive frequency causality Fourier transform spectral gap analytic uniqueness quantum field theory theorem
14 Plucker relation rank six quadratic forms Grassmannian pencils decomposable exterior square kernel quantum pure state measurements rank two complete
14 quantum tomography exterior square three positive eigenvalues 2 strictly complete rank bounded POVM Plucker skew symmetric decomposable forms
15 rank minimum vanishing diagonal kernel pair nonzero set disjoint graph Kneser rank tensor minimum diagonal projection phase retrieval spectrogram matrix
15 inertia pure state informational completeness rank two strictly complete POVM quantum tomography Carmeli Heinosaari Schultz Toigo minimum number eigenvalues kernel
16 Hardy H2 half plane positive measure boundary zeros Privalov Paley Wiener theorem Fourier positive support boundary nontangential uniqueness
16 Hardy function bandlimited uniqueness zero set positive measure Fourier one sided frequencies theorem L2 boundary H2
17 biphoton tomography delayed Lorentzian filters Plucker relations Kneser adjacency rank two strictly complete optical quantum tomography two identical bosons biphoton on photon number subspace
18 site:arxiv.org Universality Rank 6 Plucker relations Grassmann cone Kasman
18 site:arxiv.org quantum states prior information rank task Carmeli Schultz Toigo rank determination positive eigenvalues
19 Privalov boundary uniqueness Hardy spaces H2 real line Fourier support positive half-axis theorem Hardy lecture analyticity nonzero log integrable theorem Paley wiener
~~~
