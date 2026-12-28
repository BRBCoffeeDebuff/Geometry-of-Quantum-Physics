# 27I · Can one finite store serve every pulse length?

28 December 2026 UTC · [Source 7237753](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7237753e539f3d81582b4065beae3ea14e2dd435) · [Spectral test](gaps-proof.md)

## Screen

Take the same continuous action supply and instantaneous payments, now with arbitrary fixed capacity $B$. Test whether a family of progressively longer and spectrally narrower pulses defeats this model even with fixed efficiency, dead time and timestamp resolution. The observable is the number of predetermined windows containing at least $k>B$ marks in one launch. Contain the incident field only by mean in-band and out-of-band action limits. Compare a coherent beam first. Include a fixed photon number as a second, theoretical control.

* [RFC 3290, §5.1.3, pp. 21–22](https://www.rfc-editor.org/rfc/rfc3290#section-5.1.3) gives the established rate and burst limit for a token bucket. [Stevens and Zador, NIPS 1995, abstract](https://proceedings.neurips.cc/paper_files/paper/1995/file/d8700cbd38cc9f30cecb34f0c195b137-Paper.pdf) contrast Poisson and threshold timing. [Marchette and Priebe, draft §2 on scan statistics](https://www.cis.jhu.edu/~parky/CEP-Publications/MP-Connections2008.pdf#page=2) treats searching over windows for local signals. Use disjoint fixed bins to avoid a moving-window correction. Standard extreme occupation arguments and the fixed-rate obstruction are prior ideas.
* [Uzunova and Semenov, PRA 105, 063716](https://doi.org/10.1103/PhysRevA.105.063716), [Eq. 6](https://arxiv.org/pdf/2206.04032#page=2) give coherent Poisson counts and discuss the relationship to semiclassical optics. [Semenov et al., PRA 109, 013701](https://doi.org/10.1103/PhysRevA.109.013701), [p. 2, second and third restrictions](https://arxiv.org/pdf/2303.14246#page=2) describe the nonparalyzable counter assumption. Use that model, ideal threshold attempts and known timing error. Gradual recovery requires a different comparison. [27G](wheel-protocol.md) and [27H](gaps-protocol.md) cover classical threshold models, fixed-number timing and spectral concentration.
* Searched backward and forward across network traffic, energy harvesting, spike encoding, extreme spacings, correlated optical detection, shot noise and detector recovery. Found no matching bound combining many marked windows, a mean spectral budget with leakage, a finite store and recovery. Access included abstracts and preprints and was incomplete. No priority claim. Agreement of semiclassical and quantum predictions here is itself an important control.

## Frozen comparison

1. Work in the narrowband action model. Let a pulse have full bandwidth $W$, mean number $n$ and mean profile proportional to $\operatorname{sinc}^2(Wt)$ from a flat spectrum. Vary $W$ inversely with $n$ at fixed peak flux. Compare in-band peak power and the total out-of-band energy over all qualifying windows. Allow arbitrary waveform fluctuations, correlated hidden charge and loss. Bound probability of at least $K$ qualifying windows. Check fixed and growing $K$, false marks and an extra power input.
2. Use $M=12000$ adjacent slots of length $L=1$ microsecond centered on time zero, $WML=0.4$, $n=21600$. Require four recorded marks in each of at least 12 slots. Test capacity two. Mean input limits 21700 units in band and 0.10 outside. Allow a 0.02 probability of any bad launch per model, including false marks or calibration failure. Timestamp uncertainty at most 2 ns. Nonparalyzable recovery by 10 ns, independent trigger efficiency at least 0.9. Seek a conservative lower bound by retaining a homogeneous Poisson subprocess at 95% of benchmark mean times the minimum intensity ratio and efficiency. Inspect interior triggers separated by more than the recovery time, including interference by earlier triggers. Compare a held-out number state by coupling. Establish a size for a one-sided 1% test with 95% power, or record overlap.
3. Simulate 128 independent gates per model. Generate the coherent process directly by thinning a homogeneous process, a fixed number by independent times, and a wheel by crossings. Include a counter driven by external power through semiclassical Poisson attempts and a deliberately slow 300 ns recovery. Nominal efficiency 0.92, uniform jitter up to 2 ns, independent Poisson dark mean 0.005 per gate. Seed 270900. Retain every gate, including missed attempts, recovery losses and blank windows. Compare the independent analytic pre-recovery expectation with simulation. Check the guarded lower probability by an independent numerical integral or series to $10^{-10}$. Examine shorter gates separately. Test only the one fixed criterion. No inference about hardware without genuine payment and optical calibration.
4. Give the simplest reason for the large-occupation result, an explicit failure under dead time or an enlarged store, and the cost as capacity increases. Do not call rejection a distinction between quantum and standard semiclassical photodetection.

## Search log

~~~text
m2681  minimum k spacing sampled independent continuous densities extreme clusters distribution n power minimal spacings k-order limit theorem
m2682  smallest k spacing order statistics generalized minimal distance distribution uniform points clusters extreme spacings theorem Weibull density order
m2683  "minimum" "k-spacings" uniform spacings extreme law theorem minimal length k consecutive spacings generalized
m2684  asymptotic "minimal" m spacings ordered statistics limit distribution shortest interval containing k points random uniform
m2685  maximum scan statistic Poisson random points shrinking windows asymptotics n uniform balls into bins negative association highly occupied cells
m2686  balls bins negative association multinomial occupancy counts proof maximum load n log n loglog threshold
m2687  quantum optics short time photon clustering nearest photons scan statistic photon arrival extreme value k photon spacing Fock states
m2688  "photon counting" "scan statistic" photon arrival times short cluster photon Fock detection bandwidth dead time
m2689  energy reservoir detector fixed capacity classical time pulse light absorption "Fock" threshold photodetection arbitrary numbers clicks energy
m2690  time resolved statistics Fock n photons classical hidden wave energy reservoir detector bandwidth photoelectric threshold timing constraints multiple clicks
m2691  "multiphoton" temporal clusters small gaps coincidence n photons "spacing" independent arrival order statistics smallest time intervals
m2692  "scan statistics" detection limit energy harvesting buffer discrete energy packet arrivals stochastic n particles concentration finite reservoir
m2693  minimum time cluster photon counting detection rate classical field bound powers fixed threshold maximum counts arbitrary wavelength detector classical coincidence
m2694  energy capacity optical photodetection point process maximum photon cluster charge reservoir dead time saturation classical energy conservation
m2695  "threshold" "photon counting" absolute refractory pulse train energy cost maximum number clicks discrepancy nonparalyzable arbitrary Fock pulse
m2696  Poisson process bounded store constant light energy reservoir deterministic classical flux photon clicks impossibility finite storage discrepancy
m2697  "photodetection" "energy conservation" Poisson counting stochastic semiclassical energy continuous light Mandel absorbed photon threshold detector
m2698  "classical" "photodetection" Poisson model hidden energy classical theory counting coherent state energy reservoir semiclassical wave counts photon detector
m2699  "photon detection" finite reservoir energy conservation Poisson photoelectrons number fluctuations noiseless coherent light classical apparatus
m2700  "Poisson" coherent light photodetection energy conservation violation semi classical photoelectron production energy balance detector stochastic counting
m2701  "Poisson process" violates "energy causality" battery transmission attempts energy harvesting ideal output energy queue finite battery smoothing
m2702  "Poisson" "token bucket" finite capacity maximum burst length constraints traffic shaping conformance probability upper violations scan statistic packet networks
m2703  "energy harvesting" "Poisson" "finite battery" desired sample times energy causality capacity uniform power
m2704  "coherent state" deterministic semiclassical light "Poisson" counts with dead time nonparalyzable detector click point process review experimental
m2705  detector constant photon flux minimum interarrival deadtime exponential waiting distribution nonparalyzable Daniel Donohue photon arrivals laser histogram
m2706  Poisson photon counting coherent pulse time resolved mean flux deadtime Poisson coherent state point process temporal envelope analog shot noise experimental statistics
m2707  "photocounting" detector dead-time coherent states distribution click time continuous wave photon recovery statistics Mandel photoelectric counts
m2708  "energy conservation" "semiclassical" laser coherent light photocurrent shot noise power classical wave light photons detector quantum semiclassical critiques
m2709  "photon absorption" classical light finite reservoir fixed energy "shot noise" photodetector hidden energy photodiode coherent state energy conservation
m2710  "quantum measurement" "coherent" "energy conservation" semiclassical theory of photodetection photon indivisibility continuous irradiation energy Poisson pulse
m2711  "Poisson" "photodetection" classical coherent state point process source photon arrivals time varying coherent states MIT Shapiro detector Poisson
m2712  "Poisson" "coherent state" semiclassical photodetection arrival times coherence laser experiment beam splitter fluctuations quantum and classical counts same
m2713  "token bucket" rfc 3290 interval length t B rate limit bursts bandwidth packet traffic statistical arrival envelopes Poisson
m2714  "token bucket" deterministic packet departures energy causality finite buffer stochastic arrival upper bound Poisson maximum window long time lower bursts network calculus
m2715  "photon counting" "Poisson" laser bandwidth maximum burst coherent state detector classical wave inequality energy consumption hidden source semiclassical
m2716  "photon" energy "shot noise" classical detectors continuous energy finite reservoir fluctuations absorber hidden model no go theorem laser photocurrent
m2717  "integrate-and-fire" "Poisson" time rescaling spikes rate maximum burst energy capacity intensity power stochastic firing noise deterministic input
m2718  "Poisson process" "scan statistic" non-overlapping windows maximum count probability lower bound disjoint intervals transient clusters statistics
m2719  "scan statistic" Poisson window minimum spacings fixed number points dead time astrophysical events photon burst detection
m2720  "quantum optics" finite storage detector continuous energy integrator laser Poisson clicks no go classical pulsed deterministic power detector photon
m2721  time-frequency "energy" "photocounts" semi-classical light detector rate finite reservoir bandwidth click quantum optics photoelectric effect model energy conservation
m2722  "semiclassical" "energy conservation" "photon" "shot noise" detection waves alternative explanation energy balance classical supply classical pulse
m2723  "measurement of the photon statistics" dead-time laser photon counting pulsed coherent state recovery experiments coherent state counts dead-time Semenov 2025
~~~
