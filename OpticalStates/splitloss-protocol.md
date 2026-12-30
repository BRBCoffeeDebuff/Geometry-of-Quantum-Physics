# 46I · Does the light fix the energy gained by a particular meter?

30 December 2026 UTC · [Source 7081329](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/708132988fd898eac3a81ed563d5fa9106cb18f8) · [Plan](../RESEARCH_PLAN.md)

## Starting record and comparison

[37E](steps-proof.md) certifies a reported energy law. [38L](payment-proof.md) holds the bare readout fixed while changing the outgoing light. [39V](remains-proof.md) shows that a pointer signal can coexist with substantial outgoing energy. [46H](eightphases.md) recognizes a one-excitation input under quantum assumptions. The remaining question is stricter. Hold the **entire optical instrument including its reported bit** fixed for every preparation and reference. Demand exact energy conservation from an initially empty apparatus. Can the distribution of energy inside a named part still change? Resolve the total and the part separately.

## Prior work checked before the calculation

* [Janzing, Theorems 1 and 2](https://arxiv.org/pdf/quant-ph/0407144#page=13) ([J. Math. Phys.](https://doi.org/10.1063/1.2142839)) decomposes time-covariant maps into transfers with definite energy difference. Theorem 1 treats finite nondegenerate energies, Theorem 2 gives the unique map-valued measure via Fourier transform. Use the shift blocks of a finite, possibly degenerate model with explicit signs. [Raginsky, Corollary 3.2 and Theorem 3.3](https://arxiv.org/pdf/math-ph/0303056#page=8) ([J. Math. Phys.](https://doi.org/10.1063/1.1615697)) places completely positive refinements of a channel in the environment of its minimal dilation. Credit both results. The question is which refinements can be implemented as literal subsystem energies with a specified balance.
* [Aksak and Turgut, abstract and Thm 1](https://arxiv.org/pdf/1002.0733#page=10) ([J. Phys. A](https://doi.org/10.1088/1751-8113/44/27/275304)) distinguish different heat operators for the same operation and constrain **mean** bath heat. [Conditional work statistics of quantum measurements](https://doi.org/10.22331/q-2019-08-19-175) treats system and apparatus changes together. The one-shot question here uses final commuting records, initially sharp energy and no external work in the interaction interval. Avoid assigning simultaneous values to incompatible input and output observables.
* [Uppu et al., Sec. 2](https://doi.org/10.1364/OE.24.016440) and [Tischler et al., ancillary modes and singular values](https://doi.org/10.1103/PhysRevX.8.021017) treat lossy optical transformations. [General modeling framework, Fig. 1](https://arxiv.org/pdf/1811.08018#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.98.063835)) separates detector degrees of freedom and amplification. [Recent optical calorimetry preprint, pp. 1–2](https://arxiv.org/pdf/2611.17350#page=1) reports thermalization and phonon loss. Those devices motivate separate records. They do not supply the efficiencies or biases in this proposed test.
* Checked related, earlier and subsequent work on heat operators, shifts, optical loss and calorimetry. Some sources available only as excerpts. No claim that channel nonuniqueness, passive dilations or the shift decomposition are new. The aim is an exact operational limit on using a boundary record as a local energy account.

## Frozen checks

1. Use finite energies with a bounded number of optical modes and an initially sharp zero of the unobserved sector. Identify the complete range of charges in a named meter when the remaining sector is free to absorb energy, keeping even the optical reference correlations and bit. Try a lossless counterexample, extra work, broad frequencies and a detector with a restricted spectrum. Compare to a classical splitter and a conventional quantum attenuator at the same transmission. Mark where the unit of action enters.
2. Implement an independent energy-conserving unitary on the optical and material modes, including the total-loss flag. Check all optical input matrix units, including off-diagonals, against number-basis loss Kraus operators. Hold out two and three excitations. Check accessible field, hidden total, local energy and a broken control with a changed transmission. Repeat on a coherent-state truncation with separate cutoff refinement. Require absolute errors below $10^{-10}$ on exact cases. No claim that numerical equality proves universal equivalence.
3. One prospective comparison uses an independently verified single excitation at the interaction plane. Optical transmission .30 ± .02, local share of the lost mode .20 or .80 with absolute uncertainty .02, independent calorimeter response [.90,.95], false response at most .002 and residual absolute bias .015 including preparation and work errors. Measure the probability the local calorimeter reports above half a carrier quantum on **all** launches. Use a single midpoint decision with directional risk at most .01, provided the calibration envelopes separate. No physical measurements assumed.

## Queries

~~~text
1 same quantum channel different heat exchange statistics thermodynamics Stinespring dilation energy conserving heat transfer process tomography nonunique reservoirs
2 partial optical absorption scattering matrix energy absorption decomposition loss multiple baths indistinguishable one photon detection
3 calorimetric single photon detection energy loss thermalization efficiency optical TES photon energy escaped phonons
4 site:arxiv.org quantum calorimeter single photon thermodynamic heat counting emitted photons decoherence energy balance photodetection energy resolved
5 site:arxiv.org Stinespring quantum heat transfer operators same quantum operation heat Landauer energy conservation channel complementary environmental ambiguity
6 site:arxiv.org single photon coherent absorption losses input output model scattering matrix dilations partial absorption optical devices quantum beam splitter unitary
7 site:arxiv.org thermodynamics quantum channels different baths indistinguishable master equations heat currents nonunique Lindblad thermal resources dilation
8 site:arxiv.org scattering matrix partial absorption quantum incoherent loss distribution multiple internal modes calorimetry optical absorption quantum detector dead layer
9 site:arxiv.org quantum energy exchange thermodynamic measurements joint outcome instrument work detector heat energy preserving multiple environments different dilations
10 site:arxiv.org transition edge sensor energy loss efficiency photon calorimeter phonon escape thermalization photon number resolving detector optical calibration
11 site:arxiv.org quantum heat operator nonunique dilation identical channel different heat bath 1002.0733 followup work statistical properties thermodynamic cost
12 site:arxiv.org energy preserving dilations quantum channels complementary energy distribution from covariance Kraus single Bohr frequency thermodynamics
13 site:arxiv.org quantum optical passive lossy n port matrix noise operator unitary dilation loss reservoir absorption Tischler Jeffers input output quantum
14 site:arxiv.org energy loss channels thermalization efficiency optical photon TES tungsten energy lost collection detector single photons phonons Lita
15 site:arxiv.org quantum instrument indirect measurement average energy conservation thermodynamic measurement detector conditional energy change optical photon projective repeatable work
16 site:arxiv.org energy exchange two photon detector layers local absorption optical scattering matrix incomplete channel dilation partial absorption density lossless network
17 site:arxiv.org ordinary CPTP channel does not determine heat distributions multiple environments dilations fixed operation different heat thermal operation heat statistics 2026
18 site:arxiv.org CP map Radon Nikodym theorem minimal Stinespring channels decompositions instruments effect environmental POVM Raginsky
19 site:arxiv.org covariant quantum channel energy conserving dilation time translation Kraus modes residual environments decomposition Janzing energy shift
20 site:arxiv.org energy conserving global unitary first law heat exchanged single reservoir heat flow conditions system channel thermal operations weak measurement calorimetric photons energy balance
21 site:arxiv.org quantum optics arbitrary linear transformation lossy beam splitter dilation ancilla unitary singular value decomposition Tischler 2018
22 site:arxiv.org environment measurement monitoring quantum loss Kraus operator freedom unravellings photon counting displaced output mixing
23 "Decomposition of time-covariant" Janzing Kraus energy exchange covariant instrument heat statistics work shift recovery 2026
24 site:arxiv.org 2026 quantum dilations different heat transfers one process environment compatible total energy conservation channel decomposition heat exchange single operation
25 site:arxiv.org loss channel environment partition spatial loss bound local material absorption parasitic absorption scattering matrices one photon optical quantum photodetector optical loss deficit
26 site:arxiv.org 2611.17350 optical transition edge sensor energy resolving athermal phonon loss subsequent work efficiency thermalization 2026
~~~
