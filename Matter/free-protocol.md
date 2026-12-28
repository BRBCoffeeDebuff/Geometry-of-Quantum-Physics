# 25A · What could an ordinary recoil measurement miss?

28 December 2026 UTC · Starting commit a0793c6632c879c87688db56582f8e6abff1a2cf. The [previous audit](../Composition/remote.md) restricts the joint router to a common apparatus. Here we grant complex scalar waves, position tests and unitary evolution and ask how much of the free dynamics follows. No physical data.

**Smallest question.** Can translation symmetry, one repeatable momentum increment, the center and width of a freely expanding Gaussian distinguish the usual kinetic energy from every smooth positive-curvature alternative? If they fail, can centroids of two more inputs bound the error in predicting another measurement?

## Prior results checked before calculation

| Source and location | What is already supplied and what differs |
|---|---|
| [Rigolin, Phys. Rev. A 109 (2024)](https://doi.org/10.1103/PhysRevA.109.052209), [§III, Eq. 44](https://arxiv.org/pdf/2403.15555) | Galilean covariance and de Broglie relations with a differential wave equation give Schrödinger evolution. Boost symmetry as a source of the kinetic term is prior work. We compare exact boosts to a restricted set of actual shifts. |
| [Al-Hashimi and Wiese, Ann. Phys. 324 (2009)](https://doi.org/10.1016/j.aop.2009.09.001), [Eqs. 2.1, 2.4–2.7](https://arxiv.org/pdf/0907.5178) | Closest packet theorem. Arbitrary dispersion gives the centroid and the variance polynomial including covariance. We grant it. Measuring a momentum–velocity cross moment with two input shapes and using it to restrict future predictions is the question here. |
| [Gupta et al., PRL 89 (2002)](https://doi.org/10.1103/PhysRevLett.89.140401), [Eq. 3](https://arxiv.org/pdf/cond-mat/0202452) | Measured recoil via contrast oscillations of three paths in sodium. Our two internal arms and ideal kicks are simpler, with no experimental accuracy implied. |
| [Amelino-Camelia et al., preprint examined, Eq. 1, Fig. 2 and App. A](https://arxiv.org/pdf/2508.06171) back to its Ref. 18, [Morel et al., Nature 588 (2020), abstract](https://doi.org/10.1038/s41586-020-2964-7) | Real rubidium recoil measurements and a subsequent analysis for a specific modified dispersion. These do not test arbitrary periodic additions under only ideal grid kicks. No reinterpretation of their data. |
| [Austin, Witting and Walmsley, Opt. Lett. 35 (2010), abstract](https://doi.org/10.1364/OL.35.001971) and [Witting et al., Opt. Express 17 (2009)](https://doi.org/10.1364/OE.17.018983) | Multiple shears address ambiguity in pulse retrieval, in particular disjoint bands. We are asking about accumulated free phase, complete support and a specified detector algebra. |
| [Almira, preprint v4, Corollary 1](https://arxiv.org/pdf/1303.4089) | Montel's theorem for two incommensurable steps applies even to distributions. Exact differences across all input momenta are far more data than a finite fringe scan. |
| [Delaubert et al., Phys. Rev. A 74 (2006), §§I and IV](https://doi.org/10.1103/PhysRevA.74.053823) | A first Hermite mode reveals displacement and tilt by optical homodyne. Here we instead prepare two known superpositions, then image them. |
| [Mossel and Neeman, Ann. Probab. 43 (2015), §4.1, Eq. 25](https://arxiv.org/pdf/1202.4124) | Gaussian orthogonal modes and their eigenvalues are standard. We will check what remains after removing the best affine velocity and how that affects output probabilities. |

Backward checks included the translation and packet discussions and recoil references. Forward searches by author, exact title, equivalent mathematics, optics and matter-wave metrology are below. Access was to indexed results, arXiv manuscripts and some abstracts, without a complete citation graph or laboratory data. Publication status above refers to the version checked. No claim of originality for the remaining combination.

## Frozen test

Use a dilute single-component wave on a line, no forces or losses, and two ideal internal paths for recoil. In common dimensionless units the standard quantum and classical complex wave comparators both propagate each Fourier component with frequency $k^2/2$. The common intensity rule gives the same normalized images and arm fractions. A classical ballistic ensemble also predicts the Gaussian center and width given the same initial position and speed distributions. It needs a wave or other interference rule for the fringes. The scales, launch distribution, kicks, pulse phases and time are supplied separately.

* Prepare real unchirped normalized spectra with intensity Gaussian of unit variance at $q=nh$, $n=-1,0,1$. Inspect images at times 0, 1 and 2. Standard center $qt$, variance $1/4+t^2$. Use $h=2\pi/\beta$ and add a periodic correction with velocity $\alpha\sin(\beta k)$ at $\beta=1$. Choose the nonzero amplitude by exact variance matching, before simulating. No fitting to the holdouts.
* Demand the stronger control with $\beta=3$ and velocity correction $\alpha[\sin(\beta k)-\sin(2\beta k)/2]$. Use the same matching rule. Discard the claim about positive curvature and equal curvature at zero if either condition fails.
* Compare untouched propagation at total time 1 with the sequence of kicks $+h,-2h,+h$, separated by equal half flights. Standard complex coherence $\exp(-ih^2/2)$. Also test $2h$. Hold out $h/2$ at the central launch and retain both quadratures. Record a phase-dependent port fraction. The alternatives must agree on every grid comparison to qualify. A half-step coherence difference below $10^{-3}$ renders that contrast unhelpful here.
* Additional inputs multiply the central amplitude by $(1\pm k)/\sqrt2$. Primary measured contrast is half the difference in center velocities, standard value 1. Also extract the residual from widths. Hold out a chirp $0.35 k^2$, a cubic correction $0.025(k^3-3k)$ and a quartic $0.02 k^4$. Try to break any proposed probability bound by computing the optimal pure-state discrimination distance at $t=1$ and $0.02$. The cubic is a formal stress test. A residual above numerical tolerance for the standard law or a violation of the bound invalidates the code or proof.
* Use independent FFT imaging and real-space momentum kicks versus moment identities and adaptive quadrature of spectral phases. Vary spectral margin and mesh separately. Demand absolute errors below $10^{-8}$ on the final mesh for moments, complex coherences, power and squared residuals. Include a missing final kick as the broken control, which must visibly change the standard coherence by at least 0.1 for $h=2\pi$. No Monte Carlo. Keep coarse discrepancies.
* For an instrument test use only the primary contrast for the two periodic laws, two-sided family error 5% with Bonferroni correction. Require independent systematic bounds including lost tails, calibration, mode errors and phase drift. If these cannot be bounded the test is inconclusive. Theoretical precision budgets will be conditional, separate from integration error.

## Search log

28 December 2026 UTC. m8, m17, m25, m33, m41, m46 and m47 used scholarly search. Other queries used web search. Entries include unsuccessful queries. Inspected papers are cited above.

~~~text
m1  site:arxiv.org Galilean invariance free particle dispersion relation boost covariance derivation Schroedinger equation projective unitary representations Bargmann mass Levy Leblond translation
m1  site:arxiv.org derivation nonrelativistic dispersion relation boost Galilean covariance operational probability densities wave packet moving frame free Schrödinger equation phase mass representation
m2  site:arxiv.org modified dispersion relation wavepacket spreading variance relativistic group velocity exact derivatives Gaussian atom interferometry wave packet broadening test quantum gravity
m2  site:arxiv.org Gaussian wave packets width spreading generic dispersion relation rigorous Ehrenfest centroid expectation velocity derivative position momentum expression nonquadratic free evolution
m3  site:arxiv.org atom interferometry dispersion relation model independent momentum transfer recoil interferometers modified dispersion laser pulses initial momentum sensitivity measurements quadratic kinetic phase
m3  site:arxiv.org nonrelativistic matter wave interferometer alternative dispersion tests Gaussian packet centroid recoil frequency Talbot time free propagation commutator boosted displacement
m4  site:arxiv.org reconstruct quadratic dispersion relation from wavepacket width velocity centroid sensitivity Gaussian momentum boost Schrödinger dispersion Cauchy Schwarz Fisher information Gaussian group velocity
m4  "dispersion relation" "wave packet" centroid velocity sensitivity higher order dispersion group delay variance broadening Gaussian spectral phase "Cauchy" quantum mechanics
m5  site:arxiv.org time bandwidth variance pulse width spectral phase temporal second moments derivative time frequency covariance chirp lower bound pulse characterisation group delay optical Gaussian pulse dispersion scan
m5  site:arxiv.org time frequency uncertainty relations strengthened covariance phase derivative Gaussian linear chirp equality momentum variance group velocity nonquadratic dispersion Schrödinger Robertson uncertainty state wave packet
m6  site:arxiv.org optical beam quality M2 moment theorem phase gradient variance excess beam width nonlinear wavefront quadratic phase equality Robertson correlation chirped Gaussian
m6  "Gaussian" "Robertson" position momentum covariance equality quadratic phase free packet chirp reconstruct dispersion translation response uncertainty beam variance phase screen optical quality
m7  site:arxiv.org free particle dispersion determined by wave packet propagation momentum kicks velocity measurements real space images determine nonquadratic Hamiltonian interaction Gaussian dynamics inverse dispersion
m7  site:arxiv.org Schrodinger Hamiltonian kinetic energy Galilean boosts wave packet uncertainty covariance dispersion law quadratic wave function proof Galilei
m8  "matter wave" "dispersion" modifications spreading boost phase Gaussian wave packet Fisher information atom interferometer gravitational redshift mass central extension representation measurement phase
m9  "dispersion relation" "atom interferometry" modified dispersion recoil Planck scale constraints Rubidium cesium Raman spectroscopy cold atoms Amelino-Camelia matter-wave tests 2026
m9  site:arxiv.org "dispersion" "atom interferometers" modified Planck scale cold atom recoil measured precision hbar over mass four pulse interferometer dispersion curvature Talbot
m10  site:arxiv.org quantum Galilei group mass central extension phase free Schroedinger equation boost projective unitary derivation Bargmann Galilean symmetry free particle mass phase Galilei Hamiltonian velocity
m10  site:arxiv.org Galilei group free particle representation action time boost velocity translation momentum energy quadratic Galilei ray transformation mass Wigner Bargmann projective cocycle
m11  site:arxiv.org "position-velocity uncertainty" energy momentum relation Heisenberg uncertainty saturated minimal wave packets derivative mean velocity position spread Wiese
m11  site:arxiv.org narrowest wave packet spreading general dispersion group velocity variance lower bound curvature expectation modified dispersion particle interferometry quantum Fisher
m12  site:arxiv.org Gaussian dispersion non-quadratic spectral phase time bandwidth second moments partially coherent pulsed beam quality propagation invariant formula chirp group delay spread derivative
m12  "group delay" "variance" frequency derivative Gaussian dispersion pulse rms broadening pulse width second moment group delay dispersion fiber ultrashort convolution
m13  site:arxiv.org Hammersley Chapman Robbins bound finite difference Gaussian location variance central difference symmetric shift exponential sinh finite derivative sensitivity Gaussian estimator Barankin
m13  "Hammersley" "sinh" Gaussian multiple shifts "Barankin" finite point bound estimation two symmetric points Fisher information
m14  site:arxiv.org wave packet propagation shifted packet finite difference Hammersley Chapman Robbins bound quantum metrology optical beam centroid shifted sensitivity mean velocity dispersion uncertainty motion energy derivative
m14  site:arxiv.org "group velocity" "variance" wave packet "position" energy momentum uncertainty nonlinear dispersion broadening derivative atom recoil bounds mean velocity
m15  site:arxiv.org quantum mechanics dispersion relation determination two momentum translation boosts functional equation finitely many incommensurate discrete Galilei symmetry Montel finite differences quadratic dispersion
m15  "Montel" "finite differences" "polynomials" incommensurable periods quadratic function stability approximate irrational difference two step finite
m16  site:arxiv.org "Bragg" "recoil" "two" conjugate momentum interferometer phase difference recoil kinetic energy curvature contrast rubidium Ramsey Borde interferometry measurable frequency wave packet dispersion shift fine structure
m17  site:arxiv.org exact dispersion measurement phase space finite differences Sobol Galilean transformation shifted cold atom momentum recoil closed loop pulse model dependent assumptions photon laser phases 2026
m18  site:arxiv.org Hermite Gaussian first mode superposition "group velocity" centroid delay mean dispersion pulse quadratic spectral phase beyond measurement dispersion coefficient structured probes
m18  "dispersion" "Hermite-Gaussian" "group delay" centroid measurement spectral phase curvature using first two modes superposition pulse width
m19  site:arxiv.org reconstruct Hamiltonian dispersion via centroid changes superposition Hermite gaussian first excited state modes kinetic operator tomography velocity Fisher witness nonlinear dispersion Gaussian phase
m19  site:arxiv.org quadrature observable covariance from superpositions of Hermite Gaussian modes mean position beam quality M squared mode measurements differential wavefront sensing expectation estimation
m20  site:arxiv.org exact parameter shift rule continuous variable Heisenberg generator derivative via orthogonal states Gaussian displacement Hermite Gaussian mode superposition expectation derivative quantum measurement
m20  site:arxiv.org ancilla-free gradient expectation measurement superposition states tangent vector parameter shift arbitrary observables imaginary part quantum gradient variational circuit generalized parameter shift continuous variables
m21  site:arxiv.org first Hermite Gaussian superposition measurement centroid pulse phase group delay second moments spectral phase distortion optimal Gaussian measured arrival time weak measurement beam chirp temporal modes
m21  site:arxiv.org Hermite Gaussian modes superposition of TEM00 TEM10 displacement estimate sensitivity phase gradient centroid Shack Hartmann beam deflection tilt covariance unknown propagation
m22  site:arxiv.org free evolution gaussian packet nonquadratic dispersion stability uncertainty relation minimum Gaussian distance chirp phase Poincare inequality Hamiltonian tomography time-of-flight variance fidelity
m22  site:arxiv.org quantitative stability Heisenberg uncertainty principle deficit distance Gaussian complex phase quadratic chirp covariance Poincare inequality derivative phase gradient variance
m23  site:arxiv.org optical pulse quality higher order dispersion rms group delay variance nonlinear phase subtraction optimal pulse compression estimate Strehl ratio spectral phase Poincare inequality metrology
m23  site:arxiv.org characterize dispersive medium group delay higher order variance quadratic dispersion characterisation phase derivative pulse broadening moments superposition spectral modes time delay
m24  site:arxiv.org matter wave interferometry unknown dispersion relation probing modified dispersion Gaussian widths derivative spectral tomography wave packet mode selective pulse momentum derivative parameter shift Hamiltonian witness
m24  site:arxiv.org two amplitude probes derivative expectation arbitrary generator pure states tangent superposition Gaussian parameter shift differentiation ancilla free exact identity quantum metrology Hadamard test
m25  site:arxiv.org "measurement" "covariance" "phase" shift rule superposition momenta Hermite Gaussian state momentum variance Ehrenfest group velocity phase gradient reconstructed centroid optical pulse statistics dispersion 2026 width
m26  "quadratic dispersion" "pulse" "group delay variance" rms pulse width parabola "higher-order" optimum chirp measurement dispersion moments scan phase characterization residual rms optical pulse compression
m26  "pulse duration" "second moment" higher-order phase residual "quadratic" pulse compressor optimum group delay variance rms pulse duration TL pulses chirp optical measurement
m27  site:arxiv.org "spectral phase" "group delay" variance pulsed laser quadratic spectral phase compression second moment time bandwidth product scan Fourier pulses statistical width dispersion measurement chirp minimization
m27  site:arxiv.org Fourier rms width group delay deviation quadratic spectral phase compressed minimum pulse duration variance second moment autocorrelation two measurements laser
m28  beam matrix second moments propagation emittance multiple screen quadrupole scan extract position angle correlations nonlinear emittance excess kick reconstruction rms phase space tomography
m28  site:arxiv.org wavepacket uncertainty correlations after thin lens quadratic phase measure covariance second moments three position measurements Gaussian dispersive evolution nonlinear velocity variance reconstruction
m29  site:arxiv.org "Poincaré" "Hermite" best constant orthogonal polynomials higher modes Gaussian Poincare stability variance inequality orthogonal first moments Gaussian spectral gap
m29  site:arxiv.org "Poincaré inequality" higher order orthogonal Hermite gaussian polynomials variance derivative sharp constant order Gaussian chaos 1/k inequality
m30  site:arxiv.org momentum superposition linear combination momentum inserted spatial derivative Hermite Gaussian beam time of flight moments momentum velocity covariance no assumptions Hamiltonian optical chirp scans inference
m30  "Robertson" "time" "dispersion relation" velocity uncertainty Gaussian saturation broadening derivative experimental test quantum free particle phase energy dispersion minimal Cramer Rao
m31  site:arxiv.org "reconstruction" "dispersion relation" Schrödinger free particle Gaussian wave packet moment variance spectral chirp measurement subtracted dispersion Hamiltonian tomography momentum boosts
m31  "nonquadratic dispersion" matter wave interferometry momentum kicks phase differential recoil frequency Bloch oscillations nonlinear kinetic energy Wigner propagation Talbot period
m32  site:arxiv.org measuring nonlinear dispersion cold atoms motional states "group velocity" "spread" mean velocity dependence initial quasimomentum momentum wave packet nonparabolic band free propagation Bose Einstein condensate
m32  site:arxiv.org "Galilean" matter-wave atom interferometer test modified Schrödinger dispersion wave packet spatial width non-Gaussian test kinetic energy symmetry boosts motion arbitrary momentum
m33  site:arxiv.org exact velocity position dispersion relation reconstruct finite moments arbitrary wave packet test non-quadratic propagation boosts chirped pulses Hermite Gaussian Poincare variance projection
m34  "dispersion relation" "periodic" "momentum kicks" atom interferometer blind recoil measurement modifications insensitive periodic function recoil lattice quasimomentum modulo photon momentum
m34  site:arxiv.org indistinguishable dispersion relation periodic function interferometer pulses "quasimomentum" Bragg recoil phase atom interferometry reconstruct dispersion periodic ambiguities
m35  site:arxiv.org periodic momentum dependence kinetic energy finite difference recoil interferometer Talbot harmonic dispersion periodic kicks lattice quasimomentum offset invisible modified dispersion atom interferometry
m35  "periodic" "dispersion relation" "Galilean" discrete Galilean invariance boosts momentum periodic ambiguity Schrödinger Galilei discrete velocity translations
m36  site:arxiv.org atom interferometer momentum translation operators finite difference second dispersion curvature nonquadratic recoil Ramsey Borde echo closed geometry half kick phase dispersion alternative Hamiltonian
m36  site:arxiv.org three path contrast interferometry translation invariant quasimomentum phase grating diffraction kinetic recoil Talbot quasimomentum conserved atoms recoil phase measure effective mass
m37  site:arxiv.org cyclic periodic momentum term dispersion relation discrete boosts energy symmetry Bloch band Galilean velocity symmetry nonparabolic modulo momenta
m37  site:arxiv.org measurement kinetic energy dispersion fiber finite steps ambiguity periodic function spectral shearing interferometry SPIDER phase reconstruction periodic shear unobservable phase ambiguity multiple shear
m38  site:arxiv.org "spectral shearing" "periodic" phase ambiguities phase reconstruction shear multiple irrational shears spectral phases exact periodic function SPIDER spectral interferometry
m38  "multiple shears" "periodic" spectral phase SPIDER phase ambiguity shear not unique shearing interferometry reconstruct algorithm two incommensurate phase retrieval
m39  site:arxiv.org "Montel" theorem difference quadratic irrational dense subgroup polynomials continuous function periods distribution finite difference 2014
m39  site:arxiv.org "Gaussian Poincare" "Hermite polynomials" orthogonal linear functions improved Gaussian Poincare inequality spectral gap second order Hermite expansion
m40  site:arxiv.org holomorphic Gaussian phase retrieval momentum position Pauli partners Gaussian both densities pure state affine quadratic reconstruction unique measured time of flight moments
m40  site:arxiv.org "free particle" "dispersion" Hermite covariance Gaussian packet shifted momentum wavepacket velocity uncertainty condition boosts Galilei synthesis
m41  site:arxiv.org matter wave interferometry finite momentum sampling periodic ambiguity duplicated phase shearing Fourier recoil velocity variance non-parabolic chirp temporal moments
m42  higher order Poincare inequality Gaussian higher Hermite orthogonal lower modes projection spectral gap constants 1/3 variance
m42  Gaussian Poincare high order Hermite eigenfunctions orthogonality Gaussian moments weighted Poincare 1/k
m43  spectral shearing interferometry ambiguities unknown periodic function SPIDER multiple shear spectral phase Fourier pulses
m43  site:arxiv.org ambiguities in spectral shearing periodic reconstruction SPIDER pulse shear modulo
m44  site:arxiv.org Galilean symmetry boost phase multiplication translations free particle quadratic dispersion Bargmann projective representation derivation
m44  site:arxiv.org Schrödinger free particle boost translation covariance Galilean mass irreducible position representation non relativistic
m45  wavepacket velocity covariance dispersion quadratic test first hermite mode superposition group velocity Gaussian pulse variance spatial imaging propagation linear regression
m45  nonquadratic dispersion characterization packet broadening covariance Gaussian Hermite Poincare momentum measurement group velocity interferometry moments
m46  Gaussian higher order Poincare orthogonal Hermite spectral gap variance lower degrees Hermite inequality
m47  matter wave interferometer test dispersion variance group velocity Gaussian wave packet covariance Hermite mode preparations kicks recoil non quadratic
m48  site:arxiv.org "orthogonal" "Poincaré" Hermite polynomials improved Gaussian inequality eigenvalues orthogonality first moments Ornstein-Uhlenbeck Fokker Planck
m48  site:arxiv.org gaussian poincare "Hermite polynomials" Parseval equality gaussian expansion noise sensitivity variance derivative
m49  site:arxiv.org "Al-Hashimi" "Wiese" "wave packets" dispersion group velocity position uncertainty wave packet spreading time broadening follows modified
m49  site:arxiv.org citing "Planckian bound" atom recoil experiment dispersion relation Amelino Camelia 2026 recoil atomic interferometers
m50  site:nature.com Morel rubidium recoil 2020 fine structure constant uncertainty measured Nature photon recoil measurement
m50  "Planckian bound on IR/UV mixing" 2026 recoil "comment" 2026 interferometry correction subsequent works
m50  "spreading of relativistic" "Al-Hashimi" Wiese arbitrary dispersion velocity variance position group packet spreading citations
~~~
