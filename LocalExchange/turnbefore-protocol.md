# 77P · Can a random mixer remove the meter's sensitivity to the way light arrives?

1 January 2027 UTC · [Source 4d94c824](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4d94c824eb5b875148f7e4479c24e14813349cb6) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and scope

In [77O](halfsum.md) test the same four settings with a common receiver whose response can depend on the **entire incident vector**, including its phase and temporal shape. Ask whether a fresh hidden passive unitary after the routing restores the scalar ordering in law for a response nondecreasing along every ray. Seek failures with arrival-time discrimination, incomplete randomization, matched low moments or a setting label available to the detector. Keep any earlier memory.

## Closest work and access

* Uniform rotation takes a fixed vector to the uniform sphere. This is established Haar invariance. [Russell et al., Fig. 1 and construction](https://arxiv.org/pdf/1506.06220#page=2), [NJP](https://doi.org/10.1088/1367-2630/aa60ed), give randomized optical implementations. [Leverrier and Cerf, Eq. (3) and the discussion p. 3](https://arxiv.org/pdf/0904.4862#page=3), [PRA](https://doi.org/10.1103/PhysRevA.80.010102), identify fixed-number mixtures invariant under passive optics. [Gross et al., p. 2, item 2](https://arxiv.org/pdf/quant-ph/0611002#page=2), [JMP](https://doi.org/10.1063/1.2716992), give the moment-matching scope of finite unitary designs. Check if such moments suffice for this question.
* [Bohmann et al., Eq. (4)](https://arxiv.org/pdf/1905.12645#page=2), [PRR](https://doi.org/10.1103/PhysRevResearch.1.033178), use ordered response to a common classical intensity with several readers. [Multiplexed witnesses, Fig. 1 and discussion p. 4](https://arxiv.org/pdf/2603.06237#page=4), arXiv preprint, include detector-response modeling. Here the same receiver sees one fresh choice between two individual inputs and two totals. [60Y](angles-filter.md) tests classical scalar ordering by other settings.
* [The earlier literature screen](halfsum-protocol.md) includes measurement imperfections and the calibration needed for discontinuous responses. Searches cover passive averaging, random optics, moment methods and the limitations of multiplexing, with indexed sources and open texts. No priority claim for the comparison.

## Preregistered checks

Use the 77O contrast, source, fixed gate and nominal losses. The extra mixer is common and downstream of the switch. Keep all 30,000 scheduled attempts, risk .001 each for sampling and joint calibration, total conditional error .004 including imperfect averaging. Seek power .95 at one photon in each mode and a reference quantum counter with potentially unequal mode efficiencies. Explicit example uses intrinsic efficiencies .98 and .94 and route transmissions .96, .98, .50 for a single, full, dim connection. Assume dark rate at most .01 and at most .01 arbitrary contamination replacing otherwise good trials. Treat as a separate proposed comparison. Give a sufficient bound on distributional error in the classical experiment and address its calibratability.

Test a two-mode pulse with equal intensities and a peak threshold .85 in units of one arm, true rotation, randomized permutations and a finite moment-matching set. Generate unitary mixing independently of the idealized response formulas. For the quantum calculation propagate occupations and integrate mixed-mode probabilities independently of the number-sector average. Compare quadrature at several orders and sampling at several batch sizes, seek deterministic agreement to $10^{-9}$ for smooth averages and .003 absolute or within four standard errors for Monte Carlo. Keep model failures including discontinuous angular responses. Seed 77016.

## Search log

~~~text
optical quantum nonclassicality detection detector independent random unitary twirling mode dependent efficiency on off threshold detectors random mode scrambling scalar intensity response
Haar random unitary scrambler mode mismatch detector efficiency Hong Ou Mandel unknown detector randomized beam splitter classical light detector witnesses
multimode optical on off detector detector tomography randomized passive unitary remove mode sensitivity squeezed light detector unspecified response passive mixing
quantum optics "mode scrambling" uniform coupling integrating sphere detector position dependence polarization sensitivity random unitary speckle multimode fiber ergodic
site:arxiv.org passive linear optics twirling U(n) heterodyne Fock shells rotations quantum de Finetti phase space symmetry Leverrier Cerf
site:arxiv.org passive twirling randomized measurement channel quantum optics bosons uniformly mixed Haar unitaries number sectors 2026
site:arxiv.org time shift attack randomizing detector efficiency mismatches mode scrambling polarizations swap spatial mode detectors countermeasure imperfect basis dependence innovation detector randomizer
site:arxiv.org Haar random optical unitary integration passive linear optics twirling states bosons symmetric subspace photon number Schur passive bosonic modes moment 2025
site:arxiv.org finite unitary 2 design optical interferometer randomized measurement twirling indistinguishability bounded moments Clifford group single qubit
site:arxiv.org random optical networks drawing Haar interferometer phases transmittance two modes direct dial Russell
site:arxiv.org linear optics photodetection nonclassicality criterion two multimode coherent mixture single detector monotonicity arbitrary modes efficiency calibration no click click counting on off
site:arxiv.org photonic detector tomography distinguish temporal modes detector arbitrary mode dependent response Hilbert space optical modes characterization click detectors arbitrary measurement
site:arxiv.org twirl nonclassicality of optical fields passive twirling coherent states fixed total modes non Gaussian test detector symmetry invariant photons
~~~
