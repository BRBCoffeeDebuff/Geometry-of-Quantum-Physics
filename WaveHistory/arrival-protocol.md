# 27C · Free arrival and the information a clock needs

28 December 2026 UTC · [Source a35b192](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a35b1921bffbaa198d960722ae4dd75280e7f460) · [Fixed-interval result](cuts-proof.md)

## Smallest claims

1. In a one-way guide the detector position fixes the distance along the apparatus. Does a regular, reparametrization-invariant minimum with free laboratory arrival and free internal state reduce to the preceding local-motion theorem under reversible composition? Separate a speed constraint and a fixed internal state at the detector.
2. Even if one grants a rule for an average time, can a model predict it from the full local clock histogram, polarization at every time, spectra in two fixed polarizations and the polarization at the carrier? Seek a pair with identical supplied data and different unconditioned mean arrival after the same lossless device. This is a sufficiency question about an explicit state description. It makes no assumption that a mean equals a fastest ray.

## Prior work and limits

* [Perlick, Gen. Relativ. Gravit., published DOI](https://doi.org/10.1007/s10714-005-0225-6), [Definition 4.1 and Theorem 4.2](https://arxiv.org/pdf/gr-qc/0508029#page=10) characterize stationary arrival at a receiver worldline for lightlike curves by geodesics. This is an important constrained problem. It does not prescribe a pulse centroid or a unique global minimum. [Liberzon, *Calculus of Variations and Optimal Control Theory*, §4.1.1](https://liberzon.csl.illinois.edu/teaching/cvoc.pdf#page=91) gives the free-time fixed-endpoint condition. Position as independent variable, the transversality relations and the convexity of a regular Finsler norm on transverse directions are standard. Reuse [27B](cuts-protocol.md) for subdivision and the free end.
* **Mean delay is established physics.** [Gordon and Kogelnik, PNAS 97 (2000), §5, Eqs. 5.20–5.29](https://pmc.ncbi.nlm.nih.gov/articles/PMC34323/) express pulse moments using a frequency derivative and the polarization dispersion vector. The indexed text gave the numbered sequence, some equations were image placeholders and the direct article request met a browser check. [Brunner, diploma thesis, Eqs. 7–9](https://arxiv.org/pdf/quant-ph/0309055#page=3) discuss separation of polarizations in time and later conditioning. We collect both polarizations. [Kopf et al., Optica (2021)](https://doi.org/10.1364/OPTICA.424960), [Eqs. 1–2 and Fig. 1](https://arxiv.org/pdf/2103.03047#page=2), generate spectral polarization by delaying waves. Pulse splitting and the delay of an individual component are prior work.
* [Tang et al., Optica 2 (2015)](https://doi.org/10.1364/OPTICA.2.001014), [Fig. 1 and preparation following Eq. 2](https://arxiv.org/pdf/1311.5034#page=3) expose polarization-frequency correlations through a birefringent channel. [Davis et al., PRA 98 (2018)](https://doi.org/10.1103/PhysRevA.98.023840), [spectral shear, §III](https://arxiv.org/pdf/1802.07208#page=5), recover single-photon spectral phase by additional interferometry. The candidate comparison matches time-resolved polarization as well as two intensity spectra, with an unfiltered total clock output. A spectrally resolved polarization measurement is allowed to distinguish the preparations.
* Searched optical and control formulations, earlier and later pulse tomography, polarization dispersion, phase retrieval, conditional environmental states and arrival observables. [Recent spectral vector photon preprint](https://arxiv.org/abs/2612.26437) available as indexed excerpts only. No exact matched-input comparison located. The optical method and its principles have extensive precedent. This search cannot establish priority.

## Frozen optical comparison

Use dimensionless $x=t/\sigma$ with intensity RMS width $\sigma$ and normalized $g=(2\pi)^{-1/4}e^{-x^2/4}$. Choose the two equally powered polarization components of each pulse as

$$
 E_{h,\pm}(x)=g(x)\exp(ih c x^2/2\ \pm i u x)/\sqrt 2,\qquad h=\pm1 .
$$

Fix $c=1,u=1/2$. Delay the first component by $a=1$ relative to the second. Then delay the diagonal sum by $b=2$ relative to the difference. Delays are in units of $\sigma$. Compensate carrier phases. Keep both outputs. Use a transform-limited common-phase control $c=0$, zero first or second delay, reverse first delay, and hold out $(a,b,c,u)=(1.3,1.4,0.8,0.65)$ and a deliberately wrong relative phase. Compare the equal-clock prediction, direct translated fields, an independent frequency propagation, and a closed-form mean. Require absolute discrepancies below $10^{-9}$ in normalized moments after separate window and step refinement. Report the loss and missed-trial assumptions.

Use the total mean arrival relative to the midpoint of the two known delay ranges. Primary record is clipped into $[-6,6]$ in RMS units including independent Gaussian jitter 0.2. One contrast, 20,000 synthetic launches per sign, seed 270300. Generate events independently of the mean formula. Use simultaneous two-sided Hoeffding limits for the two means at family risk 0.01, an independently required absolute bias allowance 0.01 per mean including preparation, instrument and clipping to infer a true mean, and a separate comparison to the clipped model where possible. Reject a common mean only for disjoint intervals. The ideal preparation equality is a hypothesis. With finite calibration address the lack of any guaranteed continuity of arbitrary hidden readouts. Report a sufficient size and a physical example in seconds. No observations or new law of photodetection.

## Search log

Exact web and scholarly queries on 28 December 2026 UTC. Includes the related question of which data suffice under other analyzers.

~~~text
m2394  free terminal time variational principle Hamiltonian vanishes free endpoint fixed surface transversality Pontryagin optimal control
m2395  Fermat principle moving detector worldline Finsler light rays arrival time Perlick null geodesic Fermat metrics time dependent wind Finsler spacetime
m2396  strong convexity homogeneous Finsler metric restrict velocity hyperplane reparametrize Lagrangian graph time as variable optical length geodesics
m2397  stationary light travel-time functional internal polarization arrival time shortest path birefringent crystals Fermat group delay
m2398  "Fermat" polarized light shortest travel time birefringence ordinary extraordinary rays wavepacket superposition group delay
m2399  light signal group delay Wigner Smith polarization mode dispersion additivity concatenation mean arrival time vector fiber centroid temporal broadening
m2400  time delay optical pulse centroid Wigner Smith operator variance pulse broadening polarization modes arrival mean addition group delay
m2401  photon time of arrival distribution polarization PMD birefringence paths two cascaded plates reversal pulse variance weak measurements exact
m2402  "arrival time" "polarization mode dispersion" mean delay arbitrary polarization group delay spectral pulse power Stokes first moment
m2403  birefringence compensation PMD interferometer two paths time-bin two opposite birefringent crystals echo optical quantum delayed arrival cancellation
m2404  classical light polarization first passage distribution arrival single deterministic delay convolution time broadening lowest mode photon hidden variables negative Wigner Smith
m2405  coherent differential group delay witness of indivisible evolution time of arrival variance stochastic additive propagation concatenation polarization mode dispersion
m2406  Fermat principle light time delay distributions relation to geodesics signal causal front group velocity pulse splitting phase clock optical travel time
m2407  free end monotone position as independent variable optimal path free terminal time optimal control change of independent variable time as state
m2408  optical pulse temporal and spectral intensity equal opposite chirp ambiguity Pauli partner complete complex vector pulse characterization Stokes time resolved spectral polarization
m2409  "temporal" "Stokes" "spectral" unknown common phase time-resolved polarization shaped pulses spectral phase reconstruction pulse polarization ambiguous chirp Stokes vector
m2410  optical coherence first order two time coherency matrix pulsed polarization Wigner Stokes function trajectory local time polarization spectral correlation
m2411  time and frequency polarization quantum "Pauli partners" identical intensity measurements time frequency phase retrieval polarization spectroscopy
m2412  "time-resolved" "spectral" polarization pulse absolute phase "Stokes" chirped time varying polarization spectral interferometry vector pulses measurements
m2413  "polarization mode dispersion" centroid pulse arrival time mean Wigner operator Smith delay equivalent PMD vector polarization frequency dependence pulse broadening moments Poole Kogelnik
m2414  centroid "mean delay" polarization-mode dispersion PMD frequency dependent input polarization moment pulse arrival time principal states optics equation
m2415  "polarization" "arrival time" "mean" PMD centroid temporal first moment Pauli operator Wigner Smith time-delay operator expectation frequency optics cascade
m2416  "mean arrival time" optical pulse frequency dependent polarization time delay Preisser Peatross net delay spectral average energy flux
m2417  "time delay" "Wigner-Smith" "polarization" arbitrary input pulse bandwidth arrival optical fibers delay operator mean propagation
m2418  polarization maintaining fiber PMD differential group delay ultrashort pulses opposite chirp time varying polarization beam splitter centroid
m2419  "polarization" optical chirp "frequency shear" opposite chirp time varying polarization delay optical wave plate identical pulses dispersion mean delay
m2420  polarization qubit initial correlations environment witness time delay pulse shaping frequency local system dephasing birefringent crystal trace distance photon correlations
m2421  witness initial system environment correlations using local operations photonic polarization frequency birefringent distinguishability same reduced states delayed polarization
m2422  spectral interferometry chirp measurement shear phase delay SPIDER time domain monochromatic phase unknown pulse interferometry vectorial pulse
m2423  "first moment" "frequency dependent" "PMD vector" mean delay Gordon Kogelnik 2000 equations  Fourier PMD fundamentals PDF centroid vector
m2424  "PMD fundamentals" Gordon Kogelnik equation "mean" normalized Stokes spectral signal delay Eq 61 2000 polarization delay
m2425  "mean signal delay" polarization input frequency dependent Stokes pulse first moment concatenation PMD centroid arbitrary pulses
m2426  "centroid" "polarization mode dispersion" signal delay measurement input state of polarization spectra first moment frequency dependent time integration
m2427  "mean delay" "Stokes" spectral polarization recovery tomography differential group delay birefringent Fourier transform
m2428  Fourier transform spectroscopy polarimetry using birefringent polarization interferometer rotating retardance reconstruct spectral Stokes profiles
m2429  "Fourier transform" "Stokes" time delay optical pulse polarization spectra tomography single spectropolarimetry interferometer differential group delay two retarders
m2430  "mean arrival time" reconstruction "Stokes" pulse polarization PMD differential group delay time resolved polarimeter partial polarization Fourier transformation
m2431  "Fourier-transform" quantum state tomography polarization frequency temporal delay single photon joint spectral polarization density matrix birefringent crystal
m2432  polarization spectral coherence wavelength dependence qubit initial correlation reconstruct Fourier birefringent crystal photon frequency delay tomography
m2433  frequency dependent polarization separability witness photon local measurements Fourier Transform PMD mean arrival delay as observable polarization
m2434  exact equivalence all pulse centroid delay spectra visibility indistinguishable input polarizations Wigner Smith polarization coherency arbitrary lossless network time moments
m2435  time delay moment propagation medium minimum sufficient description temporal moments optical frequency coherency phase arbitrary wave system Hermitian Smith delay operator
m2436  site:liberzon.csl.illinois.edu free final time Hamiltonian transversality zero maximum principle fixed endpoint boundary
m2437  "independent variable" time as state minimum-time optimal control distance path parameter monotone vehicle speed time spatial coordinates
m2438  Gordon Kogelnik PMD fundamentals "5.27" "5.28" signal delay Jones 10.1073 PNAS
m2439  "PMD fundamentals" "5.27" frequency-dependent state of polarization mean signal delay input arbitrary spectrum filetype:pdf
m2440  "pulse" "frequency-dependent polarization" PMD "differential group delay" two orthogonal chirped Gaussian envelopes centroid cascaded crystals time delay reconstruction
m2441  "Experimental detection of polarization-frequency quantum correlations" local witness same states birefringence experiment
m2442  "Fermat principle" "time-dependent" guiding light free terminal time future Lorentz Finsler light arrival 2026
m2443  "spectral vector photons" birefringent time frequency polarization nonseparable phase delay spectral Stokes chirped polarization
m2444  Pauli problem opposite chirp Gaussian same time-frequency distributions ambiguity partners observable polarization tomography
m2445  pulse characterization of polarized ultrashort pulses time dependent Stokes relative phase common time dependent phase unobservable Stokes tomography time-resolved
m2446  two frequency shifted opposite chirped pulses identical time and frequency Stokes relative phase indistinguishable polarization dependent temporal moments
~~~
