# 87V · Does a single relative-phase measurement order branches that power cannot distinguish?

2 January 2027 UTC · [Source c54469f9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c54469f9a04b5d594c4aca88b9a3979b77c723ea) · [Plan](../RESEARCH_PLAN.md)

## Precise claim and prior

Use the [prescribed centered star](../PhaseRouting/README.md), a single forward leg, any number of branches and calibrated link phases. Interfere leaf waves at the turn, subtracting the known offsets. Seek a common short-duration window on which the sign of each sine of a relative phase gives the strict order of the two detunings, despite back-reaction. Include $T=4$ if possible to resolve [the exact intensity collision](sameall.md). Read out the analog wave, never feed a computed minimum into its evolution.

* [Yudin et al., Eq. (11)](https://arxiv.org/pdf/1602.00331#page=4), [PRA](https://doi.org/10.1103/PhysRevA.94.052505), use opposite quarter-turns to build a Ramsey error signal. [Peuntinger et al., p. 2 and Fig. 2](https://arxiv.org/pdf/1304.0504#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.111.230506), use Stokes observables as quadratures. Quadrature comparison is prior.
* Group delay is minus the derivative of phase in the Fourier convention, e.g. [Humayun et al., Eq. (4)](https://arxiv.org/pdf/1910.00498#page=5), [IEEE JBHI](https://doi.org/10.1109/JBHI.2020.2970252). A general waveform need not give either positive group delay or a phase span below half a turn. [Vasilev and Vitanov, p. 1](https://arxiv.org/pdf/1402.5673), preprint, discuss departure from equal detuning in the Morris–Shore reduction. Here no equality or weak-field approximation is imposed.
* Searches covered later spectroscopy, detuning signs, phase response of filters and coherent multilevel control. Access limited to selected sources. We seek the pulse-specific monotonicity and no-wrap bounds for the actual back-reacting center. All coherent instruments considered already exist mathematically in standard physics.

## Planned tests

Primary 87T pair at duration 4. Compare directly recombined powers with complex products and an independent time integrator. Include exact ties, strong imbalance, near ties, 2, 3, 8 and 16 branches, uncorrected offsets and longer durations 8, 16, 32. Test the proposed range $0<T\le4$ analytically. Verify numerically at .5, 1, 2 and 4, 256 seeded preparations per size and duration, seed 8722. Refine the solver, target $10^{-7}$, skip no draws and report tiny margins separately. Test all pairs including losers. Retain violations outside this window. Resolve a signed normalized difference only when it exceeds .001 absolute error, including phase compensation and pickup calibration. Compare an ordinary two-output coherent mixer. No single-quantum interpretation of two simultaneous analog powers.

## Search log

~~~text
site:arxiv.org driven V system relative phase excited amplitudes pulsed excitation detuning measure coherent transient frequency ordering Fourier group delay spectral phase monotonic short pulses
site:arxiv.org phase spectroscopic frequency measurement transient oscillator phase detuning sign Ramsey quadratures single pulse unknown amplitude time level two state
site:arxiv.org phase response detuning sign from imaginary part quadrature two-level Rabi single pulse excitation frequency discriminator error signal Ramsey tuning clock
site:arxiv.org frequency discrimination in-phase quadrature driven harmonic oscillator sign detuning spectral phase derivative atom interferometry
site:arxiv.org Fourier transform positive weight monotonic phase bound first zero group delay positive finite support phase derivative characteristic function
site:arxiv.org "group delay" "positive" Fourier transform nonnegative function bounded support minimum phase sign cosine kernel monotone spectral phase
site:arxiv.org relative phases different excited states V type levels coherent pulse atomic spectroscopy phase difference detuning infer sign frequencies single shot
site:arxiv.org multilevel star system driven "relative phase" dark bright chirped detuning stationary phase symmetric pulse identification phase difference transition amplitude
site:arxiv.org "Morris-Shore" unequal detunings relative phases transient excitation bright state phase jump chirped multilevel
site:arxiv.org inverse Hamiltonian parameter identification star topology single time state amplitudes phase vector local injective quantum learning short time
site:arxiv.org 2026 quantum spectroscopy coherent direct phase readout detuning discrimination single pulse relative phase chirped
"positive group delay" finite support Fourier transform impulse response sufficient conditions phase monotonic w positive cos
site:arxiv.org strong coupling quantum speed limit survival amplitude Mandelstam Tamm energy phase time dependent cosine bounds
site:arxiv.org phase derivative Fourier transform compactly supported signal nonnegative monotone phase sufficient conditions frequency derivative spectral centroid group delay
site:arxiv.org "group delay" Fourier "instantaneous frequency" derivative spectral phase weighted time centroid delay operator positivity
site:arxiv.org group delay formula "Fourier transform" phase derivative signal ratio Re F(t x(t)) phase weighted delay group delay signal processing explicit
site:arxiv.org quantum coherent pulse "relative phase" frequency difference interference beats coherent control phase of wavepackets at excitation V system
site:arxiv.org common phase comparison relative phases two modes Stokes interference balanced beam splitter quadrature circular intensities
site:arxiv.org 2026 simultaneous multistate identification frequency ordering time dependent detunings spectroscopy single shot first spectral moment phase difference
"phase derivative" "group delay" centroid impulse response Fourier weighted time signal processing formula
site:arxiv.org "Stokes operators" "S3" definition imaginary product balanced phase shift polarization measurement quadratures beam splitter
site:arxiv.org "group delay" "weighted" "phase" short time Fourier lipschitz reassignment phase derivative complex transfer function signal centroid derivative equation
site:arxiv.org "Morris-Shore transformation with unequal detunings" cite 2025 multistate effective dynamics
~~~
