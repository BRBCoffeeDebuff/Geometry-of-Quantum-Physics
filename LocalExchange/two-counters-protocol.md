# 60V · Can one on/off counter per lab certify a Bell component before loss?

31 December 2026 UTC · [Source 067faa32](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/067faa32f38551f24799e518d5b8b710618128e5) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Return to [60P](paired.md) with one counter on one selected port per lab. Choose uniformly from three complementary bases. For each basis measure both choices of output in separate trials with unchanged efficiency. Average the two corresponding coincidence probabilities, summed within each basis, using the conjugate Bell convention. Call this average of sums $A$. Let $B$ use the opposite choices. Seek the smallest penalty $c$ for which $A-cB$ bounds the joint one-pair Bell weight times the two efficiencies, over arbitrary two-mode optical inputs per side. Test whether that penalty changes with attenuation. No division by the total coincidences.

## Screen

- [Moroder et al., Eq. 8 and note 56 on p. 12](https://arxiv.org/pdf/0909.4212#page=12) explicitly discuss switching a single counter and warn that summing both clicks fails to measure overall activity. [Skwara et al., Eqs. 3–8](https://arxiv.org/pdf/quant-ph/0608058#page=2), [PRA 76, 012312](https://doi.org/10.1103/PhysRevA.76.012312) study the lost-event loophole. [Zhang and Lütkenhaus, Eq. 6 and the sector bounds around Eq. 12](https://arxiv.org/pdf/1609.03911#page=4), [PRA 95, 042319](https://doi.org/10.1103/PhysRevA.95.042319) explicitly address efficiency mismatch and observed double clicks.
- [Takesue and Shimizu, Eqs. 38–41](https://arxiv.org/pdf/0907.4535#page=11) and [Takeoka et al., Eqs. 38–44](https://arxiv.org/pdf/1410.3627#page=8) predict source-specific interference. [60P](paired-protocol.md) gives publication links. Here use their kind of source as a benchmark only.
- [Ye, Dec 2026 preprint, Eqs. 1–7](https://arxiv.org/pdf/2612.26548#page=1) tests when a two-photon extremum bounds accepted multiphoton fractions for passive receivers with background, building on [Sekatski et al., Appendix D](https://arxiv.org/pdf/2112.11370), [Quantum 6, 875](https://doi.org/10.22331/q-2022-12-13-875). Those are grouped-output events within one receiver. This question uses coincidences from different analyzer choices on a bipartite input, targets a Bell projector and makes no assumption that emissions occur in matched pairs. Limited indexed full-text and title searches, no priority inference.

## Before computing

Compare exact sector operators from lossy click probabilities to the proposed inequality through seven photons per lab, including extreme unequal efficiencies, vacuum, dark counts, equality and a deliberately incorrect ideal correction. Require excess below $10^{-9}$. Check the all-order benchmark independently by summing number probabilities with tail control. Primary is the 60P weak case, brighter unequal-efficiency case held out. Plan one predeclared test on 200,000 pumps, accounting for calibration and missing data.

## Search log

~~~text
site:arxiv.org entanglement witness single threshold detector per party single photon polarization measurements bright squeezed vacuum single detector measure 4 settings coincidences three complementary bases bound fidelity
site:arxiv.org "single threshold detector" squashing polarization entanglement witnesses expected values random double click coincidence detection loopholes realistic measurement devices Moroder reference 56
site:arxiv.org "single detector" photon entanglement witness Bell fidelity bound without fair sampling coincidence probabilities one detector per laboratory multi-pair polarization
site:arxiv.org bright squeezed vacuum entanglement threshold detectors PDC violation three complementary bases lossy two detector photon polarization visibility accidental multi pair coincidences
site:arxiv.org photon pair entanglement quantitative measurement multipair Bell state fidelity threshold correlation triple bases visibility threshold higher orders polarization lower bound entangled sources
site:arxiv.org one detector on off per side tomography of polarization entanglement without postselection detection loophole counter events witnesses calibration fidelity threshold 2025 2026
"single detector" "polarization" entanglement measure multiphoton one detector squashing map visibility bound Bell fidelity overlap multi-clicks count ratio photon pair loss efficiency no fair sampling
"threshold detectors" photon pair "fidelity" "multi-pair" visibility estimator higher-order sources exact bound visibility tomography Bell state 2025 2026
optical polarization multiphoton purity certifying single photon contribution complementary basis threshold detectors double click ratio lower bound optical squashing maps two photon decoy estimate multipair Bell fidelity formula
"When Do Two Photons Suffice to Bound Multiphoton Contamination" pair correlations threshold detectors coincidence photons 2612.26548 "Ye"
site:arxiv.org Sekatski Oudot Caspar Thew single photon detector Hanbury Brown Twiss two photons bound multiple photons Eq
site:arxiv.org Zhang Lutkenhaus entanglement verification efficiency mismatch double click polarization threshold detectors constraints multiple photons low sector
~~~
