# 66N · Does complete single-photon calibration fix how many energy steps the link can store?

31 December 2026 UTC · [Source 28b05d6d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/28b05d6dc286c3d3db8f7982581ac46643083e7a) · [Plan](../RESEARCH_PLAN.md)

## Screen

Use [66M](sidepair.md) for a stationary bit link with empty right lead and a ready bit. Compare the bit with a store that can rise by successive **unit shifts**. Keep all field parameters and all matrix elements accessible to a single input photon from the ready state. Ask for late joint charges and transmitted counts, with a two-photon input or a coherent pulse in the same mode. Determine which statements survive temporal overlap of the incident photons.

* [Rosenblum et al., Fig. 1 and discussion of Fig. 2](https://arxiv.org/pdf/1510.04042#page=2), [Nature Photonics](https://doi.org/10.1038/nphoton.2015.227), extract one photon using Raman interaction. [Subtraction and addition by two-level emitters](https://doi.org/10.1103/PhysRevLett.133.103601) is a later comparison. The finite capacity and the general possibility of saturation are prior.
* [Liao and Law, Eq. (12) and the two-photon solution](https://arxiv.org/pdf/1009.3335#page=2), [PRA](https://doi.org/10.1103/PhysRevA.82.053836), have a Kerr interaction invisible to one photon. [Xu and Fan, Eq. (16)](https://arxiv.org/pdf/1610.01727#page=6), [PRA](https://doi.org/10.1103/PhysRevA.95.063809), distinguish connected two-photon scattering from successive processes with multiple ground states. [34R](../RayGeometry/exchange.md) already shows the calibration problem in another geometry. [56I](../OpticalStates/freeclick.md) treats uncalibrated higher-number response.
* [Åberg, Eqs. (1)–(2)](https://arxiv.org/pdf/1304.1060#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.113.150402), implements joint energy-conserving operations with a ladder shift. [Levitov, Lee and Lesovik, quantum galvanometer discussion p. 8](https://arxiv.org/pdf/cond-mat/9607137#page=8) track charge by a spin. These techniques are established. Test the exact identification of right-lead occupancy with deposited charge on this particular link, including its consequences for coincidences. Searches of waveguide, battery and counting work are incomplete. No priority claim.

## Fixed comparison

Extend the hopping by bosonic field creation and annihilation and a unit upward shift of the material register with either one or infinitely many available steps. Keep the [66M settings and pulse](sidepair-protocol.md). Two photons occupy that single normalized input mode, or prepare a coherent state with mean two. Infer all possible count classes and identify limits on uncomputed probabilities. Do not replace an overlapping interaction on the bit by a sequence of unrelated trials. Test an exact sector mapping with an independent finite Hamiltonian on occupations up to three, retaining the full bit or store. Check norm, forbidden occupations, energy and single-photon amplitudes to $10^{-9}$. Include a deliberately different second step. Compare quadrature and a sampled response.

Monitor transmitted photons with a balanced splitter and two equal detectors of efficiency .8. Allow independent Poisson dark rates .02 per detector in a fixed common collection window. Each counter latches until the end and recovers between trials. Use 4,000 independent launches per preparation, seed 66014. Count valid clicks on both as one, all other triggers as zero, retain zero and each single outcome. With additional adverse bias at most .01 reject the one-step upper bound above .07 for either preparation. Account for both decisions.

## Search log

~~~text
site:arxiv.org stimulated Raman extraction single photon from coherent pulse SPRINT scattering one photon sequential saturation photon subtractor failure probabilities Fock states
site:arxiv.org two photons same single photon scattering but different two photon scattering nonlinear cavity waveguide QED cluster decomposition saturable scatterer
site:arxiv.org Josephson junction one photon subtraction multiphoton scattering shift operator E dagger Susskind Glogower perfect number transfer detector
site:arxiv.org infinite ladder weight energy conserving single photon transport lattice adapted hopping battery shift operator two boson scattering
site:arxiv.org waveguide QED spin link photon routing two semi-infinite chains quantum dot photon blockade multiple photon Raman interaction two photons non-Markovian scattering
site:arxiv.org "SPRINT" "Fock" single photon extraction fidelity theory pulse number dependent scattering saturation beyond time separated photons Raman single photon input-output
site:arxiv.org "single-photon" routing two-photon wave packet scattering three level lambda waveguide quantum memory photon subtraction single mode two photon transmission 2026
site:arxiv.org "weight" "translations" energy conserving unitary shift system battery coherent ladder autonomous work storage resource theory
site:arxiv.org quantum battery truncated ladder energy conserving translation operator energy storage repeated collisions coherent charging position raising operator
site:arxiv.org full counting statistics photon transport quantum counter spin galvanometer transfer particle number distribution counting field conjugation hopping quantum detector
site:arxiv.org one photon transport "two-photon" waveguide correlated scattering multiple levels nonlinear exact cluster factorization distinct photon arrival times multiple ground states
site:arxiv.org "cluster decomposition" waveguide QED two photons multiple ground states Fan order scattering matrix three level Lambda
site:arxiv.org "coherent transfer" "weight" shifts translational invariant unitary energy levels systems coherence reservoirs Aberg lifting
site:arxiv.org "photon subtraction" "coherent" SPRINT 2025 2026 scattering photons two-photon ground states low photon flux number probabilities control temporal modes
site:arxiv.org full counting statistics photons 1d transport quantum number conserving hopping counter bosonic counting Lindblad photocount Shapiro
~~~
