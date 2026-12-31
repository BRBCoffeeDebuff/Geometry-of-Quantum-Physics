# 26D · How much can a single photon put in the oscillator?

28 December 2026 UTC · Input [7a2bba8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7a2bba8643eb09cc69ebda5bdce7af0e6771ddc6) · [Circuit and coherent comparison](source.md).

**Claim to screen.** For a single photon of given mean energy incident on the permanent two-line loading circuit, find the exact maximum fraction of that energy in the vacuum-subtracted node energy at a chosen instant. Keep physical positive frequencies and both oscillator quadratures. Separate this question from ideal storage in a switched memory, atomic excitation and probabilities of a particular detector record. Ask what an experiment must measure to distinguish a one-photon input from phase-random coherent illumination of the same spectrum.

## Literature checkpoint

* [Yamamoto and James, NJP 16 (2014), Eqs. 11–14](https://arxiv.org/pdf/1403.1698) transfer a single mode perfectly by a rising exponential in a white-noise quantum memory model. [Stobińska et al., EPL (2009), Eq. 8 and Fig. 1](https://arxiv.org/pdf/0808.1666) treat a two-level target in the Wigner–Weisskopf approximation. [Yang, Tang and Jacob, PRA 97 (2018), Eq. 11 and Fig. 4](https://arxiv.org/pdf/1705.06850) match atomic and input spectra with memory, retaining a rotating-wave interaction. [Leong et al., Nat. Commun. (2016), Figs. 3–4](https://arxiv.org/pdf/1604.08020) give experimental comparisons for atomic scattering. None of these target quantities is the excess of the two bare electrical energies at a permanent junction.
* [Tsang, preprint, Eq. 17 and following construction](https://arxiv.org/pdf/0803.0779) uses Cauchy–Schwarz to bound and optimize the free electric energy density at a point under a hard frequency band and mean-number constraint. [Shirokov, Sb. Math., Prop. 1](https://arxiv.org/pdf/1806.05668) treats energy-constrained operator norms. Here the frequency is unbounded, the two response rows are fixed by the node and the constraints are exact one-photon normalization and fixed first frequency moment. Weighted norm bounds and matching a response are prior methods.
* [Gulla and Skaar, JOSA B, p. 2 and Fig. 2](https://arxiv.org/pdf/2110.01483) explain the timing problem with positive frequencies. Their [2026 review, App. A](https://arxiv.org/pdf/2610.30473) gives a broader no-localization argument. [Varvelis et al., preprint Eqs. 34–37, PNAS (2024)](https://arxiv.org/pdf/2307.14756) relate pulse voltage and photon content. [The source note](source-protocol.md) records the exact line dynamics and the need for a high-frequency regulator.
* [Lvovsky and Shapiro, PRA 65 (2002), Eqs. 10–12](https://arxiv.org/pdf/quant-ph/0109057) derive and estimate the Fourier transform of homodyne data for a single photon with loss. [Valente, Failache and Lezama, JOSA B (2017), Table I](https://arxiv.org/pdf/1610.06854) use phase-randomized coherent inputs for tomography. The optical distinction between the preparations is well known.
* Remaining comparison for review is the **exact fixed-mean-energy optimum** for the [specified transmission line](source.md), including any unattained envelope and its relation to a matched pair of classical drives. Searched by physical model, white-noise limit, positive-frequency localization, energy concentration, moment constraints and weighted operator norms. Checked earlier memory and absorption results, recent reviews and later work by topic and cited title. Coverage, particularly of recent literature and books, is incomplete. No priority claim.

## Frozen comparison

1. Continue with $\Omega=1$, action unit $a=1$, $C=L=1$, $Y=0.4$ on both lines. The incoming asymptotic state has one photon of mean frequency 1 in the even line combination. The reading is the excess mean of $C\dot q^2/2+q^2/(2L)$ at time zero, divided by the incident mean energy. No abrupt preparation at a finite time. Test $Y=0.1,1,1.5$ and mean frequencies 0.5, 2 and 5 as holdouts. Ordinary quantum optics predicts the same quadratic reading for a phase-random coherent state in the same wave mode with mean occupation one. Classical calibrated waves averaged over phase should reproduce that excess. A narrowband envelope model allows perfect loading. Check its premises before interpreting any difference.
2. Test an energy-normalized, positive-frequency two-row operator bound. Determine if it can be attained by a normalized photon and if an inverse-frequency constraint can give a sharp bound for every fixed mean energy. Check the degeneracy at critical damping, positivity near zero, high-frequency convergence, arbitrary pulse phases, one-port and odd drives. Extend to both frequency signs as a deliberately unphysical control, checking what happens to the ceiling. Test halving the incident angular coverage.
3. Integrate the continuum moment problem and independently optimize a finite frequency discretization using the Kirchhoff boundary equations. Require $10^{-8}$ on the continuum identities, $10^{-5}$ absolute agreement at the finest independent resolution in the primary case. Vary frequency range separately from discretization, and test evolution of the two real pulse quadratures against the one-photon prediction. Keep phase selection as a broken control. Include finite-band examples. Time-dependent traces are illustrative unless their convergence is checked.
4. Prospective discriminator in a matched traveling mode after lossless scattering. Compare an exact photon to an independently phase-randomized coherent state with mean one. Measure $X=b+b^\dagger$ by homodyne in vacuum rms units with effective pure loss $\eta=0.8$. Use bounded score $\cos(2X)$ for both preparations, all trials, verified bias at most 0.01 per mean and simultaneous 95% intervals of total half-width 0.05 per mean. Design sample sizes before data. Test $\eta=0$ and a mixture of 2% vacuum, 96% one photon and 2% two photons as diagnostics. Use both direct quadrature integration and the analytic characteristic function. The detector comparison characterizes the preparation, with no evidence for a modified scattering law. Use no counts inferred from fractional energy.

## Searches

28 December 2026 UTC. Scholarly search m654–656, m668, m675, m684, m697, m705 and m706. Web otherwise.

~~~text
m640  site:arxiv.org single photon harmonic oscillator exact non rotating wave equation maximal excitation positive frequencies one photon resonator Lamb model oscillator cavity maximum absorption energy
m641  site:arxiv.org single photon absorption maximum probability positive frequencies two-level atom exact beyond rotating wave time reverse excitation energy fixed finite bandwidth
m642  site:arxiv.org single photon optical cavity maximum amplitude impulsive loading "positive frequencies" exponential wave packet negative frequencies Weisskopf absorption time reversal correction exact
m643  site:arxiv.org charging a harmonic oscillator with one photon "maximum" efficiency ultrastrong coupling waveguide time dilation positive frequency single photon resonator energy
m644  site:arxiv.org "single photon" energy absorption shunt resonator transmission line "maximum" excitation "time reversal" circuit exact microwave LC resonator mode matching
m645  site:arxiv.org single photon time reversal capture passive linear quantum system transfer oscillator temporal mode perfect absorption zero dynamics theory Yamamoto
m646  site:arxiv.org single photon wave packet quantum LC oscillator scattering input pulse absorption phase-averaged classical one-photon mean energy phase randomized coherent response transmission line circuit beyond Markovian
m647  site:arxiv.org "one photon" "harmonic oscillator" scattering energy transfer maximum transition probabilities spontaneous emission exact ultrastrong coupling waveguide quantum optics dressed states
m648  site:arxiv.org "single photon" "positive frequencies" stimulated emission absorption maximum excitation time reverse two level atom bound one photon energy
m649  site:arxiv.org "positive frequencies" single photon perfect scattering negative frequencies physical realizability spectrum Wigner Weisskopf cutoff absorption amplitude 2026
m650  site:arxiv.org single photon quantum absorption maximum energy density given mean energy constrained pulse shape bandwidth optimal time-localized positive frequency photon
m651  site:arxiv.org "Maximum" "single photon" electric energy density spectrum optimized bandwidth quantum focusing Tsang fixed energy optimal frequency
m652  site:arxiv.org quantum electromagnetic energy density maximization bandwidth focal point analytical maximizing single photon excitation bounded energy mean spectral moment
m653  site:arxiv.org single photon "strictly localized" excitation time local oscillator energy density localized positive frequency classical coherent phase related energy amplitude short pulse
m654  "single photon" "harmonic oscillator" optimal absorption finite bandwidth positive frequencies maximum energy scattering load cavity coupled waveguide no rotating wave photon pulse coupling
m655  "single photon" perfectly excite linear resonator "positive frequency" finite mean energy bound counterrotating quantum field transmission line loading
m656  "single-photon absorption" maximum energy density photon wavepacket fixed "mean energy" frequency positive frequency constraint one-photon optimal pulse resonator
m657  site:arxiv.org photon absorption temporal mode excitation positive frequency exact continuous waveguide lossless scattering atom wave packet analyticity negative energy impossible cutoff bound
m658  site:arxiv.org "single photon" "negative frequency" perfect excitation two-level system cavity wave packet Markov approximation absorption incoming photon single 2025 2026
m659  site:arxiv.org "electromagnetic" "atom" "positive frequency" perfect excitation one photon exact absorption time reversed exponential possible divergence norm single photon
m660  site:arxiv.org "upper bound" "energy density" single-mode photon bandwidth field maximally localized electric magnetic Tsang photon quantum spectroscopy
m661  site:arxiv.org maximally localized photon energy optical density Tsang electric magnetic moment multiphoton absorption pulses upper bound bandwidth 2026
m662  site:arxiv.org quantum single-photon "energy density" "pulse" transmission lines coherent state positive frequency normal ordering classical one-photon energy density
m663  site:arxiv.org "single-photon wavepacket" local energy detector envelope "analytic signal" phase average coherent state energy expectation single photon Fock circuit
m664  site:arxiv.org one photon localized wavepacket positive frequency Fock component coherent state energy density square smeared time localized source Knight Skaar energy density
m665  site:arxiv.org "positive frequency" incoming pulse time dependent energy absorption "waveguide" true single photons physical limit excitation cavity pulse 2025
m666  site:arxiv.org quantum oscillator one photon time reversal radiation impedance transmission line exact scattering "counter-rotating" vacuum absorption transmon ultrastrong coupling 2026
m667  site:arxiv.org "maximum excitation" "positive frequency" photon two-level atom absorption "single photon" Weisskopf-Wigner upper bound optimal bandwidth energy
m668  "finite mean energy" "single photon" atom perfect absorption wavefunction time reversal excitation resonance photon bandwidth classical focusing
m669  site:arxiv.org positive frequency Hardy space short photon pulse matched filter half-line time energy localization single photon Hilbert transform rising exponential support cavity
m670  site:arxiv.org minimization positive operator quadratic form constraint "joint numerical range" Hamiltonian energy-constrained numerical radius expectation eigenvalue infinite dimensions
m671  site:arxiv.org optimal wave function maximum fidelity fixed mean energy constraint rank one projection Hamiltonian ground energy inverse resolvent quantum state
m672  site:arxiv.org "energy-constrained" quantum state optimization fidelity maximum overlap mean Hamiltonian photon number pure state bounded norm dual variable
m673  site:arxiv.org "one photon" light scattering "oscillator" harmonic waveguide absorption probability 100% resonance energy incoming photon positive wave packet exact solved oscillator
m674  site:arxiv.org "asymptotic" "single photon" "perfect absorption" atom beyond Markov approximation frequency variable wave function localization sign temporal energy 2026
m675  "wave packet" "mean frequency" one photon "maximum" optical absorption atom quantum loading energy bounds Fock single photon over all frequencies
m676  site:arxiv.org exact atom excitation pulse single photon QED positive frequency spectra sub-cycle maximum probability one photon field normal ordered detector dipole Hamiltonian
m677  site:arxiv.org "single photons" linear quantum systems maximum energy finite bandwidth passive transfer time optimal Gough Zhang absorption scattering one photon time domain passivity
m678  site:arxiv.org exact radiative decay exponential negative spectrum excitation time reversal photon tails Zeno effect cavity photon wave packet two level system resonance Lorentzian upper limit
m679  site:arxiv.org "Lamb model" single quantum exact wavepacket energy time reversal upper bound harmonic oscillator damping time optimal scattering radiative coupling frequency integral
m680  "Ultimate energy densities" "electromagnetic pulses" Tsang broadband maximum energy density arbitrary photon
m681  "Mankei Tsang" photon bandwidth ultimate energy density electric magnetic fields upper bound polychromatic waves energy density
m682  "Single-photon" "non-Markov" limits absorption upper bound temporal profile optimum excitation positive frequency oscillator time-reversed exact negative frequencies atom
m683  "perfect absorption" Yamamoto "zero dynamics" coupling strengths matrix single photon pulse shape passive linear quantum systems finite time preparation
m684  "optimal" single photon pulse bandwidth bound energy stored cavity non Markov absorption exact positive frequency RLC harmonic oscillator counterrotating
m685  site:arxiv.org ultrastrong coupling photon waveguide excitation probability real space energy density optimal pulse input-output harmonic cavity charged particle exact oscillator ion waveguide
m686  site:arxiv.org fixed energy "maximum" waveguide "single-photon" harmonic oscillator "time reversal" photon bandwidth quantum system excitation 2026 optimum temporal shape non RWA
m687  site:arxiv.org "one photon" "energy density" real part versus classical coherent pulse phase averaged photon energy density Riemann Silberstein photons local normal ordered state electromagnetic field
m688  site:arxiv.org bosonic Fock states quadrature measurement distinguish one photon from phase randomized coherent state same first order interference full mode quadratures microwave homodyne one photon tomography Fock 2001
m689  site:arxiv.org energy constrained operator norm Yashin Shirokov E norm variational dual minimization over Lagrange multiplier operator norm spectral energy constraint
m690  site:arxiv.org optimal fidelity energy constrained quantum states weighted Cauchy Schwarz rank one resolvent mean energy constrained wave packet quantum state bound
m691  site:arxiv.org harmonic oscillator single photon waveguide "absorption" loading passive pulse zero dynamics single photon photon capture atom "1403.1698" time reversal 2026
m692  site:arxiv.org maximum qubit excitation time resolved single photon efficiency atom absorption exponential time reversed "positive frequency" beyond Markovian pulse width memory bandwidth 2026
m693  "single photon" causality positive frequency bound "maximum" optical energy time-localized photon length mean frequency bandwidth past energy
m694  site:arxiv.org single photon local energy density spectrum maximum switching finite energy probability finite bandwidth positive frequencies microwave pulse coherent oscillators compact support strictly localized signals
m695  site:arxiv.org "single-photon" "maximum" "localized" energy photon mean energy oscillator analytic wavepacket hard cutoff transmission line modes real tails Fock state
m696  site:arxiv.org "optimal" "single photon" scattering two-level "time reversed" positive energy bound negative energy spectrum waveguide excitation reversible quantum detector 2026
m697  "positive frequency" "one photon" "harmonic oscillator" damped charge exact scattering continuum Wigner time-reversal vacuum bound Hilbert space amplitude maximum efficiency
m698  site:arxiv.org phase randomized coherent state single photon same mean energy homodyne characteristic function cosine Bessel Laguerre detect nonclassicality experiment lossy photocount
m699  site:arxiv.org "characteristic function" "homodyne" "Fock state" Bessel function phase averaged coherent state quadrature cosine loss witness Vogel statistical error
m700  site:arxiv.org "phase-randomized coherent states" quadrature characteristic function Bessel single photon homodyne tomography cosine discrimination nonclassicality
m701  site:arxiv.org "single-photon" direct observation "characteristic function" homodyne Vogel nonclassicality loss efficiency phase-randomized coherent same mean
m702  site:arxiv.org "homodyne detection" single photon characteristic function nonclassicality witness estimated variance Fourier Laguerre phase averaged detector loss inefficiency
m703  site:arxiv.org "energy constrained" numerical range optimization pure state max expectation resolvent Lagrange mean energy bound photon number weighted norms Shirokov Weis
m704  site:arxiv.org "bounds" "single photon" quantum field maximum energy density broadband oscillating dipole waveguide integrated bound finite frequency Green operator microwave cavity energy density maximal local energy moment
m705  site:arxiv.org optically optimal waveform maximizing energy harmonic resonator local fields waveguide fixed average photon number and energy integral eigenvalue bounds Lorentzian response positive frequency fields
m706  site:arxiv.org "single-photon" transduction exact maximal excitation probability positive frequency temporal mode optimized energy fixed passive broadband non-Markov without RWA analytic signal
m707  "ultimate energy densities" Tsang "Cauchy" citation bounds field energy electric magnetic local field time focusing fixed energy bandwidth dipole 2025 2026
m708  site:arxiv.org "perfect excitation" "single photon" free space beyond rotating wave 2025 2026 bound maximum probability atom relation to pole bandwidth
m709  site:arxiv.org "single photon" electromagnetic energy density cavity local focusing passive bound "mean frequency" amplitude marginal ultrashort attosecond wave packet
m710  site:arxiv.org "analytic signal" energy density "one-photon" phase compensated local field state interference phase averaging single photon mode Gouy photon wavepacket
m711  site:arxiv.org "finite bandwidth" "maximum" temporal excitation efficiency time reverse ideal photon time photon storage optimal high frequency tails mean energy dispersion exact cavity oscillator
m712  site:arxiv.org oscillator "time-reversal" "single photon" perfectly load cavity linear dispersion input output negative frequencies mean number asymptotic continuum photon energy narrow band
m713  site:arxiv.org circuit QED "single microwave photons" propagating itinerant tomography homodyne wave packet temporal envelope coherent state quadrature Fock pulse voltage shape experiment
~~~
