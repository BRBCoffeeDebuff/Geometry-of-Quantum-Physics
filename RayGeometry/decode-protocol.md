# 34W · Can more space in the receiver restore the wave?

29 December 2026 UTC · [Source fbf90e6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fbf90e6cad7572f4ed2bd25af115f7a2fdfa8cf6)

**Question.** The [fixed recovery experiment](marks.md) cannot diagnose loss of quantum information. Store one unknown excitation in a superposition of two frequency modes across an array of identical elements. A detached record perfectly distinguishes sites and may partly distinguish the frequencies at each site. The decoder acts only on the array and blank ancillas. If successful, it restores the excitation to its proper output mode, empties the array and leaves at most $d$ orthogonal states of a degenerate auxiliary memory. Outside that subspace it may fail. With arbitrary energy-preserving coherent processing, how much phase can it recover, counting every failure? Compare with perfect energy recovery. Can we similarly recover an unknown superposition of vacuum and one excitation?

## Prior results

* [Unitary recoverability, Theorem 1](https://arxiv.org/pdf/quant-ph/0608045#page=3) allows a subsystem carrying an error indicator. [Entropy of a quantum error correction code](https://arxiv.org/abs/0811.1621) analyzes syndrome rank. [Bény and Oreshkov, Theorem 3, Eq. 57](https://arxiv.org/pdf/1103.0649#page=6) allow a limit on the number of recovery Kraus operators and trace-nonincreasing maps, using worst-case channel fidelity. Count the resources of such maps explicitly. Our primary score uses a fixed entangled input and includes the blank-bank requirement, on a channel with a site label.
* [Miatto et al. Eqs. 4–6](https://doi.org/10.1103/PhysRevA.92.062331) and [29R](../LoopPhase/patch-proof.md) optimize coherence with inaccessible degrees of freedom. [Uhlmann on partial fidelities](https://arxiv.org/abs/quant-ph/9912114) treats singular-value subsums. [del Rio et al., Theorem 1](https://arxiv.org/pdf/1009.1630#page=5) shows why access to side information matters when erasing. We seek a finite-space evaluation for the array, with coherent cleanup constraints, using these as prior. Literature and web searches included later recovery bounds, syndrome compression, atomic memories, and feedback. Selected papers and preprints. No priority claim.

## Before computing

Equal weight over eight memory sites, one low or one high excitation. Calibrate the stored superposition using the [34S](collect.md) single-excitation transfer. Primary test uses the coherent projection back onto an equal-amplitude pair of alternatives with a spectator reference of compensating energy. Preserve every attempted launch. Compare only site marking and complete site-and-frequency marking with eight blank auxiliary states, assigning .01 probability bias and .01 directional risk per prediction. Also restrict the available space to 1, 2 and 4 states. Test unequal marking quality, unknown phases, unequal spatial occupation and a marker that distinguishes vacuum. Analyze all external outputs and any work or reset. Use explicit isometries and a distinct optimization or inequality check, target $10^{-9}$ precision. Do not call a device that always prepares a known output a recovery of the input.

## Search ledger

~~~text
n7862  quantum error correction entanglement fidelity recovery bounded Kraus rank ancilla dimension optimal channel reversal for dephasing flags partial environmental access two input states code
n7863  restricted number Kraus operators recovery map quantum error correction entanglement fidelity fixed syndrome dimension approximate error correction analytic formula erasure rank
n7864  quantum eraser partial environment accessible fidelity trace norm optimum visibility two paths Kraus rank memory workspace unitary erasure two entangled states
n7865  bounded syndrome storage approximate quantum error correction low rank channel reversal ancilla-free unitary recovery Kraus rank entropy exchange accessible environment state
n7866  quantum thermodynamics error correction cost Landauer syndrome compression conditional entropy measurement access noisy channel reset classical orthogonal records
n7867  site:arxiv.org maximum entanglement fidelity recovery channel purification rank restricted Kraus operators approximate error correction Beny Oreshkov information disturbance duality channel dimension
n7868  site:arxiv.org Uhlmann bound rank constrained quantum error correction entanglement fidelity recovery operation max Kraus rank compression finite resources syndrome quantum channels
n7869  site:arxiv.org two-path erasure optimal visibility arbitrary subenvironment trace distance fidelity Miatto quantum erasure complementarity multipath fidelity of assistance environment
n7870  site:arxiv.org compressed syndrome measurement unitary recovery correctable subsystem Knill Laflamme entropy exchange minimum ancilla dimension quantum error correction
n7871  site:arxiv.org memory assisted quantum erasure Landauer principle quantum information cost reset record hiding quantum information perfect write blank entanglement quantum correlation
n7872  site:arxiv.org site resolved nondestructive measurements quantum spin ensembles collective excitation decoherence qubit memory dephasing protected state which atom readout quantum eraser
n7873  quantum recovery restricted Kraus rank Beny Oreshkov 1103.0649 finite recovery channel rank number of Kraus operators fidelity with failure flag
n7874  site:arxiv.org quantum erasure thermodynamics reset memory quantum side information negative entropy Landauer del Rio degenerate Hamiltonian conditional entropy erasure
n7875  site:arxiv.org finite ancilla entropy minimal recovery quantum error correction ancilla dimension generalized recovery isometry syndrome rank finite rank Bell fidelity Purified distance Schmidt rank
n7876  site:arxiv.org two density matrices low rank fidelity optimization best rank approximation Uhlmann purification zyczkowski ky fan partial fidelities spectral sum two states angles
n7877  site:arxiv.org quantum erasure imperfect which site marker orthogonal mixed labels quantification trace norm reversal energy conserving syndrome memory cost
~~~
