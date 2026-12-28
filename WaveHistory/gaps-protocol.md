# 27H · A storage test with only a mean spectrum

28 December 2026 UTC · [Source 6792e8c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6792e8ca6832dcf552d9eb2f145d92501644afb8) · [Balance with fixed flux](wheel-proof.md)

## Small claim and prior work

Drop the assumption of a prescribed action profile or even a prescribed total on each launch. Keep two full unit payments and storage below two. Bound the mean reciprocal time separation by an independent spectral calibration. Does this survive arbitrary correlations between wave fluctuations and the hidden detector seed? Compare a two-excitation single-mode pulse at the same mean spectrum. This concerns a specific continuous-input mechanism for action transfer.

* [Lazar, Neurocomputing (2004)](https://doi.org/10.1016/j.neucom.2004.01.022), [Corollary 1, Eq. 4](https://bionet.github.io/papers/neurocomputing04.pdf#page=3) bounds spacing using pointwise bounded input, a threshold and a refractory interval. Here the power varies between launches, the detector need not reset to a fixed level and the interval itself selects the incident field. [Kostal, Lansky and Stiber, author manuscript (2018), p. 2, first paragraph](https://depts.washington.edu/biocomp/pubs/kostal-etal18.pdf#page=2) highlight divergent mean inverse spacing for a Poisson process and the effects of length-biased sampling. Use one score per source trigger including trials with zero pairs.
* [Koivurova, Laatikainen and Friberg, JOSA A (2024), Eqs. 10–11](https://doi.org/10.1364/JOSAA.516951), [full text](https://holistep.org/wp-content/uploads/2025/01/Nonstationary-optics-tutorial.pdf#page=3), define the ensemble energy spectrum and two-frequency correlation. [Earlier Note 26](../Fields/photon-protocol.md) screens Tsang's band-limited energy density bound. Peak power bounds from a Fourier norm and Cauchy–Schwarz are elementary. Use frequency in cycles per second throughout.
* The exact in-band concentration operator is known. See [Sasaki and Suzuki, PRA 73, 043807](https://doi.org/10.1103/PhysRevA.73.043807), [Eqs. 15–18](https://arxiv.org/pdf/quant-ph/0512073#page=4), [Rudnicki and Linowski, PRA 110, 012618](https://doi.org/10.1103/PhysRevA.110.012618), [Eqs. 1–2](https://arxiv.org/pdf/2402.12995#page=2), and their references to Slepian, Landau and Pollak. Original [scanned paper II](https://www.math.ucdavis.edu/~saito/data/ONR15/PSWF-II.pdf) had limited text access. Prefer a simpler uniform bound if sufficient. The [27G search](wheel-protocol.md) covers threshold photodetection, sampling, energy storage, quantum comparisons and count statistics.
* Searched backward and forward in quantum optics, timing, spike detection, time-frequency concentration, intensity bounds and short waiting times. Some sources accessible only in abstracts or manuscripts. No matching bounded, missed-event-safe reciprocal gap test with a mean spectral budget was located. No claim of originality for the ingredients or priority for the combined test.

## Freeze

1. Let the tested classical receiver have capacity $B=1.5$ in action units. Require two true marks to cost two units. The entire incoming wave may fluctuate in phase, time, amplitude and polarization. Test using a spectral interval of full width $W$ and independent upper bounds on **mean** action in-band (2.01) and outside (0.00001). No concealed recharge. Compare a deterministic spectral cutoff, unbounded rare pulses, finite leakage, and a failure of a mean-energy-only claim. Check whether a single short-gap proportion can lose sensitivity. Seek necessity, identify the role of a finite expected peak, and distinguish ideal point events from electronic times.
2. Score an entire gate with exactly two recorded marks using $Z=(2-B)\min(500,1/(\hat d+0.0002))$ for the recorded gap $\hat d$ in units of $1/W$. All other launches score zero. Allow total probability 0.001 for any false pair or invalid timing including afterpulsing, incorrectly inferred payment times and backgrounds. On good launches each time error is at most 0.0001. No efficiency correction on the classical bound. Use a one-sided 1% bounded-mean Chernoff rule and calculate a sufficient size at 95% power, including calibration allowances. Hold all thresholds fixed.
3. Quantum comparator is two photons in a single transform-limited rectangular spectral amplitude mode of width $W$, at a carrier above $W/2$. Work in an envelope approximation. Gate true times in $[-4,4]$ with timestamp padding. Assume probability of the intended source at least 0.999, independent per-photon efficiency at least 0.92 and full recovery by 0.001. Seek a conservative lower bound from true separations between 0.001 and 0.5 and an independent quadrature of the nominal model. Compare ordinary waves with the same spectrum and explicitly programmed larger or powered detectors. Give a physical example at $W=100$ kHz.
4. Simulate 300,000 launches with random seed 270800. Set nominal efficiency 0.94, nonparalyzable recovery 0.001, uniform independent jitter ±0.0001 and dark Poisson mean 0.0002 per gate. Source probabilities for 0, 1, 2 and 3 excitations are 0.0002, 0.0003, 0.999, 0.0005. Keep counts by multiplicity. Generate arrival times independently of any predicted gap law. Include the same random-start wheel and a deliberate large-store counterexample. Verify the single-mode density by a separate integral, refine quadrature separately from sampling and target $10^{-8}$ on deterministic integral identities. Check how sensitive the test is to limiting the score and to poor timing without refitting the chosen test. No physical data.
5. Reject only the stated simultaneous balance, field and readout assumptions. Explain what independent evidence for the optical energy actually reaching the store would require. Check whether the classical inference still applies to a general quantum receiver. Do not assign a new time dimension or a new quantum of action on the basis of a spectral inequality.

## Searches

~~~text
m2634  "photon" "bandlimited" classical detector threshold minimum separation between photons energy storage time bandwidth anti-bunching
m2635  "threshold detection" energy accumulation classical photodetection minimum interarrival time bandwidth shot noise photon model classical field hidden reservoir
m2636  integrate and fire sampling bandlimited input energy bounds minimum time between spikes time frequency concentration prolate
m2637  "time encoding" integrate and fire bandlimited bounded minimum separation interspike interval Lazar Toth theorem
m2638  bandlimited signals sphere concentration energy interval eigenvalue Slepian Pollak Landau prolate minimum interval energy upper bound time bandwidth ratio leakage
m2639  "Landau" "Pollak" uncertainty time and bandwidth inequality sum arccosines energy projection concentration approximate theorem
m2640  bandlimited photon pulses "Slepian" prolate concentration quantum optics single photon detection time bandwidth mode photon number detection interval
m2641  "single-photon" finite bandwidth minimum time detection arrival photon pair separation classical energy absorption photoelectric effect detector quantum speed limit
m2642  "photodetection" classical detector "time" minimum accumulation time energy threshold semiclassical photoelectric detector pulse integrated energy photon absorption limits
m2643  "photon" "interarrival" "bandwidth" semiclassical photodetection classical detector dead time threshold energy g2 quantum pulse single mode
m2644  "two-photon" prolate spheroidal arrival time probability concentration Fock state temporal distribution counting detection pulse time-energy uncertainty classical bound
m2645  "photoelectric" classical model time lag energy accumulation nanosecond classical wave threshold photoelectric effect critic
m2646  early experiments quantization energy absorption two detector clicks short time bandwidth indivisibility semiclassical pulse Grangier Santos
m2647  "prolate" photon concentration limit coincidence probability bound time bandwidth window entangled two photon narrowband pair classical independent pulse
m2648  bandwidth limited wave packets hidden energy model classical threshold photon detection experimental detector "threshold" Born probabilities minimum measurement time
m2649  triggered absorption threshold integrate electromagnetic energy photodetection "time" accumulation "classical" fixed number state bandwidth bounds arbitrary temporal modes
m2650  "Time encoding with an integrate-and-fire neuron" corollary Lazar lower bound trigger times DOI interval 2004
m2651  Slepian Pollak time bandwidth concentration largest eigenvalue sinc kernel theorem I and II DOI Landau 1961
m2652  "Landau-Pollak" generalized projection inequality two orthogonal projections Hilbert spaces arccos uncertainty angle norm time frequency theorem pdf
m2653  "arccos" Landau-Pollak inequality two projections spectral concentration maximum bandlimited signal energy eigenvalue theorem Bonami Karoui
m2654  "quantum optics" electromagnetic energy limit photon absorption bandlimited pulses strength Tsang universal limit electromagnetic energy density spectral concentration photons
m2655  "photoelectric" finite time energy bandwidth picosecond quantum clocks model absorption time minimum hidden variable theory violation
m2656  "antibunching" detection classical field semiclassical detector deadtime hidden field time resolved threshold bandwidth energy storage short times
m2657  photon counting Fock pulses rapidly consecutive clicks classical account time-bandwidth prolate spheroidal photon minimum absorption time
m2658  "finite bandwidth" two photons "photodetection" classical hidden detector energy accumulation lower bound detector reservoir triggered
m2659  "photoelectric effect" time lag classical calculation experimental Compton threshold delay collective absorption detector minimum time
m2660  "Landau-Pollak" theorem uncertainty energy interval eigenfunctions operator arccos orthogonal projections equation arxiv
m2661  interarrival time inverse moment reciprocal divergence waiting times Poisson photons energy budget pair separation expectation infinite mean inverse spacing
m2662  classical photodetection minimum energy divergence expected energy inverse time separation pair close clicks hidden reservoir threshold model
m2663  "photon" "inverse waiting time" histogram short interarrival time energy detection shot noise reciprocal spacing Poisson photodetection
m2664  "photodetection" "energy" inter-event spacing time-frequency bandwidth mean energy divergence threshold absorption short delay classical photons
m2665  "spike train" "inverse interspike intervals" finite energy bandlimited firing rate integrate and fire reciprocal cost
m2666  "interspike interval" inverse mean divergent Poisson process infinite expected reciprocal time instantaneous firing rate sampling
m2667  "minimum spacing" "bandlimited" stochastic spike inter-arrival times pulse energy lower bound finite energy expectations
m2668  "reciprocal" time between events close photon pairs uniform time arrival weighting corrected counts expected mean infinite spectral budget
m2669  "photodetection" inequality time bin photon pairs classical energy lower bound detector storage short delay time resolution anticorrelation intensity light
m2670  "antibunching" "threshold" fast detection separation photoelectric photon time clicks band-limited energy counting rate arbitrary detectors
m2671  "Bandlimited" stochastic process "integrate and fire" power finite second moment spike separation distribution
m2672  "two-photon" relative arrival time distribution autocorrelation wavepacket iid "bandwidth" sinc temporal delay photodetection finite gate
m2673  "inverse interspike" "Poisson" "infinite" Kostal average inverse intervals citation 2018
m2674  bandlimited peak power energy upper bound spectrum integral triangle inequality pulse shaping random field average maximum power transform limited pulse stochastic phase
m2675  "peak power" bandwidth energy maximum Fourier transform modulus pulse compressor transform limited pulse peak power bandwidth theorem optical
m2676  ultrashort laser pulse transform limited peak power integrated square root spectrum bound spectral intensity peak field optical pulse spectral phase
m2677  "peak power" "bandwidth" limited pulse inequality Cauchy Schwarz energy duration transform optical bounds Tsang photon density
m2678  "peak power" photodetector energy inter arrival time statistical inequality average peak power finite bandwidth detector classical time Fock states
m2679  reciprocal photon arrival spacing maximum intensity mean spectral amplitude upper bound time domain photon detection inequality classical threshold photodetection local energy conservation
m2680  "temporal" maximum pulse peak intensity average spectrum stochastic pulses transform limited Cauchy Schwarz cross spectral density coherence maximum
~~~
