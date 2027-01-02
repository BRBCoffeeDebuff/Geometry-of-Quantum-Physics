# 73N · Do local phase readings constrain the best route record outside all the ports?

1 January 2027 UTC · [Source 8fdc9779](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8fdc977961c61343ec68df4bf9823bce0b8b741c) · [Plan](../RESEARCH_PLAN.md)

## Small claim and originality

Assume a pure dilation with one common empty tag, an exclusive one-excitation output across ports on input one, and independent repetitions in the signed exchange test of [73M](signswap.md). Fix the occupation probabilities and every port's signed exchange mean. Seek the sharp possible range of the best guess of the route by one observer of the whole external tag. Allow arbitrary internal port modes and mixed conditional tags. Also ask how much interference between a given pair is guaranteed after matching the modes. No constraint on the tag dimension.

* [Van Himbeeck et al., Eqs. (15), (24–25)](https://arxiv.org/pdf/1612.06828#page=13), [Quantum](https://doi.org/10.22331/q-2017-11-18-33), already give the two-state overlap construction for two different energy constraints above a common nondegenerate ground state. Combine with the Helstrom binary rule. Treat that bound and the geometry of the two angles as prior.
* [Pauwels, Pironio and Tavakoli, Eq. (7), p. 5](https://arxiv.org/pdf/2405.07231#page=5), [Quantum](https://doi.org/10.22331/q-2025-02-18-1637), give the tight many-message upper bound for **uniform** probabilities under a **common lower limit** on vacuum weight. Followed the overlap argument in Eq. (6) and backward to the vacuum assumption, and searched later work including [Roch i Carceller, abstract](https://doi.org/10.1088/1367-2630/ae4647), New J. Phys. (2026), on distributed discrimination and entanglement certification.
* [Bagan et al., Theorem 2, Eqs. (13–17)](https://arxiv.org/pdf/1708.03968#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.120.050402), compare guessing a global phase with path knowledge. Compare [69B](routeguess.md). Here local probes reference the empty preparation, even when the route waveforms cannot be brought together. [Abbott et al., p. 9](https://arxiv.org/pdf/1810.09826#page=9), [Quantum](https://doi.org/10.22331/q-2020-09-24-333), explain implementation-dependent information in coherent control. For the separate interference question use standard purification overlap [Uhlmann](https://doi.org/10.1016/0034-4877(76)90060-4). Compare quantum erasure with restricted control, [preprint, Eq. (17)](https://arxiv.org/pdf/1410.2313#page=5).
* Check what remains for unequal priors, individual measured weights, both endpoints and a shared-phase failure. Some sources and citation trails accessible as indexed excerpts or abstracts only. No claim of priority.

## Register before calculation

Use route weights .70 and .30 with each squared empty-tag overlap .98. Compare identical tags, orthogonal tags and an intentionally reused pair of route-dependent random signs. Hold out three routes .60, .30, .10 with squared overlaps .95, .70, .40. Include uniform priors and overlaps, degenerate weights of the empty tag, zero support by removal, unequal priors, arbitrary rotations and mixed conditional tags. Check sharp constructions using actual guessing effects, a separate upper certificate, binary trace distance, prior Eq. (7), the reduced coherence block and direct reduced signed exchanges. Compare random measurements with the claimed ceiling. Seed 73014. Absolute numerical tolerance $10^{-8}$. The conventional comparison is discrimination of the conditional environment states of the same isometry. A coherent wave with externally applied phase noise can agree on the signed optical comparison. It has no specified quantum tag reader.

For the primary binary setting, estimate the first route frequency, two signed exchange means and the frequency of correct guesses of a precommitted external reader on separate input-one launches. Do not condition on clicks or successful guesses. Simulate 5,000 and 100,000 independent records per setting including disjoint pairs. Require agreement within five standard errors plus .0001. Two-sided Hoeffding coverage .999 across the four means per run, plus absolute calibration allowances .002 probabilities and .004 signed means. The 100,000 setting is primary. Smaller samples, endpoints, general route counts and the broken control are diagnostic. Reject the joint model if a lower confidence bound on observed success beats the binary ceiling even at the most conservative allowed weights. Give a sufficient precision calculation against a shared-sign spoof with perfect guessing. A failed reader cannot by itself refute a lower bound on the *optimal* reader.

## Search log

~~~text
site:arxiv.org path guessing which way distinguishability fidelity mixed states visibility inequality tagged paths unequal weights trace distance Englert quantitative duality multipath coherence
site:arxiv.org distinguishability "common reference" fidelity triangle inequality quantum discriminator two pure states Bures angle known overlaps with third
site:arxiv.org which-path memory interferometer reference arm three path knowledge pairwise fringe visibility lower bound state overlaps geometric inequality
"which-way" "vacuum" path distinguishability reference arms fidelity unobserved detector records simultaneous visibility pure common initial state two alternatives
site:arxiv.org discrimination states average state largest eigenvalue dimension witness guessing probability energy bounded semi-device independent random access coding vacuum occupation overlap
site:arxiv.org semi device independent "vacuum" "guessing probability" energy constraint prepare measure vanhimbeeck two states overlap bound
site:arxiv.org "energy constraint" "guessing probability" binary inputs optical vacuum fidelity overlap biased random number discrimination
site:arxiv.org communication average photon number vacuum overlap maximum detection probability energy constraint two messages quantum reading
"Semi-device-independent framework based on natural physical assumptions" energy bound min overlap arxiv Himbeeck probabilities states formula max average
"energy bounded" "guessing probability" "Van Himbeeck" quantum communication multi inputs assumptions average overlap energy prepare measure prediction binary distributions success
"energy constraint" "minimum overlap" Van Himbeeck states quantum vacuum natural assumption probabilities guessing dimension
"energy constraint" "state discrimination" arbitrary quantum states semi device independent energy bounded given ground state overlap probability guessing optimal encoding few photons states
"average energy" "energy" binary signals vacuum optimizing error probability ideal channel Helstrom minimum overlap Yuen photonics pure state mean photon
"Binary" "energy constraint" optimal squeezed state vacuum quantum communication on off minimum error Fock states Helstrom orthogonal signal
site:arxiv.org statistical distinguishability semidevice independent energy receiver "vacuum" "overlap" optical coherent binary choice symmetric
"mean photon" "Helstrom bound" optimal Fock superposition vacuum encoding single photon optimal communication binary two states energy constraint
site:arxiv.org "energy-restricted" state discrimination energy constraint general pure states theoretical optimal strategy guess probability symmetric
site:arxiv.org "energy" constrained prepare and measure Van Himbeeck biased discrimination nonuniform prior vacuum energy ground state quantum bound many outcomes n states state discrimination
site:arxiv.org average vacuum probability communication energy constraints state discrimination qubit prepare measure semi device independent binary coherent guessing probability
"which-path" reference field coherence markers amplitude "vacuum" Englert local first order interference signed exchange optical single photon discriminability
site:arxiv.org "which-path" discrimination Helstrom path detector mixed fidelity unequal priors Bagan coherence sharp bound marker
site:arxiv.org "transformation matrix" interferometric visibility environment coherent control quantum channels superposition which path information
site:arxiv.org budget noise W state routing unobserved path markers single rail local coherence interference wave particle duality third path reference
site:arxiv.org reference states Gram matrix bound pairwise overlap minimum 3 Hilbert space overlap inequalities pure mixed states angle
"Information capacity of quantum communication under natural physical assumptions" unequal "vacuum" energy upper bound optimal guessing probability unequal messages weighted
"vacuum assumption" "guessing probability" biased messages unequal energy restricted success probability tight quantum Tavernier 2025 discrimination
site:arxiv.org quantum energy constrained prepare measure "non-uniform" vacuum "guessing" weights dimension witness energy restriction results 2026 messages prior
site:arxiv.org optimal discrimination "vacuum" "prior probabilities" energy restrictions communication restricted pure states arbitrary prior ensemble trace guesses energy bounds
site:arxiv.org "energy-restricted state discrimination" entanglement structure optimal success probability average energy unequal
site:arxiv.org "energy" "state discrimination" "prepare-and-measure" maximal success probability arbitrary quantum energy constraints pure phase common state reference
quantum guessing probability arbitrary prior amplitudes energy constraint fixed vacuum overlap tight state discrimination multiple known states max probability cost SDI
site:arxiv.org path information maximum guessing arbitrary priors "min-error" coherence common vector multiple path state discrimination duality visibility bound
"Information capacity of quantum communication" "vacuum" generalisation 2026 arbitrary energy vacuum constraints Tavakoli hypothesis testing
"Entanglement structure certification based on energy-restricted state discrimination" arbitrary energy restriction inputs equality authors PDF
"semi-device-independent" "natural physical" optimal transmission unequal probabilities "vacuum" energy consumption classical quantum preparation discrimination arxiv 2026
optimal encoding quantum messages under individual energy constraints vacuum pure state overlap "Tavakoli" arxiv biased probability
"Energy-constrained" quantum channel "state discrimination" non-uniform messages distinct individual costs average state vacuum weight non equally likely encoding physical constraints guessing games
which path information trace norm off diagonal block Uhlmann theorem fidelity optimal interferometric visibility quantum eraser pure states arxiv
site:arxiv.org "Uhlmann" interference visibility optimizing local unitaries environment fidelity interference between states pure quantum coherence Englert
site:arxiv.org Bures angle cosine triangle inequality fidelity Fuchs Caves measurement probability formula quantum fidelity classical relation
~~~
