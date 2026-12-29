# 35F · Does returning a sliver of the retained beam suffice?

29 December 2026 UTC · [Source 64daf05](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/64daf05d7c663369bf29ede5ee96d4c4c2f85aae)

Start with the exact-number source of [35E](weak.md), $L>A>0$. Give the reader the whole tap and a fraction $f$ of the through beam by passive, path-independent splitting with vacuum. The remaining beam is lost. Only classical instructions can return to the path register. Analyze three distinct tasks.

1. Restore interference of the zero-tap path and one nonempty setting with no path answer. Find the best average by reading and applying phases, and a simple instrument if possible.
2. Identify either of two nonempty outer settings of equal action and one-third-turn separation. Find the optimum average binary accuracy with equal priors. Compare giving no through beam, fixed fraction, fixed expected reference number and a vanishing fraction carrying growing energy.
3. Test whether unambiguous reports on four paths and exact correction on every other message are possible if any fraction is missing. Compare with full access at the same finite size. Do not infer a macroscopic penalty from a rare exact obstruction.

## Prior work

* [Miatto et al., Eqs. 4–6](https://arxiv.org/pdf/1502.07030#page=2), [published](https://doi.org/10.1103/PhysRevA.92.062331), and the [29-series analysis](../LoopPhase/patch-protocol.md) already give the trace norm for maximum recoverable binary coherence. Use it as prior. [Unlearning quantum information](https://arxiv.org/abs/1404.3784) bounds probabilistic reversal. The allowed failures here must identify a definite path exactly.
* [Petrongonas and Andersson, Eq. 20 and discussion after Eq. 20](https://arxiv.org/pdf/2410.11632#page=4) use direct sums at fixed total photon number for phase-randomized signals. [Van Enk, pp. 2–3](https://arxiv.org/pdf/quant-ph/0207142#page=2) analyzes weak reference pulses and opposite-phase discrimination. [35E sources](weak-protocol.md) cover weak rotations and beam-splitter overlaps. The retained and tapped beams are made together here from a definite total number, so the accessible sector weights and the unavailable light depend on the path setting.
* Searched finite references, phase-randomized coherent communication, erasure with restricted access, lost modes and measurement reversal. Selected primary papers and preprint versions. No claim of priority.

## Frozen comparison

Use $A=1$, $L=64$, $f=1/64$ against $f=0$. Primary comparison is the unconditional plus frequency for the first task using the stated best feedback. A permanent loss insensitive to restored access predicts zero difference. Standard optical interference predicts a change determined by the light still unavailable. Allow total calibrated bias .01 and directional risk .01 for each law. Keep missing, failed and inconclusive trials. Check $A=.25,.6,1$, small and large $L$, exact and near full access, zero and reversed phase. Cross-check sector formulas with direct three-mode states, a numerical state-discrimination optimization by eigenvalues and a physical readout construction, tolerance $10^{-9}$ on small cases. Separate classical information, quantum storage, energy and phase resources.

## Search ledger

~~~text
n8094  partial environment access quantum erasure exact correction dephasing entanglement fidelity probabilistic erasure assisted error correction inaccessible ancilla environment
n8095  unambiguous discrimination photon number signal finite phase reference coherent states path labels vacuum three phase shift keying equal successes temporal laser U(1) superselection
n8096  finite local oscillator quantum state discrimination beam splitter quantum phase reference mixed photon number sector accessible efficiency unambiguous success boundaries
n8097  phase reference resources weak coherent states optical phase inaccessible environment Fock state tapped mode reference erasure finite size spin coherent states QND measurement
n8098  probabilistic environment assisted correction incomplete measurement access lost photons quantum erase which path finite local oscillator quantum error correction uncollapsing
n8099  environment-assisted error correction prescribed conclusive state transformations dephasing unambiguous discrimination recovery entanglement fidelity generalized measurement reversal
n8100  site:arxiv.org partial access environment assisted correction environment quantum erasure dephasing monitored fraction lost information exact feedback instruments
n8101  site:arxiv.org unambiguous discrimination phase shift coherent states finite phase reference optical quantum key discrimination reference pulse block photon number measurement relative phase states
n8102  site:arxiv.org finite phase reference beam splitter local oscillator energy unambiguous discrimination coherent states number sectors photon phase coherent states phase randomized information
n8103  site:arxiv.org measurement reversal qubit partial erasure probabilistic unlearning quantum filter recovery irreversible information classical record diagonal Kraus operator
n8104  site:arxiv.org partially accessible environment assisted correction limited access photon loss amplitude damping error reversal quantum trajectory exact dephasing
n8105  site:arxiv.org coherent unambiguous discrimination quantum channels different attenuation reference lost state probabilistic error correction quantum erase support no photon sector
n8106  site:arxiv.org resource theory phase reference finite U(1) state discrimination coherent states accessible quantum side information finite clock phase reference discrimination coherent relative phase
n8107  site:arxiv.org quantum information how much environment access partial correction selecting partial erasure coherent states path entanglement eraser which-path measurement energy constraint
n8108  site:arxiv.org quantum eraser partial access environment visibility maximum recoverable coherence trace norm fidelity complement environment two paths Miatto
n8109  site:arxiv.org accessible coherence inaccessible environment erasure measurement quantum control fidelity postselection Banaszek entanglement interference recovery joint path two state
n8110  site:arxiv.org visibility recovered environmental access quantum erasure fidelity trace norm lost which way information environment perfect classical communication
n8111  site:arxiv.org environment assisted correction a near loss minimum error conditional quantum measured feedback bosonic pure loss channel beam splitter precision number state reference
n8112  site:arxiv.org unambiguous coherent states vacuum phase shift discrimination photon number no click conditional success probability reference mode phase imprint estimation
~~~
