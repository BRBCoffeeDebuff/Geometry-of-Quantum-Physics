# 85I · Can ordinary finite reference beams attain the required scaling by local counting alone?

2 January 2027 UTC · [Source 690fd3b6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/690fd3b6e6ffae3438035049a282ae39f4bb0f6e) · [Plan](../RESEARCH_PLAN.md)

## Prior and claim

* [Weak-field photon counting](https://doi.org/10.1103/PhysRevApplied.18.034074), [description around p. 4](https://arxiv.org/pdf/2109.10170#page=4), resolves the one-photon and vacuum events of a signal mixed with an auxiliary coherent beam. [Local path entanglement witnesses](https://doi.org/10.22331/q-2022-03-22-671), [displacement scheme, pp. 2–3](https://arxiv.org/pdf/2104.08216#page=2), and [Pauli measurements on lossy W states](https://doi.org/10.1103/PhysRevA.91.032108) are direct precedents. [Recent single-rail work](https://arxiv.org/abs/2603.16795) uses extra ancillas to improve the measurement success probability. Also see the [85H search](occupiedrefs-protocol.md) on number symmetry and reference size. Selected manuscripts, abstracts and later citations only. No priority claim.
* Try the simplest three outcomes at each site after a balanced splitter with a coherent reference, positive for a single photon at the first output, negative for one at the second, zero otherwise. Keep every trial. Compare an equal wave with a random path under the [same thermal channel](warmfront.md). No idler. Arms independent except for the source and the relative reference phases, identical efficiencies included in effective return and reference powers. Optimize the decision on the full vector of reported symbols. Does a product of coherent references split from a finite supply match the necessary resource order even as the background falls with array size? Test the scale of one plus the expected number of thermal photons. Contrast is a probability difference. Distinguish this from pulse against blank and any Bell test.

## Checks

Fix transmission .6. Compare fixed mean background .25, zero background, one total thermal photon, and a brighter held-out mean 1.3. Mean reference budget ranges from one shared photon to one per site. Check direct product measurement contractions of a signal matrix against the proposed reduced law on all strings through four sites. Use deterministic tolerances $10^{-9}$. Include independent reference phase randomization, no reference, a common change of phase and a receiver that discards the distinction between zero and a random sign. Compare a separate binomial computation, asymptotic values and independent draws at selected sizes within six marginal errors. State one controlled experimental comparison.

## Search log

~~~text
site:arxiv.org W state single photon path entanglement detection local beamsplitter vacuum one photon ancilla local measurement assign outcomes Pauli X displacement multipartite witnesses
site:arxiv.org path entanglement distributed W states "Dicke" single photon reference frames superselection local Bell ancilla shared beam splitters
site:arxiv.org "local" "single photon" beam splitters single shared particle reference superselection Hardy weak local oscillator Pauli x measurement vacuum phase parity measurement
site:arxiv.org "Dicke" "reference" telescopes superselection multiple baselines W states local ancilla quantum imaging ancilla photons scarcity
site:arxiv.org single rail qubit X basis measurement shared local oscillator single photon ancilla vacuum superposition balanced beam splitter projection qubit photon number
site:arxiv.org W state X basis correlations Mermin single photon nonlocality projection total probability Dicke measurement transverse spin distribution
multi-party W state rotated X measurement probability distribution single excitation binomial sum square W parity signs entanglement detection all qubits identical Pauli
site:arxiv.org "W state" "local" optical displacement measurements entanglement witness photon counting statistical detection W state Dicke phase shifter homodyne reference noise
site:arxiv.org balanced homodyne weak local oscillator number resolving detection event single photons dual rail local phase superposition photon vacuum coherent strong reference finite cost
site:arxiv.org reference frame “weak field” unbalanced photon W-state intensity difference photon counters Dicke vacuum single photon tomography multipartite entanglement
"single-photon" multiple path W state weak local oscillator "one photon" postselection detection joint distribution optical coherent states superselection relative phase distributed
"single-photon path" weak coherent reference beam scalable multiport distributed intensity interference noise background threshold photon number measurement local single particle reference
"distributed" thermal occupancy total background photons scaling phase references local measurement passive interferometry shared coherent state cost multimode visibility number resolving
"telescope" photon per mode thermal flux resource tradeoff "ancilla" quantum interferometry multiple receivers single photons local oscillators scaling cost
site:arxiv.org "single photon" "weak local oscillators" correlation total number measurement interference two modes entangled photon detection homodyne weak field Hardy Banaszek
site:arxiv.org "intensity" single photon weak field homodyne correlation measurements thermal detectors heralded absolute single photon spatial many channel coherent reference
~~~
