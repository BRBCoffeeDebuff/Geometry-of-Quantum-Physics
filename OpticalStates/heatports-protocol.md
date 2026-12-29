# 42Q · Which reflected modes would carry measured energy?

29 December 2026 UTC · [Source b43c8da](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b43c8daa18df15a35e9f17882eae82f785797793) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[42P §§3–4](chords-proof.md) gives two free mode spaces if all auxiliary exponential readings enter the reconstruction. Only the first is spanned by separated insertions of the current. Test the inference from this multiplicity to the heat in one directed channel, allowing calibrated contacts and also contacts of unknown rank. The endpoint size in 42P and the action unit in [42M](reflection-proof.md) are different parameters.

* [Bernard and Doyon, J. Phys. A 45, 362001 (2012), Eq. (1)](https://arxiv.org/pdf/1202.0239#page=3) already give the ideal steady heat current with the central charge. [Camassa et al., Theorem 4.7, Eq. (17)](https://arxiv.org/pdf/1109.2064#page=22) give the stress expectation on one current including a possible charge term. Use zero charge and vacuum subtraction. Do not identify a multiplicity of translation modes alone with a particular conformal stress tensor.
* [Meschke, Guichard and Pekola, Nature 444 (2006), Eqs. (2)–(3)](https://arxiv.org/pdf/cond-mat/0605678#page=1), [Partanen et al., Nature Physics 12 (2016), Fig. 3](https://arxiv.org/pdf/1510.03981#page=4) and [Golubev and Pekola, Eq. (2)](https://arxiv.org/pdf/1502.07221#page=1) distinguish the fully matched case from the measured transmission. See also [partial equilibration, §IV](https://arxiv.org/pdf/1809.05488#page=6) for a different physical system. These experiments do not couple to a specified auxiliary contact in 42P.
* [Full statistical mode reconstruction, Eq. (1) and thermal distribution immediately below](https://arxiv.org/pdf/1704.05503#page=2) and [microwave photon correlations, Fig. 3](https://arxiv.org/pdf/2407.05147#page=12) cover mode statistics and experimental losses. Treat inferring effective mode counts from thermal bunching or silence as established. [33A](../ActionScale/edge-proof.md) already identifies an independent energy calibration issue.
* Read open texts and searched earlier and later work on chiral thermal transport, subnet observables, heat counting and measured modes. Incomplete coverage, especially for monographs. The issue specific to this project is what an instrument could infer about the doubled reconstruction, beyond ordinary results for a specified number of fields.

## Frozen comparison

1. Keep the two candidate spaces and translation action from 42P. Prove or break operational distinguishability with controls restricted to the current, even with correlations and adaptive readouts. Compare one and two fully contacted bosonic channels. Give the ordinary thermal result in physical units, a contact that hides the difference at every temperature and the effect of nonzero transmission to an extra independent input. Distinguish additional math, additional transported energy and measured power.
2. Check Bose integrals by mode summation on a ring and direct quadrature. Use hot 100 mK, reference 50 mK, fixed dimensionful constants and multiple bandwidths including a held-out 30 GHz cutoff. Seek 0.1% relative accuracy with refined spacing. Test an independent thermal input against a passive split of a single one. A split must conserve photon number.
3. A single frequency packet at 5 GHz is populated with thermal mean occupation two. Compare two independent thermal inputs each half transmitted to separate collected modes against one transmitted completely. Loss ports are in vacuum. Use efficiency .8, independent dark probability .001 per total gate, full recovery and total probability bias .005 per hypothesis. Keep every synchronized trigger, use no-click at the midpoint and one-sided error .01. Run seed 4212 and flag beyond four estimated standard errors. Compare analytic probabilities, photon thinning and a classical fluctuating amplitude driving ordinary Poisson counts. Include common-mode correlations and deliberate missed input. This is a mode-access diagnostic.

## Queries

~~~text
1 site:arxiv.org universal energy current chiral conformal theory Bernard Doyon steady state factor pi c thermal conductance full counting statistics
1 site:arxiv.org energy current chiral conformal nets Bischoff Longo thermal equilibrium blackbody chiral energy density stress tensor U(1) current net
2 site:arxiv.org heat transport dark modes thermal conductance quantum single mode microwave photon heat conduction transmission line thermal conductance quantum Meschke Pekola Partanen Ronzani
2 site:arxiv.org single microwave thermal conductance quantum photon experiment one dimensional channel 2026 thermal photon transport universal
3 site:arxiv.org non-equilibrated edge modes central charge thermal transport neutral mode heat quantum Hall apparent thermal conductance incomplete thermalization hidden modes thermalization
3 site:arxiv.org boson dark mode unresolved mode thermal transmission transmission eigenvalues heat transport bosonic channels fluctuating transfer full counting statistics
4 site:arxiv.org heat transfer statistics two resistors photonic heat fluctuation full counting statistics Golubev Pekola thermal mode number boson channels transmission noise thermal conductance
4 site:arxiv.org bosonic heat current noise shot noise transmission eigenvalues full counting ballistic one dimensional thermal channel distinguish channels
5 site:arxiv.org chiral currents net index coset subnet split stress energy tensor Hamiltonian inclusion U(1) conformal net current Sugawara translations inner generator Koe ster
5 site:arxiv.org thermal states conformal nets chiral current net unique temperature equilibrium stress-energy expectation geometric thermal state
6 site:arxiv.org OS reconstruction extra sector Hilbert space additional fields reconstructibility contact terms thermodynamic states chiral conformal net path space field time zero reconstruction gaussian
6 site:arxiv.org cocycles thermodynamic full counting statistics invisible observables free boson replica hidden sector heat channel capacity operational indistinguishability subsystem spectator
7 site:arxiv.org long distance quantum limited heat conduction photons resonator 1 meter Partanen quantum heat conductance transmission coefficient
7 site:arxiv.org photon thermal conductance experiment quantum limit thermal photon 2025 bolometer photon counting microwave shot noise super Poisson measurements
8 site:arxiv.org 'Thermal states in conformal QFT' U(1) current KMS expectation heat bath chiral Camassa Longo Tanimoto T
8 site:arxiv.org general Conformal nets thermal transport steady state central charge thermal chiral QFT Longo energy flux theorem
9 site:arxiv.org photon noise number of modes thermal radiation second-order coherence coincidence determining effective Schmidt number unequal thermal intensities g2 thermal light beams bosons
9 site:arxiv.org thermal modes tomography from joint photon number correlations distinguish independent multimode thermal radiation Mandel photons counting losses
10 site:arxiv.org "mode structure" Christ Eckstein probing multimode squeezing correlation multimode thermal Schmidt number g(2) loss count weights
10 site:arxiv.org reconstruct number modes photon number distribution thermal states multimode quantum optics photon statistics image mode tomography
11 site:arxiv.org boson channels heat full counting statistics cumulant thermal partition noise multiple phonons heat current Landauer general scattering matrix transmission eigenvalues Saito Dhar
11 site:arxiv.org quantized thermal conductance finite fully transmitting versus partial modes photon subspace many channels degeneracy Landauer limits
~~~
