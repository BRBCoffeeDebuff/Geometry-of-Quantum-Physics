# 28I · Can three pulses hide a phase from every pair?

28 December 2026 UTC · [Source 5604bd9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5604bd9d304f8f6eff873ad097a50819e1c03bef) · [Mathematical example to test](boundary-proof.md) · [Fixed analyzer](robust-proof.md)

**Small claim to try to break.** Three successive excited sources, each used once, interact resonantly with two equally coupled receiver modes initially in vacuum. Keep the three outgoing source-column registers. Trace the receiver. Can changing only the coherence of the last register leave every pair density matrix and every transfer-string probability exactly unchanged while changing a positive 28G score into an explicitly biseparable state? No measurements of the receiver, selection on counts, or initial entanglement. A local phase plate or randomized sign on the third output is allowed as a readout control. Distinguish a pair of preparations in this apparatus from a literal synthesis of the two vectors of 28H.

## Prior work

* [Shi, Chen, Chiribella and Zhao](https://doi.org/10.1103/PhysRevLett.134.050201), PRL 2025, [Examples, pp. 2–3](https://arxiv.org/abs/2401.03367), directly explain why **all** proper marginals of GHZ admit a separable partner. [Chen, Shi and Zhao](https://arxiv.org/abs/2412.00795), open manuscript, Eq. (2) and Definition 1, formalize what the compatible states must exclude. The pure GHZ coherence connects different totals. Here the receiver trace destroys precisely such a coherence. The output is mixed and all surviving phase information has to lie within each total.
* [Qiu et al.](https://arxiv.org/abs/2608.24061), preprint 2026, Proposition 18 and Theorem 19, give rank constraints for determining a state from marginals. See the [preceding screen](boundary-protocol.md) for earlier pure W and mixed marginal results. Ambiguity by itself need not change an entanglement conclusion, or be attainable with this Hamiltonian.
* [Menssen et al.](https://doi.org/10.1103/PhysRevLett.118.153603), PRL 2017, [Eqs. (1)–(4)](https://arxiv.org/abs/1609.09804), show how identical pair distinguishabilities can miss a triad phase. [Faleo et al.](https://doi.org/10.1126/sciadv.adp9030), Science Advances, [abstract](https://inspirehep.net/literature/2710648), suppress lower interference orders and demonstrate four-photon collective interference. The preprint PDF was unavailable through this search. Lower-order invisibility is established physics. The comparison here includes arbitrary pair measurements with access to internal labels.
* [Ghosh, Majumdar and Nayak](https://doi.org/10.1142/S0219749907002840), IJQI 2007, [Eqs. (9)–(13)](https://arxiv.org/abs/quant-ph/0603039), give the two-atom single-mode amplitudes. [Fan et al.](https://doi.org/10.1103/PhysRevA.66.024307), PRA 2002, [Eqs. (13)–(15)](https://arxiv.org/abs/quant-ph/0112094), give the bosonic isometry. [Four-party GHZ and W engineering](https://arxiv.org/abs/0802.1906), manuscript pp. 1–2, considers a bimodal resonator, chains of Rydberg atoms and engineered gates. We hold the same two couplings through each launch and vary three scalar pulse areas.
* Checked the cited examples, earlier micromaser and marginal papers, and subsequent work on detection length, interference and repeated interactions. The question left is an explicit preparation and readout under these controls. Searches are incomplete and establish no priority.

## Decision before calculation

* Conventional prediction from direct quantum evolution of source, column and oscillator. Check independently by real trigonometric histories and an interval proof. A classical lottery of exclusive transfer histories produces a diagonal occupation state. In the trusted analyzer it cannot violate the biseparable ceiling. Classical coherent optics with a global mode for each path can simulate the calculation. There is no unrestricted classical bound here.
* Seek destructive cancellation between the one- and two-transfer sectors for the last two pair fringes. Search real positive pulse areas up to two full cycles first, simple second areas in multiples of π/32, expand to four cycles only if needed. Prefer a short design with coherent score above .05. Keep all roots located and specify the search grid. One counterexample suffices. Require an analytic existence proof plus full-state trace distance below $10^{-9}$ on **each** pair and the same bound on count discrepancies. A near-zero numerical residual alone fails. Also test whether all pulses in the first lobe could work.
* Hold out phase scan, random last sign, a link imbalance, area errors, the original 28G setting and a run with recorded times. Compare to original pulses with no extra interaction. Include temperature or nonvacuum input if useful. Report precision needed for hiding and for detection separately.
* Only the frozen 28G joint score at one nominal setting is confirmatory in a prospective test. Independent groups, size .01, target power .95, independently calibrated registration .92, independent sign flip .02, residual mean bias at most .010, including control leakage. Keep all trials. A positive result excludes biseparable models of these registers under the stated calibration. Establishing approximate equality of all measured pair states would require separate uncertainty bounds. No lab results.

## Search log

~~~text
m4136  three qubit states with "identical" "two-body marginals" biseparable and genuinely entangled example mixed W anti-W states local dephasing indistinguishable
m4137  "same two-body marginals" genuine entanglement fully separable mixture three qubits example dephased states rank four marginals GHZ
m4138  "entanglement detection length" two-body correlations insufficient genuinely entangled states local flip W mixed rank-three states number conserving marginals
m4139  "no correlation" entanglement particles vanishing correlations bipartite marginals same separable state W anti-W genuine entanglement phase GHZ
m4140  "hidden" "two-body marginals" biseparable genuine multipartite entanglement states identical energy conserving phase mixture quantum marginal problem lengths
m4141  "same marginals" all pairs "biseparable" tripartite qubit state entanglement detection length lower bound three body witness GME
m4142  genuine multipartite entanglement "three-body" exchange energy preserving superselection states dephasing W anti-W witnesses no two-body coherence
m4143  qubits indistinguishable by marginals number conservation local phase shift GHZ phase invisible induced tripartite qubit states no pair correlations
m4144  "successive" "micromaser" entangled three atoms "phase" three time interactions measurements hidden entanglement Jaynes-Cummings
m4145  sequential emission "three" excited atoms cavity Jaynes Cummings entangled prepared W GHZ triple pulse micromaser field photon number noninteracting
m4146  "tripartite" "two-body" marginal indistinguishable system local Hamiltonian sequential quantum circuit cavity QED coherent phase complete pair marginal witness
m4147  "three-body" pure tripartite interference third order coherence input entangled photons indistinguishable two-photon coherence marginals multiphoton holography collective phase
m4148  "three-time" correlations "pairwise" measurement dephasing no-signaling-in-time hidden coherence temporal quantum process energy conserving
m4149  memory collision model repeated Jaynes-Cummings interactions quantum Markov chains multipartite entanglement vanishing quantum pair entanglement three body cumulant
m4150  "genuine multipartite entanglement" sequentially generated cavity QED sequential correlations dephasing photon emitted matrix product number conservation three photon 2026
m4151  "entanglement detection length" permutation invariant state W Dicke mixture n qubits 2026 rank quantum marginal theorem
m4152  "same marginals" "hidden entanglement" tripartite marginal compatibility arbitrary single qubit channel indistinguishable dephasing W states mixed 2026
m4153  "optical holography" third-order correlation collective three-photon phase quantum marginal only pairwise interference phase third-order genuine tripartite correlations
m4154  "three atoms" successively pass cavity "Fock" entangled GHZ W "Jaynes" measurement three atoms through cavity initially excited atom cavity field Yang conditional
m4155  "three atoms" "successively" single cavity initially excited three atoms entanglement generation sequential Jaynes-Cummings model time-dependence correlations
m4156  "three atoms" "consecutively" "micromaser" Fock cavity entanglement GHZ state non-overlap
m4157  sequential Jaynes-Cummings "entanglement detection length" three particles time bins indistinguishable pair marginals local phase channel
m4158  "same" "bipartite marginals" distinguish incoherent W anti W states dephasing marginals energy-conserving qubits phase flip GHZ qubits
m4159  "GME" "detection length" n mixed states separable marginals "W" Shi Fei Zhao DOI multipartite entanglement
m4160  collective triad phase interference variable phase with fixed two photon coincidences GHZ photon entangled phase counting third-order projection measurement three light pulses
m4161  local phase hiding "holography" three photon interference local two photon correlations all equal GHZ phases tripartite quantum interference clock
m4162  "genuine multiparticle interference" three-body phase independent of two-body interference genuine 3 photon interference phase GHZ 2026
m4163  "genuine multipartite" incoherent mixture multipartite entangled state same reduced density matrices separable GHZ N-partite correlations invisibility dephasing
m4164  three qubit mixed states separable or biseparable undetectable by marginals dephased phase time symmetric state without correlation signal quantum marginal multibody
m4165  "hidden" "collective phase" three-photon interference without lower-order interference classical GHZ multiphoton interferometry Franson Greenberger Zeilinger time
m4166  "Collective interference" "lower-order" three photons phase marginal indistinguishability coincidence counts Hong Ou Mandel entangled sources
m4167  genuine time-bin entanglement invisible reduced density matrices number sectors phase dephasing correlations unknown cavity input 3-atom interaction sequential two photon Jaynes Cummings
m4168  "2310.08630" collective phase three photons Sci Adv adp9030 lower order interference three body measurement role
m4169  "Entanglement detection length" Shi Chen 2026 genuine multipartite states entanglement length detection Qiu quantum marginals observable length
m4170  "three atoms" entanglement sequential micromaser Ghosh Majumdar Nayak tripartite Jaynes Cummings phase correlations nonoverlapping dephasing
~~~
