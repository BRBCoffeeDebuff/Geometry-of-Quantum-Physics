# 46K · Can two returns identify a whole split on an input plane?

30 December 2026 UTC · [Source dd2a94e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dd2a94e0ba2171dadbdd81d10ea6bde8665af3dd) · [Plan](../RESEARCH_PLAN.md)

## Closest results first

Use the [closed budget](splitloss-proof.md) and the [semicircle clock](oneclock-proof.md). Instead of controlling the meter evolution from an auxiliary qubit, let capture encode a two-dimensional optical input reversibly. Give only the named meter a relative half-cycle, undo the capture, and test for return to the original ray. Look for a unit return on one input and zero return on a balanced combination. Can this constrain the energy law for every coherent input, without access to the interior multiplicities?

* [Brody, Eqs. (4) and (10)–(12)](https://arxiv.org/pdf/quant-ph/0302067#page=4) ([J. Phys. A](https://doi.org/10.1088/0305-4470/36/20/314)) gives the elementary passage-time geometry. [Bounded-spectrum speed limits](https://doi.org/10.1103/PhysRevLett.129.140403) and the [46J literature](oneclock-protocol.md) cover orthogonalization. The minimum-time dark return on an energy interval already forces equal weight at opposite ends. Treat this as a known saturation argument.
* [Hofmann, Eq. (2) and complementary fidelities](https://doi.org/10.1103/PhysRevLett.94.160504), [Reich et al.](https://doi.org/10.1103/PhysRevA.88.042309) and [Mayer and Knill, Thms 1 and 2](https://arxiv.org/pdf/1805.04491#page=3) ([PRA](https://doi.org/10.1103/PhysRevA.98.052326)) concern identification or fidelity of gates. Two spanning nonorthogonal inputs can suffice for a known unitary under appropriate complete output tests. Here the physical generator and orientation are unknown. The dark ray could leave the input plane.
* [Optical memories with interference](https://doi.org/10.1103/PhysRevLett.98.113601) measure echo visibility. [Xie, Kay and Tamon](https://doi.org/10.1103/PhysRevA.108.012408) study speed limits for transfer with extra processing. Reviewed subsequent work on arrival, rigidity, robustness and process verification. Several sources accessible in excerpts only. No priority claim. The precise conjunction to check is two **scalar returns** with bounded local generator, a uniform energy-law error on the whole input plane and the residual sign ambiguity.

## Before the calculation

1. Use a sharp total energy and initially empty meter and complement, no external work during capture, and a local phase linear in stored energy. Allow continuous spectra and arbitrary Hilbert space beyond the input plane. Compare conventional quantum propagation and classical waves with the same two paths, local phase, reversal and return measurement. Separate an optical projection at the end from projection onto the full initial state. Test which assumption would justify equating them.
2. Start with exact returns, then derive a uniform stability statement for coarse energy observations with finite errors. Try removing the cap, phase calibration, unitarity of capture, exact reversal and either of the two input tests. Seek sharp error scaling and a counterexample to exact quantization at finite accuracy. Check direct joint propagation, spectral integration and independent first-moment and distribution bounds to $10^{-9}$. Vary angles separately from energy and auxiliary dimension. Hold out a complex phase rotation and dimension 17.
3. Design a single two-setting confidence statement on all launched pulses with no selection on retrieval. Predeclare 10,000 trials per setting, at most two bad events each as the passing region, total false certification probability at most .01 by simultaneous one-sided upper bounds. Allow .0004 absolute bias per return from all independent calibrations together. Report precision if it passes and success probability at representative true rates. No assumption that a real irreversible detector can be reversed.

## Queries

~~~text
1 quantum speed limit spectrum bandwidth maximum minus minimum saturating states two eigenvalues orthogonalization stability near saturation
2 quantum state verification echo optical transfer two orthogonal outputs product quantum measurement testing basis superposition fidelity Hofmann probabilities
3 Ramsey Loschmidt echo survival probability saturation localized Hilbert subspace oscillation equal superposition maximum speed energy levels
4 site:arxiv.org energy bandwidth bounded quantum systems orthogonality time shortest brachistochrone maximal energy gap extremal spectrum two eigenstates time evolution fidelity
5 site:arxiv.org orthogonalization time energy spectral range two extreme eigenstates Mandelstam Tamm theorem proofs mixed states approximate equality
6 site:arxiv.org certification quantum gates two input states bright dark projective measurement fidelity bounds test two nonorthogonal input superposition process Hofmann Mayer Knill
7 site:arxiv.org imperfect quantum state transfer perfect periodic revival fraction phase strong cospectrality fastest transfer spectral width two eigenvalues
8 site:arxiv.org inversion Loschmidt echo local energy perturbation local phase beam splitter two photon memory distinguishable annihilation dark port time reversal absorption emit optical storage
9 site:arxiv.org quantum speed limit robustness geodesic stability nearly saturating fidelity bound extreme energy distribution 2026
10 site:arxiv.org energy bound Hamiltonian spectral width minimal time orthogonal generator geodesic equality equal superposition Brody quantum brachistochrone two extreme eigenstates
11 site:arxiv.org quantum state minimum time given energy range two extreme eigenstates 1990 Fleming orthogonal time bound spectral width
12 site:arxiv.org gate test process verification two input states fidelity bound leakage self-testing local measurement partial quantum gate dimension robust uncertainty superposition 2026
13 site:arxiv.org photonic quantum memories storage interferometry phase characterization process tomography reversible optical memory delay local phase shifter Loschmidt echo transfer efficiency optical field
14 site:arxiv.org unitary channel certification fidelity bounds optimal two state input classical output tomography identification measurement operator linear combination output survival probabilities
~~~
