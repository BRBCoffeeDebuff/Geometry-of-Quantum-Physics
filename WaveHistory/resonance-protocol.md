# 27J · Can resonance specify a single energy increment?

28 December 2026 UTC · [Source 7c1786e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7c1786eaf8d5370ff79f2f75743cac932def83fc) · [Action](../TemporalPaths/action.md) · [Clock levels](../Fields/ladder.md) · [Calorimetry](../Fields/energy.md)

## Claim before extension

An isolated resonant harmonic absorber receives a prescribed classical force switched off at both ends. Use no assumption about photon number of the drive. Can closed free orbits select energy increments? Compare final energies at three randomly chosen forces $-F,0,F$. Test a circular average of those energies modulo a **separately calibrated** candidate spacing. Look for a bound valid for an arbitrary initial classical phase distribution. Distinguish energy change measured on one run from the final-energy marginal.

## Prior work and access

* [Note 21](../TemporalPaths/action.md#classical-phase-and-a-continuous-action) already rules out fixing a classical action by periodicity alone. The [26L](../Fields/ladder-protocol.md) and [26M](../Fields/energy-protocol.md) searches cover geometric quantization, splitters, sharp energy and scale. The [25B screen](../Matter/orbit-protocol.md) includes two-time work characteristic functions and spectral aliasing.
* [Talkner, Burada and Hänggi, PRE 78, 011115](https://doi.org/10.1103/PhysRevE.78.011115), [Eqs. 21–26](https://arxiv.org/pdf/0803.2808#page=4) give work statistics for arbitrary initial number weights, including a third cumulant independent of those weights. [Erratum, PRE 79, 039902](https://doi.org/10.1103/PhysRevE.79.039902) reverses the sign of the endpoint shift, which vanishes here. This work law and its periodicity are known. [Cyclic work symmetries](https://doi.org/10.1088/0143-0807/33/6/1789), [§2](https://arxiv.org/pdf/1210.2548#page=3), treat time-dependent frequency. A force at fixed frequency gives a translation.
* [An et al., Nature Physics 11 (2015)](https://doi.org/10.1038/nphys3197), [Figs. 1–3](https://arxiv.org/pdf/1409.4485), measure driven ion motional populations with state projection. Those number labels already presume a ladder for the readout. [Sampaio and Suomela, PRE 94, 062122](https://doi.org/10.1103/PhysRevE.94.062122), [discussion of guardian photons on p. 3](https://arxiv.org/pdf/1607.02342#page=3), emphasize that detected emissions can fail to determine oscillator energy. No direct independent calorimeter assumed available.
* [Kiesel and Vogel, PRA 85, 062106](https://doi.org/10.1103/PhysRevA.85.062106), [Eq. 1](https://arxiv.org/pdf/1205.2898), use coherent-state mixtures as classical states. A coherent state can pass a lattice check here. [Flühmann et al., PRX 8, 021001](https://doi.org/10.1103/PhysRevX.8.021001), [Eq. 1](https://arxiv.org/pdf/1709.10469), measure modular **linear** quadratures. [Assessing the dynamical assumptions in Tsirelson inequality tests](https://doi.org/10.1103/qb27-86s1), [introduction](https://arxiv.org/pdf/2509.03166), and [later dissipative preprint](https://arxiv.org/abs/2608.27337) concern sign at several precession times. Here a quadratic energy is inspected after different translations at one time. The common initial distribution and dynamical calibration are substantive.
* Searched citing and earlier work on forced motion, quantum work, phase-space measures, discrete calorimetry, modular measurements and three-setting tests. No equivalent three-force, final-energy bound was located. The search was limited to indexed literature, abstracts and the accessible manuscripts. A priority claim would be unwarranted.

## Fixed comparison

1. At measured frequency $\omega$, report energy in candidate units $D$ and time in radians $\tau=\omega t$. Use the classical Hamiltonian $H/D=(q^2+p^2)/2-sF(\tau)q$ with $s=-1,0,1$. In the quantum comparator assume $D=\hbar\omega$, the ordinary harmonic ladder and a spectral energy measurement. Distinguish which assumptions supply discreteness. Let $F=F_0\sin^2(\pi\tau/T)\cos(\tau+\phi)$ for $0\le\tau\le T$, zero otherwise. Baseline $T=4\pi,\phi=0,F_0=\sqrt8/T$. Check zero and half force, doubling peak force, doubling duration, and halving the peak with doubled duration. Hold out $T=5.3\pi,\phi=0.73$ with baseline peak. Use instantaneous endpoint energies. Record signed net changes separately when both endpoints are accessible.
2. At baseline take the modulus of the pooled mean $\exp(2\pi i E_f/D)$ with setting probabilities $(1/4,1/2,1/4)$. Bound it under an arbitrary common classical preparation, including an unknown energy zero. Try sharpness, a prepared state anticipating the setting, a general displacement, aliasing and deliberate rounding. No initial projective measurement is required for the principal statistic. Give the shortest conventional calculation and explain why counting only known integer labels would be circular.
3. Solve real Hamilton equations and independently the time-dependent Schrödinger equation in a truncated oscillator basis. Refine tolerances and quantum cutoff independently. Check displacement by separate integration, projection probabilities for initial levels 0 and 2, means and energy differences. Target $10^{-8}$ for reference agreement at final settings. Compare initial classical mixtures and quantum work, identifying which preparation moments can be matched.
4. Use 12,000 independent simulated launches per mechanism at baseline, seed 271000. Sample sign independently, add a Gaussian error of RMS $0.06D$ and an unknown fixed offset. Compare thermal number weights with mean 0.4, an arbitrary classical preparation including a limiting extremizer, a rounded classical meter and a setting-dependent start. Report frequencies and losses. Use a prespecified one-sided 1% decision for one nominal test, treating real and imaginary components jointly. Allow $0.01D$ error in the displacement energy, $0.01D$ residual per reading, a common zero and up to 0.005 contaminated probability (including blanks). State what stochastic detector calibration is necessary. Calculate sufficient size for 95% power or record overlap. Keep numerical controls separate from formal choices.

## Queries

~~~text
m2724  quantum versus classical driven harmonic oscillator work statistics coherent state cyclic force phase space work odd cumulants symmetry Talkner Burada Hanggi
m2725  forced harmonic oscillator work characteristic skewness classical arbitrary initial state two energy measurements energy increment antisymmetric quantum signature
m2726  work distribution driven oscillator harmonic force reversal displacement sign odd cumulants quantum classical two measurements verification trap ion Jarzynski force
m2727  work statistics thermal driven quantum harmonic oscillator classical stochastic zero point energy Skellam distribution Ramsey spectroscopy sign reversal symmetry
m2728  coherent state displacement difference photon counting thermodynamic work harmonic oscillator nonclassical witness two point measurement symmetry antisymmetric classical noise
m2729  "classical" "work statistics" forced oscillator experimental test quantization distribution skewness phase space initial conditions sine quantum witness
m2730  "work" "harmonic oscillator" force sign reversal displacement forward backward protocol centered distribution symmetrical classical quantum Crooks Casati
m2731  "work distribution" quantum harmonic oscillator classical symmetry "skewness" coherent displacement phonon measurement statistical test energy granularity Jarzynski
m2732  "classical" driven oscillator "work" quantum signature third cumulant Ramsey ion trap energy distribution skewness alternative hidden initial states
m2733  classical forced harmonic oscillator statistics of work fourier transform distribution symmetric random phase arbitrary initial thermal energy Wigner classical drive
m2734  driven oscillator quantum classical work distributions symmetric force sign displacement characteristic function zeros Ramsey experiment energy fluctuations
m2735  "resonance" "classical" oscillator action quantization detector energy absorption field single event increments classical phase space geometric model Hertz no go
m2736  "resonant" harmonic oscillator classical energy quantization forced periodic closed orbits derivation action absorption radiation Planck energy quantization classical standing waves
m2737  Bohr Sommerfeld quantization periodic orbits isochronous resonant harmonic oscillator action classical energy exchange no quantization local detector phase drive
m2738  "classical" harmonic oscillator "quantization" energy exchange resonance periodic driving classical electromagnetic absorption threshold detection classical field stochastic electrodynamics
m2739  single photon energy absorption resonant detector calorimetric driven harmonic oscillator phase closed energy work quantum vs classical continuous energy exchange geometry
m2740  forced harmonic oscillator classical "work" role of initial phases quantum coherent energy input odd cumulants classical no go displacement test
m2741  nonclassical fluctuations work driven harmonic oscillator displacement quantum calorimeter force sign odd component thermal independence skewness
m2742  quantization of energy exchange nonclassical work statistics arbitrary classical wave model displacement driven harmonic oscillator work symmetry
m2743  quantum work in a trapped ion evidence energy quantization work statistics forced harmonic oscillator forward reverse experiment Jarzynski calorimetric photon
m2744  "forced harmonic oscillator" classical work quantum work comparison Talkner 2024 2025 2026 experimental characteristic function displacement
m2745  "energy quantization" "classical oscillator" work statistics energy difference displacement coherent driving phase insensitive comparison symmetric
m2746  "work" "driven oscillator" "odd cumulants" energy difference distribution nonclassical effects ħ force displacement
m2747  driven harmonic oscillator quantum work skewness ion trapped Ramsey photon pressure distribution experimental quantum work force classical sign reversal
m2748  "forced" "oscillator" characteristic function work universal phase temperature independent odd cumulants quantum work arbitrary initial state displacement
m2749  "work characteristic function" driven harmonic oscillator complex phase temperature independent work statistics force reverse symmetry calibration
m2750  "forced quantum oscillator" work fluctuation parity protocol characteristic function blind calibration odd phase energy quantum detection temperature initial distribution
m2751  "Statistics of work performed on a forced quantum oscillator" citations subsequent oscillations classical force displacement characteristic measurement noise 2026
m2752  "work" "forced quantum oscillator" temperature independent odd cumulants measurement experimental characteristic function displacement sine factor resonance
m2753  "quantum work statistics" harmonic oscillator Ramsey characteristic function imaginary component nonclassicality witness classical work distribution phase
m2754  "work" "harmonic oscillator" characteristic function classical trajectories spectral quantization quantum witness detector noise broadening autocorrelation quantum thermodynamics
m2755  calorimetry "energy quantization" energy scale from characteristic function periodicity under noisy readout distribution metrology forced harmonic oscillator
m2756  "work" harmonic oscillator quantum thermodynamics statistics parity classical measurement detector noise deconvolution characteristic function arbitrary mixtures witness classical theory
m2757  phase space displacement quantum classical witness sign of force energy changes opposite force random initial conditions harmonic oscillator discrete quantization tests energy measurement
m2758  noise robust energy quantization measurement trapped ions quantum work energy resolution characteristic function driven oscillator multiple force amplitudes comparison
m2759  "energy quantization" signature Fourier peaks in noisy electron pulse spectrum photon counting charge calibration characteristic function statistics phase
m2760  work distributions force displacement scaling classical vs quantum test drive amplitude characteristic function fixed product harmonic oscillator universality phase derivative
m2761  first unambiguous evidence quantization energy oscillator statistics distinguish classical energy distribution detector resolution phonon count signal response histogram peak spacing
m2762  "classical work" "quantum work" distribution single driven harmonic oscillator continuous discrete operational comparison characteristic thermal forced robust
m2763  "work distribution" quantum forced harmonic oscillator information geometrical phase universal independent temperature universal driving energy level spacing noise odd cumulants 2026
m2764  "driven harmonic oscillator" classical work distribution argument phase characteristic function "energy spacing" signature quantum work test
m2765  "quantum work" interferometric measurement "forced harmonic oscillator" cyclic experimental radiation measurement noisy pulses nonclassical phase periodicity
m2766  "work characteristic" "forced oscillator" estimates quantum of energy temperature independent phase collapse classical comparison
m2767  "forced quantum oscillator" work distribution characteristic co-moving time derivative classical limit response arxiv after:2023-01-01
m2768  "harmonic oscillator" "classical" detector energy modular variables displacement three settings characteristic function quantization witness sign measurements energy modulo
m2769  "classical" "energy quantization" oscillator observation "displacement" witness proof phase space opposite forces energy lattice quantized spectrum test
m2770  modular energy witness classical oscillator quadratic final energy symmetric kicks three settings no go energy spectrum cosine bound nonclassical
m2771  phase-space contextuality tests trapped ion three displacements modular variables GKP Kochen Specker energy measurement quantum witness oscillator filters
m2772  Leggett Garg harmonic oscillator modular variables three displacement quantum signature classical oscillator witness energy after force sign
m2773  "classical" "quantum" probability witness "displacement" quantized energy lattice oscillator displaced number parity measurement photon nonclassicality inequality
m2774  "energy quantization" classical model vibrational modes direct test coherent drive energy modulo ħ force response opposite sign oscillator phase-space no-go
m2775  oscillator "quantization" "classical model" even odd parity energy periodicity three displaced states witness phonon number classical theory noncontextuality
m2776  classical dynamics principle mod quantum oscillator harmonically driven states violation inequality nonlinear energy observation harmonic amplitudes Tsirelson
m2777  "nonclassical" "displaced" photon number classical tests witness inequalities three phase space points cosine work force oscillator random initial amplitudes
m2778  "symmetric" kick harmonic oscillator energy shift kinematic identity phase retrieval classical vs discrete spectrum three displacements quantum energy transfer comparison
m2779  "energy quantization" trapped ion classical model "modular" energy spectra experiment nonclassical test witness conductance spectroscopy force displacement three point calorimetry
m2780  "classical oscillator" "quantization" "energy" "witness" theory kinematic inequality work Brownian test characteristic phase parity three settings displacement
m2781  three point witness "harmonic oscillator" energy quantization classical "symmetry" cosine displacement spectroscopy 2026
m2782  "energy quantization" "classical" oscillator classical hidden variables forced distributions impossible discrete increments displacement measurement statistics classical
m2783  measurable witness energy quantization energy modulo quantum mechanical oscillator quantization classical pulse force harmonic detector absorption classical statistics
m2784  "energy" "three" "harmonic oscillator" Tsirelson precession inequality driven displacement classical phase space quadratic periodic functions detection quantization
m2785  positive Wigner function quantized energy displaced harmonic oscillator classical measurements phase space test "energy" quantum measurement nonclassical work witness harmonic oscillator
m2786  "Wigner" coherent state "energy measurement" classical approximation continuous distribution classical hidden oscillator waveform detector photon counting nonclassical measurement
m2787  "work distribution" "oscillator" characteristic function "parallelogram" sign reverse opposite drives an arbitrary initial state cyclic force
m2788  "energy measurements" "quantization" harmonic oscillator random classical phases "force" three displacement test energy modulo
m2789  "modular energy" witness "displacement" energy phase quantized eigenvalues classical oscillator "modular" energy measurement diffraction
m2790  "quantum measurement" energy lattice "classical" action phase space probability inequality driven ion mechanical resonator discrete energy measurement calorimeter
m2791  classical hidden variable model quantum harmonic oscillator energy measurement discrete spectrum impossibility forced oscillator linear energy measurement displacement
m2792  "energy quantization" calorimeter forced harmonic oscillator measurement nonclassical detector direct proof granularity photons Boughn Rothman repeated energy measurement
m2793  "Statistics of work performed on a forced quantum oscillator" erratum Typo Talkner Burada 0803.2808 corrected equation general 2025
m2794  "Assessing the dynamical assumptions in Tsirelson" precession witness inequalities oscillator force 2026
m2795  linear response oscillator quantized final energy measurement random kick sign opposite displacements violation noncontextuality test coherent states trapped ion mechanical quantum
m2796  quantized energy harmonic oscillator witness joint probability final energy zero displacement measurement phase space model classical measurement assumptions theory 2026
m2797  energy measurement oscillator nonclassicality quantization of measurements quantum detector Wigner representation classical simulation Husimi Gaussian state energy number detection test
~~~
