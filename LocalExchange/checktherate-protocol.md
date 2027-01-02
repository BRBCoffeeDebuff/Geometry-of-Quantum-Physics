# 86M · Can ordinary optical data establish the collective speed budget, and is there a simpler count test?

2 January 2027 UTC · [Source e0a1bbb3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e0a1bbb37f35bdb1fb57506349f443c9b4fb5a51) · [Plan](../RESEARCH_PLAN.md)

## Screen and decision

Audit the essential calibration behind [86I](fringecost.md) through [86L](beststop.md). Keep a single incident mode, lossless passive interferometry for the wave calibration, vacuum in auxiliary ports, no external nonclassical references and arbitrary repeated first-order measurements. Test whether the mean field and **all** phase-sensitive mean intensities, including time traces, can certify the occupied many-body frequency bound. Compare with a calibrated split into an energy meter and a threshold detector, then remove unnecessary number resolution.

* [Nunn, Franson & Pittman, Eqs. (1)–(3)](https://arxiv.org/pdf/2112.11990#page=2), [PRA](https://doi.org/10.1103/PhysRevA.105.033702), give the conditional transmitted mean and ratio for zero-photon subtraction. [Sekatski et al., Eq. (8) and Fig. 2](https://arxiv.org/pdf/2112.11370#page=3), [Quantum](https://doi.org/10.22331/q-2022-12-13-875), already bound the probability of a single photon by a linear combination of autocorrelation records. Use the established result when it suffices.
* [34L](../RayGeometry/quiet-proof.md), [73S](splitreceipt.md) and [83X](oneenergymean-protocol.md) already cover conditional power, coincidences in monitored modes and total action. [86I](fringecost.md) has a passive pair counterexample. Keep probability of incident one separate from the fraction of the total mean. Seek a direct comparison for clipped linear sensors and calibrated losses and abandon it if ordinary clicks suffice.
* Search included noiseless attenuation, inverse photon statistics, anticorrelation, hybrid receivers and conditional means. Indexed literature and selected references accessed. No claim of new optics or new detector principles.

## Checks before simulation

Compare one input excitation against a vacuum–multiple mixture with equal mean through passive mixing, including arbitrary delays and phase references at the first-moment level. Try to hide unbounded occupied frequency ranges. For the independent diagnostic, fix one occupied port of a splitter and vacuum at the other. Include loss, independently bounded false events and a deliberately occupied spare input. Compare exact Fock evolution and branching probabilities. Keep gates with neither click. Require $10^{-8}$ for tested identities. Check a finite rejection rule and a rare-bright-tail failure. Decide on proof, simplicity and measurable distinction separately.

## Search log

~~~text
site:arxiv.org "single photon" fraction estimator mean energy conditional no click heralded photon number threshold splitter no-click multiphoton witness antibunching
site:arxiv.org "single-photon" "no-click" nonclassicality witness photon number probabilities threshold detector beam splitter multiphoton bound source
site:arxiv.org energy-weighted single-photon fraction conditional intensity no-click one optical threshold HBT photon moment inequality next to vacuum
site:arxiv.org quantum optics "no-click" "mean photon number" heralded single photon conditional intensity conditional mean nonclassicality witnesses Banaszek
site:arxiv.org "single photon" "coherence" witness first order coherence and vacuum probability photon number conditional intensity two settings threshold
site:arxiv.org single mode photon coherences visibility click no click measurement nonlocality single photon entanglement visibility double excitation concurrence witness Salart
site:arxiv.org second order optical coherence visibility first order distinguishability simultaneous complementary multiphoton probability single photon purity Siegert
site:arxiv.org "single-photon" benchmarking faithful threshold autocorrelation g2 mean photon number Sekatski Chagny 2025 2026
site:arxiv.org "heralded" "single-photon component" lower bound click probabilities arbitrary efficiency average photon number ratio probability
site:arxiv.org "conditional" negative result no count photon beam splitter mean energy vacuum detector conditional interference threshold noiseless attenuation
site:arxiv.org photons number distribution photon fraction "g2" "single photon probability" Grünwald click mean lower bound
site:arxiv.org Hanbury Brown Twiss detectors click statistics mean photon number partial measurements benchmark single photon probability Sekatski 2024
"no-click" "mean" split beam "single photon" conditional intensity conditional photon probability generating function noiseless attenuation derivative
site:arxiv.org "noiseless attenuation" mean photon number dependence transmission derivative Fiurasek attenuation vacuum conditional
site:arxiv.org "mean photon number" "noiseless attenuation" detector efficiency conditional mean input Fock measurements
"heralded" "mean photon number" "vacuum" click conditional beam splitter noiseless attenuation mean intensity transmittance effective gain photon subtraction
site:arxiv.org Hanbury brown twiss "single photon" mean energy detector one analog one on off conditional no click autocorrelation "photon"
site:arxiv.org "hybrid" "on-off" photocounting mean intensity correlations photon statistics analog detector anticorrelation intensity triggered click
site:arxiv.org lower bound single photon fraction g2 mean photon number no cutoff dark count HBT 2026
site:arxiv.org "intensity" "click" conditional intensity nonclassicality Mandel parameter coincidence singles photon anticorrelation wave particle Grangier
~~~
