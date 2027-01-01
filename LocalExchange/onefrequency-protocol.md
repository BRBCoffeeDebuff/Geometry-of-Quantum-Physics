# 72V · Can three delayed correlations and one fringe rate force a whole oscillator ladder?

1 January 2027 UTC · [Source 505d0728](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/505d0728f47e35f6d56ada2bacab29d4156f9732) · [Plan](../RESEARCH_PLAN.md)

## Precise target

Combine the [72U visibility test](fourthpower.md) with **one real stationary two-point function** observed at zero and three nonzero delays. Allow a faithful stationary mixture and hidden degeneracy. Use a lower-bounded clock generator K with finite-dimensional eigenspaces and a complete eigenbasis, and a self-adjoint pulse generator X with finite second moment. Take the second pulse generator to be the first after a quarter period. Test whether these observables force oscillator matrix elements and integer differences in the clock generator for the allowed kicks. Omit any separately assumed number operator or irreducibility. Do not assume that a clock frequency is a calorimeter reading. Challenge the inference with equal two-point functions, aliases, shifted ladders and a clock with no bottom.

## Literature screen

* [23C](../StateGeometry/time.md) already tests time aliases. [Joint frequency estimation, §3.2](https://arxiv.org/pdf/1508.05723#page=4), arXiv, combines two undersampled sequences. [Positive finite-rank moment structure, Theorem 7.1](https://arxiv.org/pdf/1506.05566#page=18), arXiv version, treats related Toeplitz operators. Positivity, exponential decomposition, trigonometric annihilation and irrational timing are old methods. We use just two nonnegative residuals on a positive spectral measure with no upper frequency bound. Exact sampling and finite precision must be separated.
* [Medenjak et al., Eq. (9)](https://arxiv.org/pdf/2003.01035#page=5), [SciPost Phys.](https://doi.org/10.21468/SciPostPhys.9.1.003), use operators of definite time frequency in response theory. [Dereziński, Theorem 4](https://arxiv.org/pdf/math-ph/0511030#page=12), [published lectures](https://doi.org/10.1007/3-540-32579-4_3), already gives the multiplicity version of the Stone–von Neumann theorem **from a regular Weyl representation**. The oscillator and multiplicity spaces are standard. The proposed difference is the route from a few correlations and the small-square visibility to a regular oscillator, including domain control.
* [Talkner et al., Eqs. (35)–(37)](https://arxiv.org/pdf/0803.2808#page=6), [PRE](https://doi.org/10.1103/PhysRevE.78.011115), give the forced thermal oscillator's discrete work law and symmetry. [An et al., Fig. 1 and discussion of two energy measurements](https://arxiv.org/pdf/1409.4485#page=4), [Nature Physics](https://doi.org/10.1038/nphys3197), implement a driven trapped-ion oscillator comparison with calibrated phonon readings. Those predictions and operational strategies are prior work. No novelty is claimed for the counted distribution or oscillator representation.
* Also searched Kohn modes, ladder algebras, thermal structure factors, deformed oscillators, recent dynamical symmetries and spectroscopy. [A nonlinearity measure](https://doi.org/10.1103/PhysRevA.90.012104) compares stationary states to Gaussian states. The control here changes transition strengths while retaining the same observed frequencies. Access to some papers was limited to metadata or excerpts. No priority claim.

## Register before calculation

Use time units in which the target angular frequency is one. Let $\tau=\pi/2$ and $u=\sqrt2\,\tau$. Compare the cosine correlations at $2\tau,u,2u$, normalized by the zero-delay variance. Require nonzero X. Apply the [72U](fourthpower.md) visibility rate to X and its delayed copy at $\tau$. Work out whether the frequency restriction itself supplies enough regularity. Keep the clock and the physical energy separate.

Test a thermal law proportional to $2^{-n}$ with oscillator coefficients $\sqrt{n/2}$. A broken drive multiplies the squared coefficients by $1+.6(-1)^n$ then rescales to match the variance. Test two ladders shifted by zero and $\sqrt2/3$ and frequencies $1+4k$ for $1\le k\le10^4$. Check a time outside the three samples and retain a close high-frequency alias. Compare explicit time evolution and spectral sums, matrix exponentials at dimensions 16, 32, 64, 128, the independent oscillator counting law and the small-loop coefficient. Target $10^{-9}$ for finite algebra and correlation checks, $10^{-6}$ total variation from the oscillator distribution at the largest cutoff. Test finite loop sizes then extrapolate only analytically.

Use two ideal projective readings of the **clock generator** surrounding the kick $e^{isX}$, all outcomes kept. Hold out $s=.5,1,\sqrt2$. For the primary $\sqrt2$ compare no-change rates in the ordinary and deformed models at the midpoint of their calculated probabilities, with .002 absolute calibration bias allowed per model. Use 100,000 independent launches, 1,000 as a pilot, seed 72022 and five standard errors plus two counts. Require both risks below .001 or preserve failed separation. Calibrate time, X gains, initial mixture, clock resolution, degeneracy, losses, initial measurement disturbance and coherence separately. A wave register with the same matrices has identical output intensities. Converting them to counts adds a readout assumption.

## Search log

~~~text
Stone von Neumann theorem multiplicity arbitrary regular Weyl representation tensor product commutant harmonic oscillator rotation symplectic implementation
site:arxiv.org oscillator Hamiltonian rotation Weyl covariance irreducible multiplicity Fock number generator phase rotations
site:arxiv.org quantum harmonic oscillator work statistics forced displacement characteristic function Talkner Jarzynski integer energy difference thermal
site:arxiv.org energy transfer distribution monochromatic KMS oscillator Weyl work distribution detailed balance spontaneous emission
site:arxiv.org harmonic oscillator displaced thermal state Skellam distribution energy work emission absorption ratios multiphonon transitions
site:arxiv.org Weyl algebra dynamics one mode KMS uniqueness thermal harmonic oscillator quasi-free regular
site:arxiv.org Stone von Neumann regular representation finite dimensions P Q with multiplicity Weyl counterexamples non irreducible direct integral
site:arxiv.org quantum oscillator Weyl rotation number operator uniqueness phase covariance Hamiltonian generator positive energy reducible
site:arxiv.org oscillator rotation spectrum stroboscopic alias uniqueness quantum dynamics two times energy gaps phase
site:arxiv.org harmonic oscillator characterization two point function sum rule single spectral line commutation relation ladder from dynamics thermal states exact eigenoperator
site:arxiv.org spectrum generating algebra oscillator eigenoperator [H,A] equally spaced levels exact spectrum Liouvillian time autocorrelation finite temperature
site:arxiv.org Kohn theorem single mode oscillator strength saturation dipole mode exact ladder interactions single frequency center of mass
site:arxiv.org monochromatic quantum correlation function thermal KMS single frequency bosonic mode oscillator two point function spectral line
site:arxiv.org dynamic structure factor harmonic oscillator delta peaks thermal Bessel function elastic neutron scattering work distribution quantum fluctuation classical
site:arxiv.org energy momentum transfer Arveson spectrum frequency transfer support atomic local observables periodic automorphisms
site:arxiv.org unitary displacement Weyl relation harmonic oscillator rotation phase gate spin echo commutator closed force loops
site:arxiv.org "Stone-von Neumann" multiplicity space representation Dereziński theorem finite degrees freedom canonical commutation
site:arxiv.org two point correlation function single spectral line oscillations get eigenoperators dynamical symmetries finite temperature Mazur bounds quasi-local
site:arxiv.org single frequency dynamics autocorrelation conserved charges dynamical symmetry finite temperatures operator reconstruction eigenoperators 2025 2026
"Stone-von Neumann" Derezinski introduction representations CCR arbitrary multiplicity Schrödinger theorem arxiv
site:arxiv.org "oscillator" "spectrum generating" ladder [a,a^dagger] eigenoperator [H,a] bosonic exact towers Hamiltonian degeneracy proof
site:arxiv.org quasifree upper lower harmonic oscillator Gibbs Weyl KMS characterization ladder creation annihilation regular single spectral line
site:arxiv.org one frequency commutators autocorrelation tridiagonal harmonic oscillator quantum equilibrium exact ladder representations Kohn theorem
site:arxiv.org finite temperature delta peaks dynamical susceptibility eigenoperators persistent oscillations frequency Mazur spectrum generating algebra
site:arxiv.org time correlation positive definite Lehmann spectral representation quantum thermal equilibrium two point structure factor
site:arxiv.org "Statistics of work performed on a forced quantum oscillator" characteristic function 2025 measurement trap thermal
site:arxiv.org partial oscillator quantum harmonic oscillator displaced thermal states energy changes probabilities Bessel Skellam characteristic function Crooks detailed balance
site:arxiv.org eigenoperators Liouvillian exact periodicity thermal states energy spectrum Arveson transfer 2026 bosonic
site:arxiv.org thermal autocorrelation function test harmonicity quantum system harmonic generation oscillator nonlinear commutator tomography
characteristic function support cos two frequencies irrational times equality variance autocorrelation annihilating filter sparse line positive spectral measure sampled identifiability
quantum thermal single mode verification using four samples autocorrelation two incommensurate times frequency aliasing test support moment positive measure
site:arxiv.org frequency estimation aliasing irrational sampling two incommensurate sampling rates Prony sub Nyquist spectral samples signal processing
site:arxiv.org positive trigonometric moment unique rank deficient Toeplitz matrix exponential sums Caratheodory Fejer annihilating polynomial spectral line
site:arxiv.org stroboscopic energy estimation quantum Hamiltonian aliasing ambiguity multiple sampling rates phase estimation unbounded spectrum 2026
site:arxiv.org "spectrum generating" "dynamical symmetries" quantum towers harmonic oscillator commutator 2026 normal bosonic modes real time correlation
site:arxiv.org equilibrium single frequency dynamic structure factor Kohn theorem harmonic ladder interaction center of mass oscillator exact dipole mode
site:arxiv.org truncated oscillator experiment work distribution trap ion single quantum work driven oscillator energy phonon 2025
site:arxiv.org QFT Glauber coherent state ladder oscillator spectrum proof uniqueness Heisenberg representations positive energy Fock vacuum condition
one frequency plus commutator quadrature harmonic oscillator characterization deformed oscillator nonlinear transitions structure function statistical cumulants
site:arxiv.org exact characterization harmonic oscillator generalized deformed oscillator Fock representations structure function commutator boson weights square root n
site:arxiv.org quantification oscillator harmonicity deviations harmonic oscillator nonlinearity commutator bosonic verification self-testing canonical commutation relations
site:arxiv.org trapped ion two time measurement work distribution forced oscillator Jarzynski experiment An 2015
Kohn theorem generalized center of mass decoupling harmonic potential dipole mode commutation relations ladder operator harmonic dynamics interacting cold atoms
site:arxiv.org forced harmonic oscillator thermal work distribution trapped ion closed quantum system Jarzynski Ramsey occupation excitation no work
site:arxiv.org "harmonic oscillator" boson reconstruction thermal autocorrelation function measure phase spectroscopy stationarity uncertainty saturation
~~~
