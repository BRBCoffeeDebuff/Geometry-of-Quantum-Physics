# 23D · What does a finite camera tell us about momentum?

28 December 2026 · [Input 70cea48](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/70cea4873216b8c99d3511b5601f6b64796ec8df) · [Research plan](../RESEARCH_PLAN.md)

**Smallest claims to check.** What physical continuum assumptions are needed to extend a finite mixer description to unbounded position and momentum? On the real line with a calibrated shift law, can we recover the minimum possible momentum spread for a given position density by successively refining a grid? For one finite field of view and only the total outside mass known, how strong a bound survives? Separate optimal completion of a histogram from optimal kinetic energy in the continuum.

## Prior results checked before calculation

| Source, public manuscript numbering | What is established and what is different |
|---|---|
| [Corichi, Vukašinac & Zapata, p. 11](https://arxiv.org/pdf/0704.0007#page=11) · [Phys. Rev. D](https://doi.org/10.1103/PhysRevD.76.044016) and [Bahr & Liegener, Eq. 84 and discussion of momentum](https://arxiv.org/pdf/2101.02676#page=12) · [Class. Quantum Grav.](https://doi.org/10.1088/1361-6382/ac5050) | Step-function embeddings, inequivalent refinements and subtle domains are prior work. State the assumptions explicitly when applying them on the line. |
| [Carmeli, Heinonen & Toigo, Propositions 1 and 2](https://arxiv.org/pdf/quant-ph/0403108#page=4) · [J. Math. Phys.](https://doi.org/10.1063/1.1739296) and [Bonneau, Faraut & Valent, §§5.1–5.3](https://arxiv.org/pdf/quant-ph/0103153#page=7) · [Am. J. Phys.](https://doi.org/10.1119/1.1328351) | Position smearings and self-adjoint momentum domains on the line, half-line and interval. A camera response is a separate calibration. |
| [Fröwis, Sekatski & Dür, Eq. 3](https://arxiv.org/pdf/1509.03334#page=2) · [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.116.090801) | Closest finite measurement result. Quantum Fisher information is bounded below by four times the squared angle of the measured probability square roots divided by squared shift. Applies to mixed states too. Under exact shift covariance a full regular pixel grid supplies both distributions from one histogram. The base angle bound is known. |
| [Hall, Eqs. 12–13](https://arxiv.org/pdf/quant-ph/9912055#page=5) · [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.62.012107) | Position Fisher length determines nonclassical momentum spread. Check recovery of the continuum functional from a monotone sequence of shifted histograms, including infinite values. |
| [Toscano et al., §5 discussion of histograms, pp. 18–19](https://arxiv.org/pdf/1805.00782#page=18) · [Entropy](https://doi.org/10.3390/e20060454) and [Schürmann, Hoffmann & Görlich, Eq. 7](https://arxiv.org/pdf/2211.14724#page=1) · [Phys. Lett. A](https://doi.org/10.1016/j.physleta.2023.128787) | Coarse-grained uncertainty and the sharp one-slit support bound. Check that a one-shift inequality can be loose even with exact data. |
| [Lammert, Theorem 3.1](https://arxiv.org/pdf/0908.1263#page=11) · [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.82.012109) | Constrained optimization of the energy at coarse cell densities is an existing density functional problem. Bounding just one overlap has a more limited goal. |

Screen covered earlier continuum embeddings, later operator tests, quantum Fisher metrology, shifted probability overlaps, discrete gradients, truncated measurements, coarse density functional theory and adjacent lattice amplitudes. I found no exact comparison for the proposed two unobserved tails and successive grids in these sources. This is a limited search of public material, with incomplete forward citation coverage. No originality claim.

## Comparison fixed before running

* One normalized scalar field on a line, a translation by a pixel width $h$, and uniform bins. Standard quantum comparison uses the Fourier distribution of wave number $k$ and $P=\kappa k$ with an independent action calibration. Classical complex waves under a Fourier analyzer give the same normalized spatial spectrum. Use a single normalized incident distribution. No frequency or position postselection. A finite frame supplies contiguous bin weights plus one calibrated outside fraction. Test whether the latter can be set to zero or renormalized away.
* Attempt the exact maximum of the **full shift affinity** over every nonnegative completion of the two tails at fixed total outside mass. Check all edge cases, especially one bin, outside mass zero, vanishing endpoints and no registered light. Test monotonicity under doubling the resolution and under enlarging the frame. Contrast with a coarse event collecting all unknown terms together. A negative inferred bound, a bound above actual standard deviation, a decrease under ideal refinement, or a legal larger affinity refutes the proposed result.
* Cases include unit position standard deviation Gaussian, freely varied quadratic phase, a compact cosine on $[-1,1]$, an abrupt uniform aperture, a node and a mixture of opposite linear phase gradients. For a standard Gaussian use frame $[-1,1]$ and 2, 4, 8, 16 and 32 bins as primary finite-frame sequence. Hold out wider frames. Compare integrated probabilities, angular constraints and analytic momentum limits. Refine sampling of the Fourier integral separately from camera resolution. Do not infer finite momentum variance from a truncated transform. Require probability and angle inequalities to absolute $10^{-9}$ on the tested grids. Record deterministic Fourier truncation separately.
* For independent completion checks use seed 230026 and at least 100 random finite frames with random completions. Optimize truncated tails numerically without using a maximizing formula as the start. Require no violation above $10^{-9}$ and convergence within $10^{-6}$ in well-conditioned cases with moderate missing mass and nonzero edges at sufficient truncation. Preserve slow cases.
* For a possible bench comparison preselect the four-bin standard Gaussian frame, unit width scale and a null with momentum spread below the derived lower bound. Specify simultaneous sampling and calibration errors, how escaped light is monitored, what aperture blur would change, and the additional assumptions needed to compare with an actual momentum measurement. This would check the apparatus and the common wave model. No fundamental discrepancy predicted.

## Search record

Web queries except v20, which used scholarly search and returned no matches.

~~~text
v1  site:arxiv.org quantum mechanics reconstruction continuous position momentum spatial translations imprimitivity system Stone von Neumann theorem sharp localization real line Mackey multiplicity
v1  site:arxiv.org quantum theory continuum limit finite dimensional approximations canonical commutation relations Schwinger Weyl position momentum finite systems limits continuum lattice
v2  site:arxiv.org continuum limit quantum mechanics direct limit Hilbert spaces embeddings dyadic partitions step functions position momentum nested operators translation inductive limit Dittrich Bahr
v2  site:arxiv.org quantum mechanics continuum limit inductive limit coarse graining dyadic embedded Hilbert space lattice refinement cylinder consistency momentum translations L2 circle
v3  site:arxiv.org refining measurements dyadic partitions projectors measurement position quantum mechanics L2 continuum from qubits wavelet Haar coarse graining consistency equal refinement amplitudes measure
v3  site:arxiv.org MRA Haar scaling function translate dyadic refinement nested box supports uniqueness measure continuum mechanics projective Hilbert space inductive embedding discretized continuous quantum theory
v4  site:arxiv.org continuum limit quantum mechanics polymer quantization dyadic coarse graining states Hilbert spaces Corichi Vukasinac Zapata step functions real line Schrodinger
v4  site:arxiv.org continuous translations on position wavefunctions phases gauge uniqueness systems of imprimitivity Mackey induced position eigenvectors photon single particle position L2(R) covariant probability observables
v5  site:arxiv.org uncertainty relations position momentum finite resolution detectors bins sharp bounds momentum spread pixel coarse graining variances Toscano Rudnicki review
v5  site:arxiv.org Schrödinger position momentum commutator domains self-adjoint operator boundary circle angle uncertainty boundary jumps resolution discontinuous wave functions
v6  site:arxiv.org finite pixel histogram position probabilities determine lower bound minimum kinetic energy Fisher information minimization average bin probabilities momentum variance quantum state spatial resolution
v6  site:arxiv.org quantum uncertainty coarse grained position measurement histogram kinetic energy lower bound discrete gradient Hellinger Bhattacharyya overlap shift variance
v7  site:arxiv.org variational lower bound kinetic energy from position bin probabilities momentum variance discrete derivative Feldmann finite differences modulus of wavefunction Hellinger Fisher binning
v7  site:arxiv.org quantum speed limit translations overlap bound probability distributions position shifted momentum variance Bhattacharyya spatial translations lower bound Fisher information finite states
v8  site:arxiv.org coarse grained density functional theory Lammert kinetic energy minimum density constraint cells potential step function Lagrange multipliers coarse grained V-representability
v8  site:arxiv.org single particle quantum minimum of kinetic energy given integrals of density on cells coarse grained quantum density functional theory Hohenberg Kohn Lieb Lammert
v9  site:arxiv.org "quantum mechanics" "minimum Fisher information" interpolation coarse observations constraints histograms average piecewise constant potential Schrödinger density estimation binned data
v9  "Fisher information" minimum histogram binned data estimation Fisher minimum interpolation piecewise constant potential Schrödinger square root probability constraints
v10  site:arxiv.org finite difference Fisher information Hellinger distinguishability translational Fisher information bound discrete shifted distributions Bhattacharyya coefficient kinetic energy variance Hall
v10  site:arxiv.org bound momentum spread spatial shift Bhattacharyya overlap position probability wavefunction quantum speed limit kinetic energy particle translated copies uncertainty
v11  site:arxiv.org translation covariant sharp observables position real line Mackey imprimitivity theorem Carmeli Toigo Cassinelli covariant position momentum observables multiplicity covariant phase space
v11  site:arxiv.org Mackey imprimitivity unique canonical projection position transitive multiplicity L2 line unitary representations induced translation position measurement quantum mechanics
v12  site:arxiv.org inductive limit Hilbert spaces continuum observables wavelets Haar embeddings contraction discrete momentum operators Bahr Liegener coarse graining continuum renormalisation cylindrical consistency quantum mechanics
v12  site:arxiv.org continuum limit Hilbert spaces embedding quantum mechanics cylindrical consistency position operator momentum derivative not defined Haar piecewise constant lattice embedding wavelet operators renormalisation
v13  site:arxiv.org Fisher information Hellinger discretization lower bound finite differences Bhattacharyya finite shift data processing Fisher convergence Sobolev norm H1 dyadic projections probability distribution
v13  site:arxiv.org estimating quantum Fisher information coarse-graining histogram Hellinger distance finite displacement lower bound shift fidelity measurement qubit Pezze Smerzi Hellinger speed limit
v14  site:arxiv.org "lower bound" "kinetic energy" coarse density difference squares cell averages mass probability lattice Weizsacker density Hellinger finite differences graph bound quantum density functional theory
v14  site:arxiv.org position measurements pixelation momentum variance constraints shifted position bins wave function finite resolution optimal uncertainty lower bound Fisher concentration finite detector sensitivity
v15  "discrete Fisher information" "square roots" "convergence" density histogram discrete distribution square roots finite difference lower semicontinuity Sobolev approximation
v15  site:arxiv.org "discrete Fisher information" square root probability mass function lower bound continuum limit difference quotients square root quantum
v16  site:arxiv.org "Hellinger" distance "quantum Fisher information" Bhattacharyya coefficient arccos lower bound finite shifts probability distributions Pezze Smerzi Mandelstam Tamm Braunstein Caves
v16  site:arxiv.org lower bounds quantum fisher information finite shifts arccos classical fidelity measurements Hellinger distribution Fröwis
v17  site:arxiv.org momentum variance coarse grained position histogram incidence angle adjacent probabilities Hellinger angle bound momentum uncertainty measurements pixel bin shift wave function Hall
v17  "Fisher information" histogram "arccos" shifted distributions "Bhattacharyya" lower bound coarse graining angular distance position measurement gradient Fubini-Study
v18  "momentum" "uncertainty" position probability coarse grained detector bins "histogram" Hellinger position derivatives quantum uncertainty minimum Fisher information
v18  site:arxiv.org finite lattice discretization Fisher information approximate expression neighboring probability distribution convergence Hellinger difference quotients kinetic energy derivative discrete variational functional
v19  site:arxiv.org "position measurement" "momentum variance" lower bound single slit diffraction minimum uncertainty width support optimal wavefunction Dirichlet Schurmann
v19  site:arxiv.org Fisher information exact continuum limit coarse graining by cells quantum Fisher information discrete Hellinger probability difference distribution asymptotic energy density
v20  site:arxiv.org discrete approximation total Fisher information finite volumes convergence gradient square roots densities monotonicity Dirichlet forms lattice Fisher discrete-to-continuum limit sqrt density liminf
v20  site:arxiv.org dyadic refinements discrete gradient Hellinger angle translates convergence histogram coarse graining Fisher information spatial shift lower bound quantum metrology
v21  "Hellinger" "tail" adjacent probabilities unknown missing histogram bins sharp bound shift Bhattacharyya overlap probability mass function discrete translation geometric tails
v21  site:arxiv.org quantum Fisher lower bound incomplete measurement missing probabilities outcome statistics classical fidelity Bhattacharyya coarse graining finite measurement precision incomplete tails measurement data
v22  "Fisher information" incomplete histogram tail bounds unknown mass truncated measurements shift family adjacent probabilities kinetic energy estimation missing counts detector window
v22  site:arxiv.org maximum lag one autocorrelation norm fixed finite window optimal continuation geometric sequence semi-infinite chain discrete Dirichlet energy truncated wavefunction unknown tail
v23  site:arxiv.org optimal adjacent coherence shifted overlap under fixed mass probability concentration region localization discrete chain bound first site semi-infinite tight binding potential geometric decay arccos Fisher
v23  "ground state" "semi-infinite" "tight-binding" single impurity edge chain bound state exponential localized wavefunction fixed probability discrete
v24  site:arxiv.org quantum Fisher metrology incomplete data measurement statistics classical fidelity coarse graining finite resolution shifted distribution Fröwis bound Hellinger distance Cramer Rao subsequent experiments
v24  site:arxiv.org generating lower bounds on quantum Fisher information observation fixed detector coarse graining probabilities data processing refinement missing tails Hellinger measurements finite
v25  site:arxiv.org slit support wavefunction momentum spread lower bound pi Schurmann Hoffmann uncertainty slit variance bound Dirichlet photon single slit
v25  site:arxiv.org quantum mechanical momentum self-adjoint boundary conditions interval circle momentum operator commutation domain Bonneau Faraut Valent
~~~

## Additional question before the first run

Can the finite-frame sequence converge to the **best** lower bound with a known density only inside the window? Search sharp interpolation, half-line boundary traces, exponential tails and censored location statistics. [Zelik & Ilyin, Eq. 1.1 and sources 10, 15 and 23, pp. 1–2, Theorem 3.1](https://arxiv.org/pdf/1303.0957#page=2) (public manuscript) give the sharp interpolation context. Apply the elementary first-derivative bound to two exterior half-lines with a shared unknown mass split. The trace inequality itself is established. The [censoring search](https://www.sciencedirect.com/science/article/pii/S0167715205000404) concerned parametric observation models, with only partial access. We require no assumed shape outside. Check analytical endpoint terms, zero endpoints and nonattainment. For a unit Gaussian on the primary frame compare through at least 1024 bins against the derived variational limit, with absolute error below 0.001 at the finest resolution. This criterion is about discretization, independent of planned detector uncertainty.

~~~text
v26  "Fisher information" lower bound "tails" fixed functional probability outside interval values density endpoints sharp exponential distribution truncation censored statistics
v26  site:arxiv.org Fisher information truncated distribution boundary density values exponential tails inequality Cauchy Schwartz trace theorem optimal extension energy outside interval
v27  site:arxiv.org sharp trace inequality half line H1 boundary value integral derivative L2 optimizer exponential sharp Sobolev trace Agmon two half lines quantum exterior mass
v27  site:arxiv.org minimum kinetic energy known density on interval unknown outside variational bound exponential tails Fisher information truncated density quantum wavefunction
v28  "Fisher information" "censored data" location family interval censoring type I lower bounds tails hazard functions missing information location distributions exponential tails Cramér Rao
v28  "Fisher information" interval censoring location model Fisher information left right censored contributions squared density survival function asymptotic discrete measurement location grouped data
v29  site:arxiv.org estimating location Fisher information censored tails exact formula censored observation optimal distribution exponential tail boundary density score shift limited detector interval
v29  site:arxiv.org quantum Fisher information measurement restricted position aperture single photon imaging position incomplete data censored estimation sharp momentum variance distribution near-field finite interval
v30  "Agmon" "half-line" sharp inequality constant L2 graph exponential edge sup norm sharp pointwise trace Sobolev inequality star graph square norm soliton
v30  "Fisher information" censoring location parameter exact tails interval censoring calculation "score" information observed formula log density pdf left right type I location model Fisher information
v31  site:arxiv.org "sharp" "Sobolev inequality" point evaluation exponential H1 interpolation inequality L2 derivative norm exponential sharp inequality R 1D Carlson Levin
v31  site:arxiv.org Cauchy Schwarz uncertainty principle half line sharp point evaluation function boundary exponential Gagliardo Nirenberg trace L2 functions
v32  site:arxiv.org Zelik Ilyin interpolation inequalities 1D Sobolev Agmon sharp "exponential" function on real line derivative extremal Green function Ilyin interpolation inequalities discrete
v32  site:arxiv.org sharp multiplicative inequality H1(R) extremal real line Ilyin Green functions exponential pointwise inequality Agmon Taikov Carlson
~~~
