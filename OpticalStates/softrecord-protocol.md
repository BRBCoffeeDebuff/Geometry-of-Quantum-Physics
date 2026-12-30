# 47B · Can a closed radiation history write a perfect record at finite cost?

30 December 2026 UTC · [Source c564a5f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c564a5f47d3dd340dece46cbb9622b321ef1a269) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

For a real difference of two prescribed radiative fields, supported on a time interval of length $T$ with squared norm $E_\Delta$, study the largest possible coherent record distance at fixed $T E_\Delta$. Impose zero signed area. Separately impose zero first moment, as for a complete return of the source. Is there a unique optimal wave? Distinguish duration of the *source* from a detector bandwidth or the time an experimenter is prepared to wait.

* [Danielson, Satishchandran and Wald, Eqs. (2.11)–(2.15)](https://arxiv.org/pdf/2301.00026#page=4), [PRD](https://doi.org/10.1103/PhysRevD.108.025007), express loss of coherence by the norm of the difference of two radiative coherent states. [DeLisle and Stamp](https://arxiv.org/abs/2211.05813) discuss which soft contributions decohere a two-path system and the role of dressing. [Bousso and Porrati](https://doi.org/10.1007/JHEP10%282017%29010) discuss observation of finite-time memory. Use the coherent overlap as prior work with explicitly stated assumptions. An infrared regulator alone is not a finite detector model.
* [32N](../Receivers/memory-proof.md) already gives the two moments for a point charge. [26C](../Fields/source-cost.md) proves a logarithmic cost when a correction can be spread arbitrarily late. [33G](../ActionScale/boundary-proof.md) gives the harmonic extension and full action. No new claim about that kernel or the leading soft divergence.
* The spectral problem is closely related to [D. S. Grebenkov, §3, Eqs. (3.3), (3.15)–(3.18) and Table 1](https://arxiv.org/pdf/2409.00213#page=17), using the preprint version. The paragraph after (3.18) on printed p. 18 flags simplicity of all eigenvalues as open for the fixed auxiliary interval problem. Check that the same operator, projection, domain and exclusion of constants really apply. [Grebenkov and Ward](https://arxiv.org/abs/2509.26367) continue the small-target analysis. [Ghimenti, Micheletti and Pistoia, Theorem 1](https://arxiv.org/pdf/2603.09857#page=2) concerns perturbing bounded domains. It does not by itself settle that fixed unbounded geometry. Also screened the eigenvalue work cited as [104–108] near (3.18), general convolution, fractional covariance, water waves, parity and Toeplitz questions. [Sadov, Theorem 2 and Eq. (1.12)](https://arxiv.org/pdf/math/0310063#page=3) gives exact logarithmic matrix elements. Some material was accessible only via citations, snippets or preprints. An open question in a preprint may have since been solved. No priority claim.

## Tests fixed before numerical work

1. Work with ordinary positive-frequency coherent radiation, one real energy-normalized polarization first. Compare classical field geometry with quantum visibility. Derive the sharp dimensionless constant under one and two vanishing moments. Try a parity comparison by integration and an independent translation or dilation identity for simplicity. Check extra moments and the scope of the mixed boundary correspondence. Do not infer an outcome from a small overlap.
2. Compare a Legendre expansion with an independent scheme using integrated logarithms on cells, an explicit Fourier transform and earlier numerical eigenvalues. Refine separately. Aim for $10^{-5}$ agreement for the first two constrained maxima with a high-resolution numerical check, and a rigorous bound for each. Test constant, linear, simple two-part, sign-reversed and held-out three-moment histories. Check the zero-frequency limit separately.
3. At $E_\Delta T/b=8$ contrast a specified pair of opposite signed histories with an energy-only account of the record. Choose two zero-area pulses with equal energy and duration, one with zero first moment. Use phases aligned for maximum visibility, include all starts, .002 probability bias each hypothesis and .01 errors per direction. Distinguish an engineered coherent tag from a freely radiating charge and from a collapse mechanism. No physical data.

## Queries

~~~text
1 soft photon infrared decoherence records electromagnetic memory finite time interference of charged paths radiation closed trajectories logarithmic photon number visibility
2 site:arxiv.org electromagnetic decoherence charged particle interferometer closed path time duration logarithmic overlap soft photons Breuer Ford DeLisle Stamp subleading soft decoherence
3 site:arxiv.org finite time decoherence memory photon radiation charged particle interferometer Riedel Zurek redundant records soft photons which path visibility
4 site:arxiv.org electromagnetic memory finite energy infrared superselection coherent sectors null infinity soft field disjoint memory radiation overlaps
5 site:arxiv.org dipole radiation decoherence particle interferometer closed trajectories photon number finite separation soft memory adiabatic recombination false decoherence 2026
6 site:arxiv.org logarithmic kernel integral operator interval eigenvalue mean zero log potential Symm operator negative fractional Sobolev optimal constants spectral inequalities
7 site:arxiv.org sharp reverse fractional Poincare inequality H half integral line compact support interval first eigenvalue Laplacian Steklov sloshing JW Miles zero mean
8 site:arxiv.org sloshing eigenvalues infinitely deep water half plane two dimensional interval free surface log kernel Neumann mixed boundary conditions sharp first eigenvalues high precision
9 site:arxiv.org maximal number photons emitted charged particle fixed duration energy mean number photon time product radiation trajectory Hilbert transform bounds decoherence
10 site:arxiv.org optimal which path photon decoherence minimum dipole radiation for charge recoil two paths upper bound Gralla Wei long time 2025
11 site:arxiv.org ice fishing problem half plane eigenvalues log kernel intervals high accuracy numerical fundamental eigenvalue Troesch Wehausen sloshing interval planar
12 site:arxiv.org water waves half plane eigenvalues Steklov interval ice fishing Babenko Kuznetsov Groves sloshing mixed Steklov Neumann eigenvalue 2D
13 site:arxiv.org small Steklov Neumann eigenvalue asymptotic log kernel interval partially reactive Grebenkov local time eigenvalue log kernel half space
14 site:arxiv.org generalized eigenvalues buckling fractional laplacian interval |D| Dirichlet half derivative sharp log kernel
15 site:arxiv.org gravitational decoherence soft photons Gralla Wei electromagnetic decoherence which path null infinity 2026 soft memory overlap
16 site:arxiv.org Grebenkov 2409.00213 half plane steklov eigenvalues interval 2026 sloshing kernel
17 site:arxiv.org soft field photon number radiated finite duration zero area pulse optimal maximum logarithmic kernel trajectory velocity endpoints finite number photons Bekenstein
18 site:arxiv.org integral logarithmic kernel Legendre polynomial double integral log |x-y| exact coefficients matrix even odd eigenvalues
19 site:arxiv.org mixed Steklov Neumann half-plane sloshing planar eigenvalues simplicity symmetric antisymmetric interval interlacing log integral operator
20 site:arxiv.org logarithmic kernel mean zero subspace additional moment constraints eigenvalues interval parity simple Steklov odd even Steklov Neumann half plane proof 2026
21 !Grebenkov mixed Steklov Neumann half plane eigenvalues simplicity 2025 2026 conjecture eigenfunctions endpoint Rellich identity logarithmic single layer sloshing
22 !simplicity eigenvalues integral convolution logarithmic kernel interval eigenfunctions boundary values parity Widom Tricomi difference kernels Kac integral operators spectral perturbation simple eigenfunctions
23 site:arxiv.org simplicity eigenvalues logarithmic integral operator interval endpoint values simple spectrum log kernel difference kernel Widom fractional Brownian weakly singular kernel
24 site:arxiv.org Steklov Neumann problem simplicity eigenvalues axisymmetric small target 2026 proof half plane limit Grebenkov wedge interval
25 site:arxiv.org Grebenkov eigenvalues 'simple' interval logarithmic kernel spectral symmetry nondegenerate 2026
26 site:arxiv.org fractional Brownian covariance eigenfunctions boundary identity eigenvalues simplicity Chigansky Kleptsyna weakly singular Riesz kernel integral interval
27 site:arxiv.org eigenvalues weakly singular integral operator Riesz potential endpoint norm eigenfunctions simplicity translation commutator Tricomi fractional Laplacian 'simple'
28 site:arxiv.org eigenvalues integral operator kernel |x-y|^{-alpha} simplicity difference interval eigenfunctions endpoints weakly singular convolution sequence parity
29 site:arxiv.org simple eigenvalues sloshing problem planar symmetric endpoint Rellich identity multiplicities simplicity sloshing half-plane
30 site:arxiv.org '2603.09857' simplicity sloshing eigenvalues higher modes half-plane Grebenkov 2026 interval logarithmic kernel
31 site:arxiv.org 'sloshing' 'ice' eigenfunctions interlacing simplicity mixed Steklov interval operator Neumann 2026
32 site:arxiv.org 'eigenvalues' logarithmic operator conditional positive definite polynomials Riesz eigenvalue multiplicities 1D parity logarithmic potential interval
33 site:arxiv.org integral convolution eigenvalues interlace completely monotone Fourier transform Widom even odd even symbol strictly monotone Fourier transform on interval
34 site:arxiv.org interlacing eigenvalues even odd integral operators nonincreasing Fourier transform eigenvalues Toeplitz matrix Parter Trench Cantoni Butler simple spectrum
35 site:arxiv.org eigenvalues mixed Steklov Neumann '2409.00213' Grebenkov SIAM 2025 publication
~~~
