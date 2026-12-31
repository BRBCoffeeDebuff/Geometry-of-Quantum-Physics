# 62S · Can a phase change reveal the energy of a mark?

31 December 2026 UTC · [Source 71aca660](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/71aca660e4d0ba6c100093a44981064d7c1a1593) · [Plan](../RESEARCH_PLAN.md)

## Claim and nearest prior work

In the [first-bond detector](step.md) change the bit gap by an amount and subtract that amount from the potential everywhere beyond the first link. [62Q](unlit.md) already notes the ambiguity of the contact spectrum. Test which additional control fails and which one succeeds. Compare a fixed bit phase, switching the contact while staying in the ready sector, adaptive readouts, a controlled local time translation, and a transverse preparation during a pause. Include a bound for imperfect confinement.

* [Burgarth and Yuasa, Eqs. 1–3 and equivalence discussion](https://arxiv.org/pdf/1104.0583#page=2) treat input-output indistinguishability in controllable quantum systems. [Indirect identification, first theorem on p. 2](https://arxiv.org/pdf/0903.0612#page=2) assumes access to a set of sites that infects the network. The compensating split here sits in a subspace invisible under the specified controls. [Multitime interventions, Eq. 4](https://arxiv.org/pdf/1905.03018#page=2) give a framework for complete sequences. Equality under composition of identical restricted maps is elementary.
* [Bipartite thermodynamics, §§2.2–2.3](https://arxiv.org/pdf/1507.00441#page=4) treats commuting and partially commuting energy exchanges. We compare distinct Hamiltonians, including their action outside one invariant sector. [61Z](half-turn-protocol.md) covers characteristic functions and energy-controlled Ramsey interferometry. [53G](../OpticalStates/whichbypass-protocol.md) distinguishes control of a physical operation from giving a box an abstract phase. Use Ramsey spectroscopy, Duhamel bounds and invariant subspaces as prior, without a priority claim. Access limited to selected versions.

## Comparison before calculation

In units $J=\hbar=1$ use net step 0.5 with bare bit gaps 0.25 and 1.25. Start in the ready state at site zero. Compare propagation, arbitrary bit phase pulses, a pause at the boundary link, and the full probabilities of a read followed by a pulse chosen from its outcome. Independent check in the scalar chain. Sample 50 additional protocols at seed 621234, absolute tolerance $10^{-9}$. Test small accidental transverse rotations separately. During a deliberate contact pause either prepare a local Ramsey probe or supply a controlled local delay, documenting what physical access each assumes. Use the gap difference to choose a fixed delay $\pi$ and compare a delay of $2\pi$ where aliasing is possible.

On 5,000 fresh launches at each of four settings allow bounded systematic bias 0.01 and sampling tolerance 0.035. Reject a calibrated prediction only for discrepancies above 0.045. Compare to standard coupled modes and quantum readout. Decide what can be learned without the contact pause next.

## Search log

~~~text
site:arxiv.org Hamiltonian identification quantum networks dark subspace coupling inaccessible parameters observability control Burgarth Yuasa probe infecting
site:arxiv.org quantum thermodynamics energy partition interaction gauge ambiguity subsystem energy reference local control operational definition work measuring energy
site:arxiv.org quantum identification inaccessible subspace Hamiltonian dynamical symmetry indistinguishable restricted control graph local measurements sectors
site:arxiv.org Hamiltonian learning gauge ambiguity subsystem only measurements quantum dynamics equivalence all interventions process tensor 2026
site:arxiv.org quantum walks Hamiltonian observability local perturbation phase kicks gauge symmetry dark invariant subspaces clock measurement energy splitting
~~~
