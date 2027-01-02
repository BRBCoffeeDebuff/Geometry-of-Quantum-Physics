# 60P · How much of a pair phase can two yes/no counters see?

31 December 2026 UTC · [Source 4468397c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4468397c76709919372893b78f5a10abd37e5303) · [Plan](../RESEARCH_PLAN.md)

## Claim

[60O](idler.md) leaves two preparations with identical original number records. Keep its two signal and two reference modes but measure one normalized superposition on each side with one on/off counter per laboratory. Compare coherent equal-brightness pair creation and its complete occupation dephasing. No shared absolute optical phase. Allow a calibrated **relative** phase between the pair amplitudes and the two local analyzers. Optimize one-trial total variation over those two analyzed directions. Account for every pair order, asymmetric efficiency and independent dark events.

## Literature and difference

- [Bartlett, Rudolph and Spekkens, p. 17, activation and two copies](https://arxiv.org/pdf/quant-ph/0610030#page=17), [RMP 79, 555](https://doi.org/10.1103/RevModPhys.79.555), and [Vaccaro, Anselmi and Wiseman](https://doi.org/10.1142/S0219749903000346) explain the accessible resource under a phase restriction. [Note 08](../PhaseReference/README.md) addresses the complementary issue of comparing local phase conventions.
- [Kanseri et al., Eqs. 2–3](https://arxiv.org/pdf/1301.4471#page=2), [PRA 87, 032110](https://doi.org/10.1103/PhysRevA.87.032110), experimentally test conjugate polarization correlations on bright squeezed vacuum. [Stobińska et al.](https://doi.org/10.1103/PhysRevA.86.022323) use Stokes witnesses. [Zhu and Hayashi, conjugate bases](https://arxiv.org/pdf/1901.09772#page=5), [PRA 99, 052346](https://doi.org/10.1103/PhysRevA.99.052346), treat maximally entangled state verification.
- [Takesue and Shimizu](https://doi.org/10.1016/j.optcom.2009.10.008) calculate interference with threshold detectors. [Takeoka, Jin and Sasaki, Eqs. 38–44](https://arxiv.org/pdf/1410.3627#page=8), [NJP 17, 043030](https://doi.org/10.1088/1367-2630/17/4/043030), treat the two analyzers and all-pair effects via Gaussian probabilities. These measurements and the fringe mechanism are established. Here optimize the distance to the **occupation-dephased** alternative with the same source statistics, only the specified measurement class and known alignment. Limited indexed search, no priority inference.

## Design

Use $\mu=0.08$ per mode, efficiencies 0.80 and 0.75 and dark probability 0.0001 each per pulse. Require agreement of the complete joint table with a direct fixed-total Fock expansion within $10^{-9}$ after tail control. Vary angle mesh, phase integration and photon cutoff separately. Keep a brighter asymmetric case, random absolute phases, unresolved relative phase, unrotated and zero-efficiency controls. Reject any greater predicted distance over $10^{-9}$ from the independent search. Specify a held-out comparison on 100,000 pump trials. No inference of entanglement from rejecting a single alternative.

## Search log

~~~text
site:arxiv.org two copies two mode squeezed vacuum no shared phase reference local total number superselection entanglement relative phase beamsplitters twin beams Wiseman Vaccaro Bartlett
site:arxiv.org entanglement under superselection rules two copy entanglement witness Bell inequality beam splitters local number measurements reference frame single particle Wiseman activation
site:arxiv.org entanglement measurements bright squeezed vacuum polarization entangled pairs four modes macroscopic Bell states Stokes witnesses two squeezed vacua
site:arxiv.org two two-mode squeezers joint thermal correlations relative pump phase polarization entanglement double pair click statistics experiment pulsed type II parametric down conversion entanglement witness
site:arxiv.org no reference frame phase randomized two mode squeezed vacuum entanglement accessible superselection multiple copies photons distillable
site:arxiv.org optimizing discrimination maximally entangled state dephased state mutually unbiased measurement random phase entangled mixed states equality probabilities fixed photon number SU(2) analyzer
site:arxiv.org twin beams photon number difference distribution joint probability equality correlated thermal modes phase randomized interference entangled pairs Legendre polynomial loss
site:arxiv.org bright squeezed vacuum joint generating photon statistics macroscopic Bell state photon number difference equal counts distribution asymmetric losses Legendre function
site:arxiv.org two copies squeezed vacuum relative phases probability equal counts detector loss two mode Gaussian states generating function photon statistics bivariate geometric law
site:arxiv.org two-mode squeezed thermal photon number difference distribution Fourier transform generator correlated modes phase stochastic covariance photon counts entanglement thermal attenuation
site:arxiv.org macroscopic singlet rates same photon number Bell inequalities perfect correlations analyzer settings many photon bright squeezed vacuum equal counts
site:arxiv.org visibility polarization entangled PDC photons multi pair threshold detectors coincidence visibility formula bright squeezed vacuum singles no click channel Takesue Shimizu
site:arxiv.org joint vacuum probability on off detector bipartite squeezed state two polarization mode lossy squeezing phase Banaszek Gaussian chromatic quantum optics
site:arxiv.org Bell two threshold detectors multiphoton visibility exact coincidence rates polarization two mode squeezed vacuum efficiencies Takeoka Jin Sasaki phase scan
site:arxiv.org two-pair phase randomized squeezed state visibility separable comparison multiphoton polarization coincidence formula dephased mixed state reference phase optimum discrimination
~~~
