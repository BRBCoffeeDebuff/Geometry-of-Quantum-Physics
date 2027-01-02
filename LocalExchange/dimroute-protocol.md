# 90E · Can the two paths supply the comparison without a polarization label?

2 January 2027 UTC · [Source a55865ee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a55865eed6168e903e219c91a01b20943004ced8) · [Plan](../RESEARCH_PLAN.md)

## Target and previous work

[90D](taggedcontrol.md) used an orthogonal polarization label that a counter could see. Try to replace the polarization change by a dim **identity transformation on the two paths** through a programmable mixer. Keep the same randomly selected full settings $\theta_j=j\pi/m$, $j=0,\ldots,m-1$. Require that at least one of them dominates the two dim port powers component by component. Allow arbitrary input imbalance, partial coherence and the joint monotone response of 90D. Find the sharp transmission for this list of angles with this assignment of ports. No optimization over other apparatus is assumed.

* [Matthews, Politi, Stefanov and O'Brien, Fig. 5 and Eqs. (9)–(11)](https://arxiv.org/pdf/0911.1257#page=4) already demonstrate tunable two-photon interference using a reconfigurable Mach–Zehnder coupler. [Guanzon, Lund and Ralph, manuscript §II](https://arxiv.org/pdf/2006.13678#page=2) discuss related tunable optical networks. Direct routing and the balanced dip are standard quantum optics.
* [90C](quarterflags-protocol.md) and [90D](taggedcontrol-protocol.md) record the closest phase, classical threshold, bounded score and attenuation comparisons. Same distinction from intensity correlations, one-input multiplexing and independent Poisson detection. The extra question is whether path geometry controls the same two-port inequality without assuming equal **input** energies or rotating the polarization. Checked public texts and related indexed work, including the searches below. No priority claim.

## Fixed comparisons

Use the unit ball of two-path coherence and imbalance. Candidate ceiling $\cos^2(\pi/(2m))/2$. Try equal and unequal input powers separately. Check the proposed endpoint and slightly brighter controls at $m=2,3,4,6,8$ and held-out $m=13$ by explicit fields, refining the imbalance grid. Try an extra sign setting in a diagnostic only. Check detector responses depending on two separately resolved temporal bins as a failure of the gated-energy assumption. Compare quantum amplitudes under a variable two-port unitary with an independent split probability. Tolerance $10^{-9}$ for exact comparisons.

Use 4 full phases plus one direct gate with common transmission 0.40, per-phase errors at most 0.01 radians and each setting's extra power error bounded by 0.005 times half the unattenuated total. Use the [90D](taggedcontrol.md) trigger, detector and conditional bias assumptions, independent uniform choices and 2,000 trials. Only the bypass is primary here. For joint use with the tagged experiment allocate 0.005 error to each by requiring evidence 200. Include a one-percent vacuum and one-percent extra photon stress test separately, imperfect splitter and imperfect overlap. Keep the 90D stand-alone result separate. Seed 90005. Test 20,000 simulated sequences against exact fixed-end power. No physical tests.

## Search log

~~~text
"Hong-Ou-Mandel" tunable beam splitter bypass attenuation classical visibility reconfigurable directional coupler reflectivity one photon each input distinguishable control classical bounds on off detectors coincidence
"Hong-Ou-Mandel" "bypass" tunable beam splitter coincidence distinguishability test correlated classical threshold interferometer switching balanced unbalanced attenuated direct path intensity witness
site:arxiv.org reconfigurable Hong Ou Mandel two-photon interference varying reflectivity suppression coincidences variable beam splitter classical bound phase cycle optical attenuation 2026
classical light coincidence inequality beam splitter transmission reflectivity direct path dim bypass arbitrary monotone detectors power classical light phase interference simultaneous threshold dark measurement HOM optical settings spin one contextuality qutrit coherence
site:arxiv.org Hong Ou Mandel spin one KCBS quantum contextuality classical model two photons path measurement projectors optical interferometer spin 1 three bases postselection
site:arxiv.org quantum optical nonclassicality criteria variable splitter phase settings two input classical field two click threshold detectors loss click counting nonclassicality phase shifter 2026
tunable coupler Hong Ou Mandel phase randomized classical pulses witness variable reflectivity anticorrelation two input classical waves bound detector monotonicity programmable beam splitter
two photon state |1,1> SU(2) interference classical intensity correlation quantum nonclassicality spin 1 Hong Ou Mandel dark events optical coincidence variable beamsplitter
"tunable beam splitter" "Hong-Ou-Mandel" integrated photonic reconfigurable quantum circuit reflectivity visibility Mach-Zehnder interference photons experimental site:arxiv.org
"Hong-Ou-Mandel" "variable beam splitter" reflectivity visibility integrated photon reconfigurable coupler classical limit phase shifter integrated optics site:nature.com OR site:arxiv.org
site:arxiv.org silicon tunable beam splitter two photon quantum interference reflectivity Hong Ou Mandel photon pairs coincidence transmission probability r minus t squared imbalance directional coupler discrete unitary
site:arxiv.org quantum optical two photon SU2 interferometer geometric sphere spin one coincidence P11 Hong Ou Mandel direction formula balanced path projection classical Bloch sphere
~~~
