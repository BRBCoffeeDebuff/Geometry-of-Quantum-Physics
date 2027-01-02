# 73M · Can two independent launches measure the best phase recovery of a port with unresolved internal modes?

1 January 2027 UTC · [Source ead25051](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ead2505108502d9c943bccacd68bdc7ed72d6d70) · [Plan](../RESEARCH_PLAN.md)

## Small claim and originality

Take a qubit channel to one port with one known pure empty state and an arbitrary occupied sector. Use a trusted vacuum input that stays empty. Compare signed inputs $(|0\rangle\pm|1\rangle)/\sqrt2$ on two independent uses. Seek a relation between the sign-weighted exchange observable, occupation on input one, and the best deterministic Bell return. Check exactly whether a block-diagonal response to input one is required. Compare an occupied mode carrying a path label with phase noise correlated between uses.

* [Ippoliti et al. Appendix B Eqs. (B4–5)](https://arxiv.org/pdf/1511.06592#page=14), [PRA](https://doi.org/10.1103/PhysRevA.93.062325), citing [Mazza et al.](https://doi.org/10.1103/PhysRevB.88.205142), bound the best average qubit fidelity by the three output Pauli trace norms and give a saturation example. Use this standard bound with the Bell normalization. Compare [73L](manyexits.md) which uses nine correlations for a two-dimensional site.
* [Chiribella and Kristjánsson, vacuum extensions pp. 5–6](https://arxiv.org/pdf/1812.05292#page=5), [Proc. R. Soc. A](https://doi.org/10.1098/rspa.2018.0903), explain the role of coherent extension to a vacuum sector. [Loredo et al. Fig. 2 and Eq. (1)](https://arxiv.org/pdf/1810.05170#page=3), [Nature Photonics](https://doi.org/10.1038/s41566-019-0506-3), experimentally relate visibility to vacuum–one-photon coherence and indistinguishability. These are established physical tools.
* [Balanced difference parity, Eq. (8)](https://arxiv.org/pdf/2211.12992#page=2), [PRA](https://doi.org/10.1103/PhysRevA.108.023730), [36K](../OpticalStates/parity-protocol.md) and [68W](trainpurity.md) cover the standard exchange test and independence problem. Compare [48V](../OpticalStates/visibility.md) on a common random phase. A simpler intensity readout is worth checking for optical states truncated to one photon.
* Remaining scope — when the exchange comparison exactly fixes optimal Bell return without resolving a basis for the occupied space, which premise makes the identity fail, and what other observation bounds the error. Screen included neighboring fidelity, detector, interference and memory work and recent citations. Coverage includes indexed excerpts only for some sources. No claim of priority.

## Predeclared checks

Use a two-port model $|0\rangle\to|00\rangle|e\rangle$ and input one sent exclusively to either site with weights .70 and .30. Include arbitrary complex internal modes entangled with an unobserved tag. Test up to four occupied directions, zero transfer, orthogonal and identical markers, phase rotations, empty and fully occupied inputs. Compare an explicit local decoder, a general trace-norm upper bound and direct exchange probabilities. Check parity with a balanced optical transformation on independent copies on the vacuum and one-photon sectors. Try a first moment instead. Break the occupied-block condition and deliberately share a random sign between uses. Tolerance $10^{-9}$ and seed 73013.

For the primary first site at .70, choose tag amplitude overlap .8 against the empty preparation, and compare an orthogonal tag. Test a single known occupied mode at fixed phase in the held-out Bell arm. Count all events and compare a nominal independent circuit with a shared random phase control. Estimate occupation, signed exchange and actual return using 5,000 and 100,000 per setting within five standard errors plus .0001. Use .001 total two-sided error across the three arms, systematic bounds .002 occupation, .004 signed exchange, .003 Bell return. Reject the combined decoder, channel and independent preparation assumptions if the intervals for optimal predicted and matched observed return do not intersect. Specify what is lost if the phase reference or the second copy is inaccessible. No assumption that one tick represents a photon is to be inferred from this optical implementation.

## Search log

~~~text
site:arxiv.org single photon vacuum qubit coherence two copies swap test beam splitter purity visibility coherent pulse detection single rail measurement number conserving
site:arxiv.org measuring photon number coherence single photon sources self-homodyne HOM vacuum single photon overlap two copies purity phase of emitted wave packets
site:arxiv.org direct measurement quantum coherence between vacuum and one photon two pulse interference phase randomized exchange parity swap
site:arxiv.org single rail photonic channel amplitude damping phase damping entanglement fidelity experimental state transfer vacuum coherence amplitude transfer probability average fidelity
site:arxiv.org photon entanglement fidelity amplitude damping model dephasing state transfer fidelity sqrt efficiency phase coherence quantum memory interference
site:arxiv.org quantum fidelity optimal recovery erasure leakage to multilevel vacuum single photon memory mode distinguishability dephasing quantum network fidelity interference phase coherence
site:arxiv.org purity quantum state overlap optical modes parity after beam splitter swap measurement two copies controlled phase visibility input coherent states van enk Fiurasek Filip
site:arxiv.org channel unitarity "swap test" use random plus minus inputs purity difference direct measurement off diagonal channel coherence operational fidelity
"photon-number coherence" "visibility" single-photon sources Mach Zehnder two pulses self homodyne single photon emission vacuum coherence Loredo experimental
"photon number coherence" single photon sources interferometer measurement visibility time integrated full self-homodyne arxiv number coherence
"photon-number coherence" Hilbert Schmidt norm single photons purity vacuum phase interference adjacent pulses measuring visibility partial trace
"Measuring overlap" "parity" beam splitter continuous variable swap test two copies state photon indistinguishability multimode arxiv
site:arxiv.org "entanglement fidelity" "amplitude damping" pure dephasing single qubit phase damping probability contractive
"entanglement fidelity" "amplitude damping" transfer excited state vacuum quantum memory fidelity nonzero dephasing
"fidelity" "single rail" quantum state transfer vacuum coherence off diagonal amplitude maximized oscillator receiver fidelity efficiency
site:arxiv.org optimal recovery fidelity "vacuum" loss "single rail" arbitrary mode phase channel quadrature capture erasure multimode qubit readout
"photon-number coherence" "visibility" two pulses excitation vacuum overlap Loredo single photons self interferometry number coherence continuous modes mean field
"which-way" "vacuum" coherence which path detector record two paths separate interferometers common reference overlaps trace distance duality wave particle
site:arxiv.org visibility "which-path" unambiguous distinguishability fidelity mixed detectors Englert path guessing ancilla tagging
"coherence" "vacuum" "which-path" fidelity ancilla vacuum photon environment interferometry quantum channel complementarity
optimal quantum communication superposition vacuum extension "vacuum" "transmission" Kraus operator coherent superposition quantum channel matched occupation Chiribella
site:arxiv.org qubit amplitude damping transfer phase covariance coherence transfer "optimal recovery" phase vacuum fidelity leak flag channel excitation single
site:arxiv.org visibility lower bound Uhlmann fidelity "triangle" purified distance two states common reference trace norm guessing operational
site:arxiv.org channel coherence "vacuum extension" interference operator superposition phase paths quantum channel polar decomposition transmission
site:arxiv.org "Quantum Shannon theory with superpositions of trajectories" vacuum extension
site:arxiv.org quantum channel interferometry "transformation matrix" path visibility vacuum message particle Oi Abbot
"fidelity" "path distinguishability" "trace distance" visibility quantitative duality quantum states theorem binary discrimination bounds mixed unequal priors arxiv
site:arxiv.org "trace distance" common reference Bures angle triangle inequality Fuchs van de Graaf Uhlmann fidelity measurement states bound
"Coherence" "vacuum" "single photon" unbalanced Mach Zehnder number superposition phase of consecutive emissions 2019 2024 PRL photon source
"purity" "entanglement fidelity" "transfer" multimode memory vacuum state phase coherence partial erasure recovery measurement
"channel" "coherence" "vacuum" "recovery" which-path best decoder signed swap test quantum memory single rail qubit fixed point
"vacuum" "one-photon" "quantum state transfer" amplitude coherence "transfer fidelity" emitter receiver collisions vacuum qubit off diagonal formula single rail phase decoherence
~~~
