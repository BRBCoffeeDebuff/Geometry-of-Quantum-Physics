# 65E · How much beat can two measured deposits leave?

31 December 2026 UTC · [Source ce7e1402](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ce7e14028b9c4d85ec167a96c35bfb30f0a5a4ba) · [Plan](../RESEARCH_PLAN.md)

## What has already been done

Take [64W's](paymentclock.md) two translated flat bands and ask for the **phase contrast** between two opposite relative signs. A clock supplies an independent coherent superposition of equally populated consecutive levels. The receiver captures the entire signal. Its energy increase must lie in one of the same two bands and the only other energetic output is the clock on that same ladder. Can independent readings of the two energy distributions give a sharper limit than imposing the clock and color bounds separately? Test the tempting product rule too. This is a beat comparison, without a real-valued arrival-time claim.

* [Navascués and Popescu, Appendix B.1, Eqs. (57)–(59)](https://arxiv.org/pdf/1211.2101#page=27), [PRL](https://doi.org/10.1103/PhysRevLett.112.140502), already characterize measurements with a finite battery by positive effects in each total sector, including the converse. [Ahmadi, Jennings and Rudolph](https://arxiv.org/abs/1209.0921), [NJP](https://doi.org/10.1088/1367-2630/15/1/013057), §III, treat discrimination with a reference. [30A](../Absorption/deposit-proof.md) fixes a payment, [30D](../Absorption/bands-proof.md) includes continuous bands and a residual energy interval. [52A](../OpticalStates/clockfuel-proof.md) treats the adjacent coherence bound. Use these as prior work.
* [Kiukas et al., Proposition 1](https://arxiv.org/pdf/2011.07239#page=2), [PRA](https://doi.org/10.1103/PhysRevA.105.012205), give the coherence versus Hellinger affinity inequality for compatible observables. [Xu et al., Fig. 1](https://arxiv.org/pdf/1910.08779#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.125.060404), implement detector coherence tests with weak-field homodyne readout. Their reference and photon detectors do not impose our closed energy ledger.
* Seek only an explicit elimination of the unobserved allocations with a physically restricted residual energy. Search included later work on measurements, battery control and frequency erasure, and statistical experiments for the nonuniform extension. Indexed sources and available texts only. No priority claim.

## Fixed comparison

Use energies in units of a calibrated action times the angular frequency gap. One incident excitation occupies $1+x$ or $2+x$, $x$ uniform in $[0,.1]$ and matched in amplitude and phase. Use three consecutive clock levels from zero. The true probabilities of a high receipt on low input and a low receipt on high input are each .10 in the primary example. Interleave separate pure-band calibrations with uniformly random opposite signs on equal coherent superpositions. Read meter energy, remaining reference energy and a signed pointer on all trials. Compare the ordinary single-excitation conserving instrument with direct propagation of amplitudes, separately dephased clock, incorrect phase and an unreported extension to 30 levels. Normalized classical intensities of the same coupled modes compare wave weights only. Keep distinct the lossless idealization and the handling of invalid records.

Seek a sharp upper bound and attaining energy-preserving interaction. Verify norms, forbidden transitions, energy balance, amplitudes and contrast within $10^{-9}$. Check endpoints, asymmetric gains, clock sizes 1, 2, 4 and 8, time translation and at least two integration meshes. Use the supporting line at .10 for a linear rejection rule. Take 100,000 independent launches per family, seed 65005, reject for excess .06 with .015 adverse bias. Include clock population and phase errors, loss, out-of-band deposits, timing drift, source impurities, incomplete capture, other stores and detector recovery in the calibration.

## Search log

~~~text
site:arxiv.org energy conserving measurement finite batteries overlap adjacent levels qubit POVM post measurement states classical outcomes Wigner Araki Yanase multiple outcomes conditional energy Navascues Popescu 2026
site:arxiv.org time reference resource theory asymmetry energy measurements detector deposits which path visibility frequency erase which frequency frequency bin qubit erasure clock photodetection energy distinguishability coherent color
site:arxiv.org joint measurements under energy conservation color time label phase visibility error Wigner Araki Yanase reference frame resource 2025 2026 quantitative tradeoff
site:arxiv.org maximal fidelity coupling fixed marginals Hellinger affinity maximizing Bhattacharyya coefficient given marginals Blackwell order binary experiments join lattice receiver operating characteristic
site:arxiv.org Blackwell lattice join binary experiment minimum information coupling fixed marginals union information f divergences Bertschinger Rauh 2025 2026
site:arxiv.org quantum visibility which path information fringe contrast quantum eraser apparatus energetics distinguishability Bhattacharyya coefficient pointer Englert wave particle duality measurement outcomes
"Blackwell" "join" "binary" "union information" degradation lattice minimization channels PID Kolchinsky zonotopes coupling Griffith
"Blackwell" "join" "zonotope" binary channel Bertschinger Rauh Kolchinsky join union information "f-divergence" Mages 2026
"Blackwell" join binary experiments optimal coupling testing region convex hull tradeoff f differential privacy composition dominant pair 2025
site:arxiv.org clock energy conservation coherence quantum absorption process measurement visibility energetic cost interferometer reference photodetector coherence qubit apparatus Ozawa 2026
site:arxiv.org "How energy conservation limits our measurements" energy conserving measurement generalization Navascues coherent batteries 2025 qubit measurement channel
site:arxiv.org "fringes" frequency erasure photon different colors energy time upconversion distinguishability which color clock beat
~~~
