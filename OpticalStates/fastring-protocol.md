# 44V · Do the fastest output settings form a regular polygon?

30 December 2026 UTC · [Source 30fda33](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/30fda33b9cca0841d6f24bc3311672a80c9f2b66) · [Plan](../RESEARCH_PLAN.md)

## Originality and scope

In [44U](twodelays-proof.md) one scalar input drives an analytic vector of passive outputs with known delay step. Require perfect routing to distinct orthogonal outputs at $N$ different phase settings on a circle. Allow both the frequencies and the network to vary. Seek the least **sum** of their group delays, then a quantitative statement about the spacing and response at equality. Separately consider prescribed, irregular settings with unequal positive costs. Can normalized inverse squared chord distances, as in Shepard interpolation, give the minimum-delay power table? Avoid an assumption of predetermined arms, noninteracting delays, a translation orbit, a probability rule for hidden outcomes, or a photon flight along a chord.

* [Margolus and Levitin, Eqs. (13)–(15), Appendix A](https://arxiv.org/pdf/quant-ph/9710043#page=6), [Physica D](https://doi.org/10.1016/S0167-2789%2898%2900054-2), give the rate of a regular cycle of orthogonal states and an equally weighted clock. Compare [Margolus, Figs. 4–5, Eq. (12)](https://arxiv.org/abs/2111.00297) and [discrete phase estimation, §§II–V](https://doi.org/10.1103/PhysRevA.96.032319). Uniform Fourier clocks and their response functions are prior. A general passive transfer can have nonorthogonal delay coefficients, resonances and different delays at different settings.
* [Discrete-time matrix all-pass design, Eq. (4), p. 6 trace optimization](https://arxiv.org/pdf/2210.14015#page=6), [Signal Processing](https://doi.org/10.1016/j.sigpro.2022.108839) already minimizes the trace of a Pick matrix on a given frequency set, with full response matrices. [44U's sources](twodelays-protocol.md) give angular derivatives, spectral interpretation and local Dirichlet forms. See also [Belovs and Yolcu, §7](https://arxiv.org/abs/2301.02003) on expected query costs for state conversion, and [diagonal completion, Theorem 3.4](https://doi.org/10.1137/120872516) for a related semidefinite program. The one-column problem and its free frequencies are the focus here.
* [Logarithmic energy on a circle](https://doi.org/10.1112/blms/bdp034), §1, supplies the familiar equally spaced configurations. The [1968 Shepard interpolation paper](https://doi.org/10.1145/800186.810616), ACM, already uses normalized inverse-distance weights. Solving for a polynomial of prescribed power by factoring a nonnegative trigonometric polynomial is classical Fejér–Riesz theory. See the related [complementary polynomial, Theorem 2](https://doi.org/10.1007/s00220-025-05302-9) and [27W's filter sources](../WaveHistory/comb-protocol.md). These tools and interpolants alone warrant no priority claim.
* Checked also multiplexer design, orthogonal phase discrimination, later interpolation work and prior references. Some papers are indexed excerpts or preprints. Test for the stated assumptions before attributing a new result to the connection between the methods.

## Frozen checks

1. Treat exact orthogonal outputs first. Test the delay sum with a boundary Gram matrix and an independent divided-difference argument. Seek a nonnegative deficit, conditions for equal spacing, a stability statement and the resulting delayed waveform. Include partial loss, circuit phase conventions and clocks with identical spectra but different readout. Check $N=2,3,4,5,8$. Compare perfect power routing to imperfect amplitudes.
2. At irregular fixed settings try a minimum-weighted-trace design with an outer spectral factor and a matching lower certificate. Verify by an independent optimization or local perturbations, an actual passive realization and differentiated transmission on a separate grid. Include nonuniform prices on the delays. Check near collisions and an unobserved port. Retain numerical failures. Resolved identities should agree within $10^{-7}$. Keep any unresolved cases explicit.
3. For the free minimum take three settings, hold out half a step from the first and compare the expected power with the network that replaces $z$ by $z^4$. At nonzero slack use a uniform-phase test of the first Fourier moment. Use .005 absolute bias per predicted output probability, conditional size and miss below .01. Use a single primary randomized comparison with normalized delay sum at most 3.01 on the regular grid. Do not claim agreement at isolated phases from integrated bounds. Record the conventional discrete Fourier and classical comparisons.

## Queries

~~~text
1 site:arxiv.org minimum trace Pick matrix interpolation group delay allpass design uniform frequency grid orthogonal outputs transfer filter banks energy minimal lossless
2 site:arxiv.org angular derivatives sums lower bound boundary interpolation holomorphic map unit disc unit ball orthonormal vectors prescribed values interpolation nodes equispaced roots boundary
3 site:arxiv.org minimum phase delay unitary filterbank minimum latency perfect separation discrete frequencies equally spaced DFT filter bank lossless group delay minimum average latency
4 site:arxiv.org Fourier multiplexer minimum delay arrayed waveguide grating orthogonal frequency channel routing energy delay bandwidth limit optical spectrometer lower bound resolution
5 site:arxiv.org phase estimation optimum discrete orthogonal phase distinguishability unitary powers mean queries equiprobable inputs total time perfect discrimination frequencies arbitrary phases phase states
6 site:arxiv.org minimal average query complexity perfect distinguish phase oracles discrete angles clock states Fourier transform Las Vegas query expected cost quantum phase estimation 2026
7 site:arxiv.org equilibrium points charges unit circle roots unity phase derivative sum cotangent Fekete configuration equal separation logarithmic energy stability
8 site:arxiv.org finite quantum clock fastest orthogonal states minimum average energy equal times equally spaced Fourier Margolus Levitin N orthogonal distinct states arbitrary times
9 minimum sum group delays orthogonal transmission outputs frequency separation analytic passive interpolation time modes phase estimation delay budget DFT waveguide
10 site:arxiv.org Belovs adversary bound exact phase estimation state conversion subroutines phase oracle Las Vegas transducers query complexity N phases n-1 oracle calls quantum
11 site:arxiv.org "phase estimation" "Las Vegas" expected quantum query complexity discrimination all roots unity distinguish clock states tight bound 2026
12 site:arxiv.org exact unitary identification eigenvalues N roots of unity discriminate discrete phases minimum number queries operator oracle distinguish phases uniform grid
13 site:arxiv.org Margolus counting distinct states harmonic periodic evolution minimum average energy orthogonal distinct states frequency spaced uniformly bounds
14 site:arxiv.org logarithmic energy regular polygon cotangent equilibrium circle strictly convex pairwise points optimality Fejes Toth
15 site:arxiv.org minimal positive Pick interpolation unit circle prescribed boundary values vector orthogonal de Branges boundary nodes rank angular derivative filter design 2026
16 site:arxiv.org equal group delay minimum M channels spectrometer orthogonal frequency sorting matrix transfer limits phase permutations equally spaced optical channelizer filter banks Fourier architecture
17 site:arxiv.org orthogonal interpolation data rational Schur column unique minimum trace Pick matrix off diagonal Cauchy unitary phase synchronization positive semidefinite completion low rank
18 site:arxiv.org diagonal completion positive semidefinite lossless interpolation minimum trace boundary Pick matrix rational inner filters low rank solution circle phases
19 site:arxiv.org distinguish phases oracles unitary phase minimax semidefinite adversary unit circle finite phase estimation group delay interpolation transducer Cauchy matrix
20 site:arxiv.org prescribed interpolation points lossless frequency response orthogonal waveguide multiplexer grating equally spaced minimum delays Fourier frequencies array frequency comb time bandwidth lower bound states
21 site:arxiv.org positive semidefinite matrix minimum trace diagonal given off diagonal Frisch minimum trace factor analysis realizability null space coherence rank one balanced matrix
22 site:arxiv.org normalized inverse squared chord distance Shepard trigonometric rational interpolation optical filters cardinal functions circle barycentric positive weights Fejer interpolation
23 site:arxiv.org lossless filter bank prescribed frequencies inverse squared distance rational Lagrange interpolation barycentric filter all-pass Fejer Riesz orthogonal channels interpolation matrix delay
24 site:arxiv.org rational inner lossless interpolation orthonormal unit vectors minimum trace delay normalized Lagrange polynomials spectral factor orthogonal output phase frequencies Hardy space
25 site:arxiv.org nonuniform incoherent discrete phase estimation finite phase discrimination Cauchy kernel weighted inverse squared phase distance power orthogonal signals Fourier interpolation
26 inverse distance weighting trigonometric Shepard operator on unit circle squared sine nodes Fejer interpolation discrete trigonometric polynomials probability
27 Donald Shepard 1968 two dimensional interpolation function irregularly spaced data DOI inverse distance squared formula Shepard weights
28 Shepard operator trigonometric interpolation on circle equally spaced nodes inverse distance sine squared Shepard approximation periodic functions
29 site:arxiv.org Shepard operator rational approximation inverse squared weights formula interpolation scattered data inverse distance
30 site:arxiv.org lossless scattering polynomial matrix vector rational inner function state space realization isometric rank one Blaschke Potapov unit circle factorization stable
~~~
