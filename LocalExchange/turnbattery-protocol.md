# 75B · What changes when each arm switch costs the drive one excitation?

1 January 2027 UTC · [Source 75729673](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/75729673628e77ecb1ca5798ec3d77031ea3e297) · [Plan](../RESEARCH_PLAN.md)

## Prior work and specific question

Can finite supplies with their own quantum states remove the timing obstruction in [75A](followturn.md)? Resolve the total excitation in each laboratory, carry the apparatus through the calculation, and compare the probability of actual flips in an assumed path law to accessible midpoint mismatch and final return. Use a fresh pair of supplies for every trial.

* [Åberg, Eq. (1)](https://arxiv.org/pdf/1304.1060#page=2), [Phys. Rev. Lett. 113, 150402](https://doi.org/10.1103/PhysRevLett.113.150402), already constructs the energy-conserving shift lift of a qubit operation. [Castellano et al., Eqs. (4)–(5)](https://arxiv.org/pdf/2506.11855#page=2), preprint v3, March 2026, use a half-line with an uncoupled ground state and study the qubit gate's Choi error. The gate, battery coherence and decomposition by fixed local energy are prior work.
* [Vaccaro et al., pp. 5–7 of the preprint](https://arxiv.org/pdf/1804.05154#page=5), [J. Phys. A](https://doi.org/10.1088/1751-8121/aac112), show why using the same reservoir repeatedly calls for a joint analysis. We retain both supplies and compare conditional and reduced states even on a single use. A number-dependent Rabi rate is a different physical model. See also [the earlier receiver calculation](../RayGeometry/reference.md).
* [Dürr et al., Eqs. (87), (95)–(96)](https://arxiv.org/pdf/quant-ph/0303056#page=38) give the positive-current jump prescription and the freedom to add traffic. The task is to compute the specific two-drive crossing probability and ask if the lower bound from endpoint populations alone is realized by that prescription throughout the turn. This is distinct from minimizing gate error. The general lower bound by total variation is the standard coupling inequality.
* Screen included quantum jump processes, subsequent battery work, double Jaynes–Cummings dynamics and critiques of catalytic coherence. Public full texts above and search metadata elsewhere. No claim of priority, novelty of shift gates or a physical measurement of an unobserved trajectory.

## Fix before calculation

Use the pair, schedules and basis of 75A. Each arm excitation costs $\hbar\omega$ and its number plus the local battery number is conserved. The interaction rotates each interior doublet equally, with empty exterior states handled separately. Initial battery numbers range from 1 to $L$ with empty guard levels at 0 and $L+1$. Compare real nonnegative pure amplitudes including product, correlated and sharp preparations. Try phases, distinguish occupation probabilities from amplitudes and test a boundary failure. Include the return of the reduced pair. Treat timing, the gap, initial coherence and preparations as inputs.

1. Propagate sparse full laboratory Hamiltonians and independently integrate currents with sector-resolved populations. Compare to the sector argument with tolerance $10^{-9}$ and refine the mesh separately. Test small and large widths and held-out irregular preparations. Verify local marginal, total energy, normalization and zero controls. Keep the actual parity meter distinct from passive access.
2. Sole prospective test uses the simultaneous midpoint, $L=8$ product of uniform coherent amplitudes, versus dephased supplies with the same charge law. Count unequal arms on all launches. For 4,096 independent preparations allow .02 absolute systematic error including loss. Reject the individual coherent prediction if outside a two-sided .001 Hoeffding margin plus that allowance. Simulate 20,000 runs with seed 75002 including biases and miss control. All other scans are diagnostics. A mismatch tests the engineered input and dynamics, never the existence of hidden changes by itself.

## Search log

~~~text
two qubits Bell state common rotation finite phase reference coherent control energy ladder reservoirs mismatch Jaynes Cummings
Bell beables jump trajectories quantum batteries energy exchange entanglement hidden jump total variation adjacent energy distributions
Aberg catalytic coherence qubit shift energy conservation Eq finite ladder Åberg correlations limitations critiques
energy conserving implementation qubit rotations sine states finite reference battery gate optimal fidelity Ozawa Chiribella 2025 2026
coherent control two atoms Bell state entanglement independent fields collapse revival double Jaynes Cummings joint population
Bohmian energy flow equivariance quantum trajectories Bell process energy conservation currents path probabilities local actions
optimal probability no jumps total variation coupling qubit quantum jumps Bell trajectory finite phase reference resource asymmetry
"Exact requirements for battery-assisted qubit gates" DOI finite ladders physical review 2026
"Catalytic coherence" correlations repeatability Vaccaro no broadcasting Lostaglio 2018 quantum reservoir limitations
"Bell" "jump" minimal rates quantum probability traffic Durr Tumulka arXiv equivariance add rates
"quantum batteries" "Bell" energy preserving shift operator entanglement two qubits rotations distinguishability coherence transfer
~~~
