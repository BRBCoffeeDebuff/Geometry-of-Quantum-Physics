# 69E · What can the marker tell us when a finite source supplies its energy?

31 December 2026 UTC · [Source 5829568c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5829568c3dce5f94c21282ca625cf407d78911b9) · [Plan](../RESEARCH_PLAN.md)

## Testable claim

Start from the optimal sixteen-level marker for sign rate .0015 in [69D](meterenergy.md). Keep the pulse state, mean excitation and all level probabilities fixed. Compare a supply that gives its state to the marker with a device that lowers its supply by the required number of levels with the same amplitudes for every occupied starting level. With the source kept out of the reader's hands, optimize whole-word guessing over coherent reference states on L consecutive usable levels for this second device. Distinguish access to an external clock at readout from invariant readout. Check whether repeated uses act like fresh supplies.

## What is known

* [Åberg, (1) and text after (1)](https://arxiv.org/pdf/1304.1060#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.113.150402), gives the uniform energy shift construction. [65R](paidcopies.md) already uses it to undo a write with part of a memory missing. [Navascués and Popescu, (32) and Appendix E](https://arxiv.org/pdf/1211.2101#page=16), [PRL](https://doi.org/10.1103/PhysRevLett.112.140502), optimize the one-step overlap by a sine state. [34N](../RayGeometry/reference.md) concerns a photon-number reference for a different receiver. [Castellano et al., Eq. (10)](https://arxiv.org/pdf/2506.11855), preprint version 3, concerns gates on general qubit inputs.
* [Decomposable coherence, Theorem 2.5](https://arxiv.org/pdf/1812.08159#page=6), [Quantum](https://doi.org/10.22331/q-2019-11-11-202), already identifies the convolution criterion for pure product outputs. [Lostaglio and Müller, Theorems 1 and 3](https://arxiv.org/pdf/1812.08214#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.123.020403), preclude finite broadcasting of time asymmetry. See also [correlations from repeated use](https://arxiv.org/abs/1804.05154). Exact return of the only supply with positive mean transfer is already ruled out by energy balance.
* [Piani et al., Theorem 3, (32)](https://arxiv.org/pdf/1601.03782#page=7), [PRA](https://doi.org/10.1103/PhysRevA.93.042107), gives the advantage for uniformly distributed group transformations in terms of robustness of asymmetry. Here the remaining calculation is the many-shift optimization for the specific sign-weighted marker and comparison to a consumed source. Searched earlier results and follow-up work on interference, phase discrimination, symmetry and batteries. Indexed results and accessible manuscripts. No priority claim.

## Predeclared checks

Equal-energy binary routes and an independent fresh marker in its ground level. Equal spacing D for the nondegenerate source and marker levels. The source has enough populated energy and empty levels below it for every allowed shift. Count this supply explicitly. Test the joint amplitudes, reduced word success, entropy and visible coherence with direct matrices, a separate measurement optimality certificate, random complex controls, the single-step limit, diagonal preparations and a second use. Check lengths to 256 and a changed ordering of levels. Hold out L=4 for the four-bit ascending assignment. Numerical tolerance $10^{-9}$, seed 69005, simulations within five standard errors.

One primary analogue comparison, at 250,000 independent eight-pulse blocks per modeled law. Same trusted clocked Fourier reader and all middle Z bits, after recording the guess. Distinguish the optimum L=4 uniform-shift supply from coherent consumption by their midpoint, with total calibrated absolute probability bias at most .001 per case. Require both one-sided binomial errors under .001 or mark the comparison inadequate. Include missed outcomes and charge their possible bias. Other cases are descriptive. Compare with an energy-only reader and an uncontrolled phase. No prediction of photon clicks from fractional action.

## Search log

~~~text
site:arxiv.org finite catalytic coherence energy-conserving shift reservoir exact preparation pure state catalytic coherence Aberg transmission Åberg reference frame no broadcasting finite dimensions
site:arxiv.org pure state conversion U(1) coherence asymmetry convolution condition coherent work processes characteristic function quantum reference frames Gour
site:arxiv.org finite energy source shift conditional which way detector visibility path "Holevo" energy conserving interference distinguishability coherence battery
site:arxiv.org "phase reference" finite system optimal discrimination which path number coherence accessible information sine-state state discrimination particle number superselection
site:arxiv.org "Hadamard" "battery" shifts finite energy conserving optimal fidelity reference state sine 2025 2026
site:arxiv.org quantum phase covariant "catalytic coherence" joint outputs correlations Holevo information finite coherence no broadcasting repeated use
site:arxiv.org maximum information about time phase reference distinguishability coherence energy levels stationary measurement time covariance Holevo bound
site:arxiv.org source of energy "which path" superselection measurement interference complementarity which-way energy exchange coherent detector visibility
site:arxiv.org finite reservoir batteries optimal simulation unitary sine shift average fidelity preserving phase coherence qubit
site:arxiv.org quantum reference frame catalytic coherence uniform shift no broadcasting asymmetry of quantum states Marvian Spekkens Lostaglio Müller
site:arxiv.org "coherent work processes" energy distribution convolution superposition resource theory battery
site:arxiv.org "sine" "battery" energy conserving phase implementation qubit coherence Chiribella Berry optimal levels measuring system
site:arxiv.org time covariance catalytic coherence finite phase reference "coherence" 2026 optimal state preparation
site:arxiv.org energy preserving unitaries unitary gates sine state quantum battery error correlations many uses 2025 2026
site:arxiv.org number superselection "reference" "relative phase" finite maximum distinguishable states cos pi reference frame Bartlett bounded
site:arxiv.org quantum memory stores timing information unitaries energy conservation "Holevo" coherence quantum clock relative entropy of asymmetry
site:arxiv.org optimal qubit measurement battery coherence maximal shift overlap sine Wigner Araki Yanase Navascues harmonic ladder
site:arxiv.org "repeated" "finite" battery coherence dependence reduced coherent shift translation reference frame 2026 theorem
"Coherent work processes" Jennings Crooks theorem convolution decomposable random variables arxiv
site:arxiv.org "measurements" "battery" "Navascués" finite quantum measurements energy conserving resource operational
site:arxiv.org "Helstrom" symmetric mixed state discrimination geometrically uniform positive semidefinite sum entrywise group covariant mixed Eldar phase states optimal measurement
site:arxiv.org "nonnegative" "phase estimation" covariant states optimal measurement non negative matrix elements Holevo states phase estimation group covariant
site:arxiv.org "Toeplitz" quantum clock finite particle number optimal phase reference state transmission phase score Holevo sine eigenvalue matrix
site:arxiv.org "phase" "positive" optimal discrimination geometrically uniform mixed ensemble circulant state Fourier measurement bounds minimal error
site:arxiv.org relative phase mixed states distinguishability abelian group covariance maximum likelihood Holevo semidefinite Fourier group phases optimal positive entries 2026
site:arxiv.org robustness asymmetry coherence discrimination uniform group state discrimination Piani Napoli operational advantage phase
site:arxiv.org optimal measurements conservation laws energy Navascues Popescu "energy" measurements cosine battery
site:arxiv.org 2026 "robustness of coherence" advantage phase discrimination group unitary operations positive matrix elements
site:arxiv.org "group" "optimal discrimination" finite quantum reference frame average likelihood frame alignment covariant eigenvectors
~~~
