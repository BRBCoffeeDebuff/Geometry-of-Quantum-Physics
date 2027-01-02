# 90C · Can classical phase fluctuations and two counters reproduce the records?

2 January 2027 UTC · [Source dfa72cf3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dfa72cf3f498b4d3dd9b0038c31cbad4839ff9fa) · [Plan](../RESEARCH_PLAN.md)

## The comparison

Use the zero-shift branch of [90B](shiftflags.md) and collect the full common band. Randomly apply a global relative phase 0 or $\pi/2$ to one input before the balanced mixer. Count all four outcomes of a pair of on/off detectors per trigger, separately for full intensity and for common transmission 0.16. Test whether geometry and classical input fields alone can explain the predicted records, keeping the detector assumptions visible. This is local interference. There is no space-like separated choice or Bell claim.

## Prior work and differences

* [Sadana et al., Eq. (3) and four-angle data on manuscript p. 3](https://arxiv.org/pdf/1810.01297#page=3) explicitly vary the relative phase and show a near-unit classical dip. The phase control is prior work. [Younes, Descamps and Fabre, December 2026 preprint, section on classical fields and Fig. 3](https://arxiv.org/pdf/2612.28823#page=5) give a recent comparison using intensity correlations. Keep phase leakage and opposite-sign phase switching as controls.
* [Lachman and Filip, New J. Phys. (2019), Fig. 2b, Eqs. (9)–(10) and two-copy section](https://arxiv.org/pdf/1908.02578#page=6), [DOI](https://doi.org/10.1088/1367-2630/ab34b0), compare a three-detector arrangement using a second splitter, success pairs and triple errors with a phase-randomized classical optimization. Here only two counters, two commanded phases and a zero-tag probability are needed. [Navarrete et al., manuscript p. 4](https://arxiv.org/pdf/1710.08495#page=4) analyze practical threshold detectors and phase-randomized weak coherent inputs.
* [Sperling et al., Phys. Rev. Lett. 118, 163602, equations (2)–(7)](https://arxiv.org/pdf/1701.07640#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.118.163602), use identical responses in balanced multiplexing. [Bohmann et al., manuscript Eq. (4)](https://arxiv.org/pdf/1905.12645#page=2) already use monotonicity and Chebyshev's integral inequality after splitting **one** classical input. The complementary output intensities here can move in opposite directions with two arbitrary input fields. [60W](response.md) and [60X](filters.md) cover steep thresholds and attenuation tests for a different source and four counters.
* Public manuscripts, journal records and indexed related work only. No priority claim. Remaining target is an exact finite-phase click bound at any brightness and a separate geometric comparison with attenuation allowing steep monotone counters. Keep both the optical phase and the count rule explicit. Do not infer a universal rejection of classical physics from an interference dip.

## Test design

Classical inputs are arbitrary correlated possibly multimode fields independent of the two fresh settings. Under conditionally independent Poisson counts with matched efficiencies, test whether the probability of both counters firing is at least half the square of one minus the square root of the probability of neither firing. Challenge equality with fixed intensity, intensity mixtures, partial overlap and varying phases. Then remove the Poisson premise. Under conditionally independent matched arbitrary monotone click laws seek a lower bound $8/9$ times the squared mean single-port firing rate on the attenuated trials. Also test distinct fixed monotone laws and a product bound with factor $1/2$. Try to break both by increasing the attenuation setting beyond $3-2\sqrt2$, correlating counter sensitivities or announcing a phase. Allow a phase separation error of at most 0.02 radians. Keep pointwise assumptions separate from averaged calibrations.

Quantum comparison at matched single-photon efficiency 0.70, independent dark probability 0.0001 per gate at each counter, one photon in each input in the same mode. Keep all attempts. Study vacuum admixture, an extra photon, imperfect overlap, missed gates, and the conventional no-interference control. Code the optical Fock amplitudes separately from the analytic event laws. Test deterministic inequalities to $10^{-9}$ with explicit step responses, phase sweeps and random mixtures, reserve nonidentical smooth counters and a three-mode ensemble. Simulation seed 90003. For the experiment use 100,000 independent attempts at each of the two powers, fair phase choices made independently on each. Compare all three inequalities with one simultaneous confidence region at 99% using four probability estimates. Allow downward or upward bias 0.0005 per probability for calibration, drift or missed records. Treat additional simulations as diagnostics only. The null under test is the calibrated classical comparator in each case.

## Follow-up after the first simulation

The distribution-free Hoeffding region resolved the matched comparison but failed for the weaker distinct-counter inequality. Preserve that outcome. As a secondary sensitivity analysis, recompute all four bounds using the one-sided exact binomial inversion already used in [90B](shiftflags.md), under identically distributed independent triggers. Allocate 0.005 to each of the Hoeffding and exact families, divided by four for the latter. Verify inversion against the binomial tail. Include a full-table control using preassigned correlated counter thresholds as suggested by the [60W](response.md) sweep. This control goes beyond a single alternately blind port. These are post-simulation diagnostics. A laboratory test should specify its statistics in advance.

## Search log

~~~text
"Hong-Ou-Mandel" classical bound click probabilities threshold detectors phase randomized coherent states visibility 50% independent pulses intensity fluctuations no click coincidence Poisson exact
classical limit HOM interference "threshold detectors" arbitrary intensity classical states random phase no click bound coincidence probability positive P
"classical" "Hong-Ou-Mandel" arbitrary classical light phase averaging violation fifty percent coincidence dark counts first order interference on off detectors independent random phases
"classical" HOM interference phase cycling orthogonal phase randomization two phases 0 pi/2 50% bound nonlinear click detectors visibility first-order classical wave fake
"Hong-Ou-Mandel" "phase randomization" discrete phases classical visibility threshold  phase switching coherent states accidental coincidence nonclassicality pi/2
site:arxiv.org Hong Ou Mandel "classical light" phase randomization coincidence bound intensity correlations independent of phase reference 50% classical imitation classical fields 2026
classical Hong Ou Mandel bound arbitrary classical optical pulses phase randomized threshold click probability Poisson detection visibility bound two outcomes
nonclassicality test Hong Ou Mandel no click probabilities classical intensity averaging threshold detectors optical interference two inputs 50 percent discrete phases
"Hong-Ou-Mandel" "no-click" "classical" phase randomized coincidence probability criterion Lachman Filip test threshold no click probabilities Bessel function witness balanced splitter
"Hong-Ou-Mandel" "no-click" classical bound fixed relative phase vacuum probability click coincidences threshold detectors phase randomized intensities analytic criterion two photon
phase randomized classical states HOM "click probabilities" vacuum projection double clicks bound classical inequality coincidence no-click arbitrary input fields 2026
classical mimic Hong Ou Mandel phase lock random choice π/2 threshold detectors pulsed beam splitter compare phase settings classical coincidence phase cycling switching visibility witness after:2020-01-01
site:arxiv.org classical HOM coincidence visibility limit randomized phase switching loophole arbitrary correlations optical fields  classical mimicking Hong Ou Mandel nonclassicality  2026
"Hong-Ou-Mandel" "Lachman" success error probability threshold classical nonclassicality interference Hong Ou Mandel bounds coherent inputs discrete phase on off detectors
"Poisson" "Hong-Ou-Mandel" "no click" classical nonclassicality inequality probability coincidences on off detectors classical coherent states attenuated random phase Jensen convex
"no-click" criterion classical fields Hong-Ou-Mandel splitter two inputs random phase multimode coherent states Bessel classical bounds visibility nonclassicality photocounting coincidence inequality anticorrelation Grangier Roger Aspect classical detection criteria no clicks probability
classical light "Hong-Ou-Mandel" arbitrary monotone detector threshold response nonlinear detectors attenuate phase switching hidden variable test coincidence lower bound classical imitation click
"Hong-Ou-Mandel" classical light threshold model detector timing loophole detector nonlinearity comparator attenuation classical simulation event by event thresholds signal 2026
nonclassicality phase-randomized pulses nonlinear unconstrained identical detector responses attenuation no-click inequality classical multimode optical classical criterion arbitrary response Sperling measurement independent HOM
site:arxiv.org "nonclassicality" "detector-independent" click coincidences arbitrary response on off covariance nonclassical classical light split identical detectors Sperling
site:arxiv.org nonclassicality arbitrary detector response optical splitter attenuator monotone no click multiplexing detectors correlated classical threshold detectors robust witness
site:arxiv.org classical simulations Hong Ou Mandel "threshold" nonclassicality detector contextual classical local coincidence optical response phase beam splitter after:2019-01-01
~~~
