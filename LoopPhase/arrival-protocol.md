# 29M · Could a separate record identify one arrival?

28 December 2026 UTC · [Source 4dde301](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4dde30114ecfb91dd2ac1cba4bb5be6307b3ede2) · [The local phase test](overlap.md)

**Small claim.** A signal passes through a fixed device. Use either a uniformly selected named arrival or a coherent adjacent pair in a periodic array. Given only the mean wrong-port rate for the pairs, how often could any observer inspecting the remainder of the device identify the named arrival? First impose intensity preservation. Then allow loss, mixing and an explicit vacuum. No assumption of symmetric markers in a bound. Seek equality, a simpler derivation, and a misleading example from filtering the trials.

## Prior work

* [Bagan et al., PRL 2016](https://doi.org/10.1103/PhysRevLett.116.160406), [Eqs. (8)–(9)](https://arxiv.org/abs/1509.04592), define the detector discrimination problem. Their coherence measure includes nonadjacent entries. [Coles, PRA 2016](https://doi.org/10.1103/PhysRevA.93.062111), [Eqs. (4), (7), Theorem 1](https://arxiv.org/abs/1512.09081), connects this task to the [Tomamichel–Renner uncertainty theorem](https://doi.org/10.1103/PhysRevLett.106.110506), [Theorem 1](https://arxiv.org/abs/1009.2015). Using conjugate time and discrete Fourier bases with no second memory already bounds guessing from the complete spectrum. That step is established.
* [Eldar and Forney, IEEE Trans. IT 2001](https://arxiv.org/abs/quant-ph/0005132), Theorem 4, supply the optimal measurement on geometrically uniform pure states. [Melo et al., NJP 2026](https://doi.org/10.1088/1367-2630/aeac7b), [Eqs. (5)–(7)](https://arxiv.org/abs/2601.13083), explicitly construct the uniform interferometer with symmetric markers. [Siddiqui, 2026 preprint](https://arxiv.org/abs/2610.33632), abstract and Sec. I, studies realizability gaps for noisy two-path detectors. Compare the [29L references](overlap-protocol.md) on short-delay calibration.
* [Ilyin, Laptev and Zelik, Bull. Math. Sci.](https://doi.org/10.1007/s13373-014-0060-8), [Theorem 2.1, Eqs. (2.25)–(2.26)](https://arxiv.org/abs/1407.0675), already solve the peak-amplitude problem on the integer lattice for fixed norm and first-difference norm, using a Green function. The optimization on a finite cycle is closely related. Do not claim the infinite-lattice curve or method as a new physical law.

Searched neighboring interference, earlier and later multipath work, uncertainty with side information, detection by symmetric states, discrete interpolation, periodic boundary conditions and loss. Open manuscripts and indexed descriptions, incomplete coverage. Investigate the sharp finite-cycle consequence for this one mean, a possible extension to arbitrary channels and its diagnostic use. No priority claim.

## Decisions before calculation

1. The observer sees an auxiliary system, without the retained wave, chosen test, time label or phase program. All trials use the same channel and source modes. Hold separate whether a timestamp is inferable, whether a permanent record was actually written, and whether one event occurred. Derive an upper bound and attempt saturation using the standard information calculation and an elementary proof. Compare a classical phase ramp with the sharp quantum record. Remove intensity preservation. For the unconditional score choose a uniform oriented edge and a random quarter-turn input phase. Recombine at that phase, assigning 0 to the correct port, 1 to the orthogonal one and 1/2 to an output outside those ports.
2. Check the binary limit and sizes 3, 4, 8, 16, 32 and 64. Test arbitrary nonsymmetric complex records and channel isometries, exact Fourier limits, a different numerical optimization and an independent discrimination check. Include fully marked and erased states, missing counts, a missing phase rotation and a device that changes with input class. Tolerance $10^{-8}$ on constructed identities. Separate numerical checks from possible sampling errors.
3. Primary test has 32 arrivals, mean wrong-port probability .01 in the design alternative. Challenge a separate record able to guess at least half the named arrivals. For a binary test use independent fair randomization on out-of-pair outcomes. Include all trials. One-sided size .01, power .95, .002 absolute bias in each rate. Record systematic requirements and decision costs. Other sizes, settings, exposure of the phase and rejected assumptions are diagnostic.

## Search ledger

~~~text
m4698  multipath wave particle duality nearest neighbor visibility optimal guessing probability path cyclic graph adjacent interference time bin which path distinguishability
m4699  discrete cyclic number phase uncertainty cosine variance peak probability bound steepest localization Green function Fourier distribution exact tight minimum periodic lattice
m4700  position momentum uncertainty best constant interpolation inequalities discrete cycle graph maximum norm difference Green function discrete Sobolev interpolation Carlson Landau discrete Ilyin Laptev
m4701  quantum multipath interferometer wave particle duality minimum error discrimination probability correct guess path coherence l1 Bagan tight relation symmetric states
m4702  which path probability record shortest neighbor fringes multi-slit visibility only adjacent pairs guessing probability path information maximum confidence detector distinguishability
m4703  entropic uncertainty conditional min entropy phase error neighboring cyclic qudit measurements distinguishing location phase shift path probability error Fourier bound
m4704  geometrically uniform states Eldar Forney square root measurement symmetric cyclic equal priors minimum error probability square sum eigenvalues
m4705  time bin interferometry differential phase shift distinguishability adjacent bins visibility information leakage phase error tight bounds multipath 2026
m4706  interference neighboring path coherence particle duality guessing probability multipath nearest neighbor visibility density matrix path distinguishability Gabor ancilla 2025 2026
m4707  discrete circle graph Sobolev inequality sharp constant finite cyclic weighted Laplacian l2 infinity Green function optimal interpolation values eigenvalues
m4708  quantum guessing which slit information interference arbitrary phase measurement phase gradient circular variance uniform label Englert multipath visibility duality 2026
m4709  interpolation inequalities sharp constant discrete Laplacian finite periodic boundary cyclic graph finite cycle Green function Sobolev Kametaka Yamagishi infinite lattice
m4710  optimal guessing probability from Fourier measurement distribution arbitrary quantum side information mutually unbiased basis uncertainty relation min max entropy Konig Berta Tomamichel Renner bound min entropy
m4711  which way duality entropic uncertainty min max conditional entropies guessing with phase information Fourier multipath tight bound Coles Mach Zehnder unsymmetrical
m4712  perfect wave particle duality equality quantum conditional entropic uncertainty mutually unbiased discrete Fourier pure state measurement exact conditions saturated symmetric ensemble
m4713  phase visibility adjacent slit multipath coherence first harmonic fringe multipath interferometer phase grating which-path detector Bagan Qureshi nearest neighboring slits
m4714  tight entropic uncertainty relations groups sharp Landau Pollak projector rank one sum uncertainty one probability and expected value kinetic energy Hilbert space Green function interpolation Zelik Ilyin
m4715  site:arxiv.org Coles entropic framework wave particle duality multipath interferometers min entropy max entropy uncertainty relation
m4716  site:arxiv.org conditional uncertainty min max entropy smooth dual mutually unbiased measurements Tomamichel Renner 2011
m4717  multipath complementarity adjacent phase minimum-error discrimination path nearest interference visibility phase shift fringe harmonic cyclic symmetry visibility Englert Jakob Bergou Coles Bagan arxiv 2026
m4718  finite discrete Sobolev inequality best constant discrete periodic Laplacian Green's function finite cycle maximum l infinity discrete Wirtinger best constant Yamagishi cycle positive matrix
m4719  periodic lattice Green function sharp constant point evaluation finite circle cycle graph interpolation inequalities laplacian inverse Kametaka n polygon discrete Sobolev inequality periodic boundary link
m4720  which way multipath detector distinguishability observed visibility nearest-neighbour phase differences time bins detector states entropic uncertainty relation sharp bound neighboring paths 2026
m4721  arbitrary quantum channel loss which-path information interference probability adjacent pair phase scans coherence path distinguishability postselection vacuum environmental information multipath interferometry entropic which way detector
m4722  interferometer loss which way visibility tradeoff unequal efficiency upper bound path knowledge eliminated postselection discarded trials erasure interferometer detector coherence unconditional
m4723  probability guessing computational basis states from environment given fidelity channel adjacent superposition tests sampled edges quantum memory guessing tradeoff dimension cyclic minmax entropic uncertainty interference nearest-neighbor Franson quantum communication
m4724  quantum information disturbance tradeoff state estimation dephasing channel adjacent pulses optimal interference visibility minimum error distinguishability channel paths leakage operational tests uniform phases
m4725  quantum measurement error tradeoff observable complementary information spread witness disturbance Wootters Zurek path detector phase loss visibility unconditional Englert N-path
~~~

## Geometric follow-up after the first fit

The extremum suggested an explicit distance profile. [Jorgenson, Karlsson and Smajlović, J. Math. Anal. Appl.](https://www.sciencedirect.com/science/article/pii/S0022247X24003767), [Proposition 7](https://arxiv.org/abs/2305.00202), compute the discrete-circle resolvent, including more general twisted conditions. Compare the untwisted two-direction kernel with one exponential of the minimum circular distance, fitting each to the same measured error. Keep the named readout fixed. Test sizes 3 through 64 from the original grid. Count any ties and do not interpret a fit as the actual motion of a wave.

First run exposed cancellation at exact zero surviving error when the survival probability was .8. An error of order machine epsilon at a square-root endpoint produced a $3.51\,10^{-8}$ discrepancy. Evaluate squared differences and the norm in discarded modes directly. The position-space optimizer also returned one non-success status. Retain that row and verify the bound separately.
~~~text
m4726  cycle graph inverse tridiagonal circulant Green function closed form geometric decay shortest path distance Laplacian periodic lattice two exponentials
m4727  massive Green function discrete Laplacian on cycle hyperbolic cosine Chebyshev resolvent formula n cycle periodization
m4728  cyclic symmetric discrimination detector state wave packet minimizing neighboring visibility for fixed central mass cyclic exponential profile optimal uncertainty sharp path detector Green function normalized height nearest path cutoff
m4729  "The resolvent kernel on the discrete circle" DOI Jorgenson
~~~
