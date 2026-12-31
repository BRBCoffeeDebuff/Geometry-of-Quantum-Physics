# 38W · One step on one receiver or one step on each?

29 December 2026 UTC · [Source 59e8ce3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/59e8ce35950f995836056d7a0381bc76a8636885) · [Single ring](debit-proof.md) · [Clock distance](clock.md)

## Claim to try to break

Couple $m$ periodic rings initially at rest to the same circular field mode. Keep the one-ring law and let the normalized complex port strengths $u_i$ be known separately. Does the energy comparison alone give one deposit with location distributed as $|u_i|^2$ even on a two-excitation input? Keep the incident mode, frequency and phase geometry fixed. Test additive kinetic energy first. As an additional *physical* coupling compare $(1-\eta)\sum P_i^2+\eta(\sum P_i)^2$, including its singular upper endpoint. Check what the clock and the controls actually fix.

## Screen before proof and simulation

* **Known atomic baseline.** [Wierzchucka, Piazza and Claeys, PRA 2024](https://doi.org/10.1103/PhysRevA.109.033716), [Eqs. 5–8](https://arxiv.org/pdf/2312.03833#page=3), give the two-excitation triplet and the coupling-disordered Tavis–Cummings Hamiltonian. [Tessier et al., PRA 2003](https://doi.org/10.1103/PhysRevA.68.062316), [two atoms, §II](https://arxiv.org/pdf/quant-ph/0306015), treat the same collective model. [Kyoseva and Vitanov, PRA 2006](https://doi.org/10.1103/PhysRevA.73.023420), [Eqs. 2–9](https://arxiv.org/pdf/0802.4254#page=2), give the bright-state reduction under proportional couplings. See also the repository's [28B](../Recoil/bright-protocol.md) and [34U](../RayGeometry/array.md). Credit the entire reduced-state calculation as conventional physics.
* **A shared inhibition of excitation is established physics.** [Beterov et al., PRA 2014, Eq. 1](https://arxiv.org/pdf/1404.1437), [publication](https://doi.org/10.1103/PhysRevA.90.043413), give the symmetric state under perfect Rydberg blockade. [Paris-Mandoki et al., PRX 2017](https://doi.org/10.1103/PhysRevX.7.041010), [Eq. 1 and Fig. 2](https://arxiv.org/pdf/1705.04128#page=3), use an effective collective two-level absorber in free space. See [Tresp et al., PRL 2016, Fig. 2](https://arxiv.org/pdf/1605.04456#page=2) and [Santillan and Hanke, Physics Open 2025](https://doi.org/10.1016/j.physo.2025.100292) on extraction and the two-atom blocked model respectively. The latter was indexed but its equations were unavailable via search. [Chang and Abliz, 2026 preprint, after Eq. 1](https://arxiv.org/pdf/2608.15534#page=2) instead discuss a generalized two-photon Hamiltonian.
* [Wei et al., PRA 2006](https://doi.org/10.1103/PhysRevA.73.052307), [p. 2 and Eq. 1](https://arxiv.org/pdf/quant-ph/0508027#page=2), discuss capacitive interactions and a four-charge-state reduction. [Karle et al., 2026 preprint, Fig. 1](https://arxiv.org/pdf/2606.25815) use molecular angular momentum ladders in a cavity. Neither is assumed identical to these planar exchange models. Check the signed momentum lattice, switch work and weak-limit errors rather than replacing each receiver by an atom at the outset.
* Public web and literature search sampled predecessors and later developments. It is not exhaustive. The question left here is how far two particular kinetic energies can explain the recorded pattern on the **full** ladders at fixed incident geometry. No claim of priority for a bright state, a blockade or the use of cross terms.

## Predeclared comparison

1. Use $H=N+E(P)-g\sum_i(u_i aS_i+\mathrm{h.c.})$ in [38U units](debit-proof.md), $\sum |u_i|^2=1$. One common constant pulse of area $\pi/2$ followed by a joint readout of all signed momenta and the remaining number. No individual time schedules or postselection. Compare one and two excitations, additive and shared costs, and the resonant atom approximation. Separate probability of a single forward step, conditional location, two different simultaneous deposits, blank, and abnormal records. Verify total signed momentum plus field number and all switch work. State what transfers to the longer 38U sequence.
2. Primary setting $n=2$, equal links on two rings, $g=1/64$. Compare unconditional probability of $(1,1)$ at $\eta=0$ and $1/2$ with a midpoint rule, adverse absolute bias 0.02 per arm and a total one-sided risk 0.01 split between arms. Keep unresolved events. All other variants are diagnostic. Include vacuum, input one, 70/30, swapped and phased links, a missing link, detuning and vanishing drive. Hold out input three, 90/10 and a three-site resonant comparison. Keep the camera and initial mode the same when comparing kinetic laws.
3. Vary strength, signed momentum cutoff and integrator error separately. Compare matrix evolution in the invariant sector, an independent time solver and an analytic limit. Resolve principal probabilities and conservation to $10^{-9}$. Report any unresolved degeneracy or cutoff error. Count data rows as predictions. No laboratory measurements.

## Search ledger

n9903–06 used literature search. The rest used web search.

~~~text
n9903  two atoms single cavity two photons Tavis Cummings exact probability double excitation probability unequal coupling bright state oscillator Tavis two atom case
n9904  superatom single photon absorption many photons blockade Rydberg Jaynes-Cummings coherent light collective enhancement Rabi site dependent probability atoms
n9905  microwave cavity couples to rotor angular momentum circular polarization multiple molecular rotors geometry chiral photon selection exchange spectroscopy free ring
n9906  quantum rotor array charging interaction cross capacitance blockade selective single excitation superradiance coherent absorption single photon shared cost kinetic rotor energy
n9907  site:arxiv.org two photon two atom resonant Tavis-Cummings inhomogeneous unequal couplings exact dynamics Fock states entanglement double probability two photons
n9908  site:arxiv.org collective superatom Jaynes-Cummings model bright state enhanced coherent absorption Rydberg blockade effects probability atom coupling position
n9909  site:arxiv.org single photon absorber coherent pulse blockade Tresp Hofferberth Jaynes Cummings multi atoms superatom probabilities 2025
n9910  site:arxiv.org cavity planar quantum rotors circular polarization angular momentum ring coupling inter-rotor angular momentum squared selection exchange term 2026
n9911  site:arxiv.org two quantum rotors kinetic coupling angular momenta P1 P2 capacitance collective square angular momentum blockade superconducting islands charging energy degenerate single excitation qubits
n9912  site:arxiv.org collective one excitation blockade global all-to-all Ising term N squared uniform atom ensemble symmetric blockade energy penalty bright dark
n9913  site:arxiv.org two strongly coupled quantum rings angular momentum kinetic coupling offdiagonal capacitance charging single excitation resonant photon absorption spins Rydberg photon blockade inhomogeneity
n9914  site:arxiv.org moments two photon dynamics exact Tavis-Cummings nonuniform emitter cavity multiple excitations 2025 2026 two photon Wierzchucka dark bright atom pairs probability
~~~
