# 72Q · Can one closed phase loop bound the spread of a positive gain?

1 January 2027 UTC · [Source 8ab7a9bc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8ab7a9bce8fe18157c33f8f2d9e66d7754a0716b) · [Plan](../RESEARCH_PLAN.md)

## Small claim and overlap

Start from an explicitly controlled Weyl representation of a central scale and a pair of quadratures. Compare a four-kick loop of calibrated signed area a with the phase for gain one. Screen whether one controlled phase and a known positive mean suffice to bound **mean absolute departure** from one without a spectral cutoff. Also test if a scalar but unknown phase suffices in the two-laboratory problem of [72O](commonvector.md). Keep the strong extra physical assumption of accessible coherent displacements explicit.

* [Pikovski et al., Eq. (4)](https://arxiv.org/pdf/1111.1979#page=3), [Nature Physics](https://doi.org/10.1038/nphys2262), use four optomechanical kicks with a photon-number-controlled displacement. [Armata et al., Eq. (4) and discussion](https://arxiv.org/pdf/1604.05679#page=2), [PRA](https://doi.org/10.1103/PhysRevA.93.063862), show why such a phase can have a classical counterpart. [Bose and Patra, Eq. (4) and p. 4](https://arxiv.org/pdf/2612.27522#page=2), December 2026 arXiv preprint, study projected commutation algebras. The group identity and signed area are prior work.
* [Czachor, Sec. 4](https://arxiv.org/pdf/hep-th/0304144#page=5), [J. Nonlinear Math. Phys.](https://doi.org/10.2991/jnmp.2004.11.s1.10), discusses reducible canonical commutation relations. The present common nonnegative scale is a particular comparison model. [70W](onecenter.md) derives polynomial contractions under field premises. [70Z](sharpcriterion.md) explains why assuming sharp field operations on the original space adds content.
* [Chau, Eqs. (11), (14)–(15)](https://arxiv.org/pdf/1003.0726#page=2), [PRA](https://doi.org/10.1103/PhysRevA.81.062133), bounds speed by absolute deviation from a median. See also [later sharp Margolus–Levitin work, Theorems 1–2](https://arxiv.org/abs/2305.10101), arXiv version. Here a **reference-sensitive** return probability at one area is given, and we ask how large the first absolute moment about a known mean can be. The modulus of a characteristic function alone is a different measurement.
* [Moment inequalities by convex optimization](https://flora.insead.edu/fichiersti_wp/inseadwp2000/2000-62.pdf), Bertsimas and Popescu working paper, and [72A](rawdelay-protocol.md) cover moment duality and randomized characteristic function tests. The closest search hits do not settle priority for the specific one-area comparison. Also screened phase wrapping, multiple wavelengths and recent optomechanical tests. Only indexed results or abstracts for some work, including the general moment paper.

## Register before computation

Fix the positive squared gain with mean one, in units set by independent calibration. Derive a bound on the loop error probability as a function of the mean absolute departure and try to attain it. Investigate a at $\pi/2,\pi,3\pi/2$ with a full turn, sign reversal, swapped order, open loop and rare outliers as controls. Preserve an example that hides variance or breaks the result without the mean. Test the proposed worst case with independent linear programming over positive grids and finite oscillator matrix exponentials, increasing cutoff and grid range separately. Compare analytic lower limits with explicit approaching laws. Target matrix error below $10^{-8}$ on gains up to two at the final cutoff. Require no LP violation beyond $10^{-8}$. Gains above the numerical oscillator range enter analytical tests only.

Primary measurement at $a=\pi$. Use an ideal path qubit and a stable phase bypass. Score the nominally dark output. Count all launches, including losses in the calibration allowance. Null fixed gain one versus any positive law with mean within .01 of one and absolute departure about one at least .20. Test the symmetric pair .8 and 1.2 as one alternative. At 5,000 independent preparations reject the fixed model at observed dark fraction at least .010. Seek both risks below .001 for the whole alternative class allowing .002 absolute bias per prediction, or report failure. At 500 launches only check sampling. Use seed 72017, five standard errors plus two counts. Independently check the mean, signed loop area, inverse kick calibration, visibility, bypass drift, loss and state-dependent exposure. Compare against a classical phase modulator. This is a control test, with no presumed link from the loop area to a universal spacing of detector action.

## Search log

~~~text
closed loop Weyl displacement commutator phase area continuous variables oscillator signature quantization canonical commutation Planck constant measurement optical pulse loop
reducible representations CCR central commutator operator Weyl form noncanonical quantization photons Czachor effective hbar field commutator phase action
quantum Weyl algebra symplectic form central elements spacelike nonlocal observables quantum field reconstruction Maxwell field center quotient localizable presymplectic
Weyl relations superselection Planck constant variable shared hbar central extension Heisenberg group different central characters
two incommensurate wavelengths phase ambiguity unwrapping finite range approximate common phase stable Ramsey interferometer
coherent measurement quantum phase geometric controlled displacement four pulse phase experiment mechanical oscillator Pikovski commutator 2026
Weyl group commutator phase loop probes action geometric phase interferometric central scale conditional vacuum direct integral quantum fields
local CCR algebra center commutator pure phases factor universal Planck scale derivation independent subsystems quantum mechanics projective representations
later 2025 2026 geometric phase optomechanical pulse loop classical explanation testing commutator radiation pressure optical field geometric phase
modular variable uncertainty displacement interferometry two irrational times quantum calibration Weyl central phase algebra
Pikovski probing Planck scale physics quantum optics four optical pulses displacement commutator arxiv bosonic phase space Eq
quantum optomechanics geometric phase classical explanation four pulses optomechanical phase quantumness Pikovski arxiv photon number
site:arxiv.org "geometric phase" "optomechanical" classical optical phase four pulses Khosla Vanner 2017
site:arxiv.org reducible CCR Czachor Weyl relation center phase oscillator direct integral commutation identity
probability distribution mean one positive random variable periodic characteristic function distance mean absolute deviation bound lattice aliases sine one point Markov
energy expectation lower bounded survival amplitude Margolus Levitin chord distance small time quantum speed limit variance lower tail mean absolute energy deviation fidelity
classical Fourier bound deviations one frequency cosine expected shortfall nonnegative mean lattice period stability for distributions phase wrapped
site:arxiv.org 2026 optomechanical geometric phase nonlinear commutator proposals quantum classical pulsed light gravity follow-up Pikovski Bose
site:arxiv.org "mean absolute deviation" "quantum speed limit" energy eigenvalues expectation of energy Chau)
convex envelope sine squared characteristic function mean absolute deviation sharp bound support [0 infinity) moments generalized Chebyshev extrema
"characteristic function" "mean absolute deviation" sharp inequality one frequency probability cosine lower positive support excess deviation
quantum speed limit mean absolute deviation Chau survival probability optimal energy distributions expectation cosine convex envelope bounds
bounded mean moment problem trigonometric payoff convex envelope mean preserving spread Riesz sharp probability inequalities Winkler Bertsimas Popescu
optimal phase interrogation delay Ramsey verification bounded mean positive spectra frequency mismatch convex envelope wrapped phase
Gaussian scale mixtures detection characteristic function random gain law exponential Weyl phase loops two-point distribution absolute deviation
site:arxiv.org "Tight upper bound" Chau mean absolute deviation median Margolus 2010
site:arxiv.org quantum speed limit arbitrary absolute moments Chau fidelity bound generalization first moment deviation 2026
site:arxiv.org general moment inequality Bertsimas Popescu tight generalized moment bound convex hull extremal distributions theorem
~~~
