# 75N · How much hidden mixing must the three visible readings imply?

1 January 2027 UTC · [Source b16a3b11](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b16a3b11ce217f690670b4186415ec36a8c2ac53) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Generalize the [75M comparison](thirdclock.md) from a pure or completely mixed middle stop to any intermediate degree of mixing. Preserve the per-realization segment caps, pure visible endpoints and fixed visible subsystem. Seek a sharp tradeoff at $a=.30$ between the three-reading score and the **average of the conditional visible purities**, and try to break its interpretation as a statement about entanglement after averaging.

* [Rungta and Caves, Eqs. (1.1), (1.3)](https://arxiv.org/pdf/quant-ph/0208002#page=3), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.67.012307), give the pure-state relation between reduced purity and squared generalized concurrence. Entanglement of a mixed state involves minimization over decompositions. [Borrás et al., Eq. (3) and pp. 2–3](https://arxiv.org/pdf/quant-ph/0608249#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.74.022326), compare orthogonalization and entanglement for specified Hamiltonians. [Concurrence speed limits](https://arxiv.org/abs/2411.04930) concern changes of concurrence itself.
* The qubit hemisphere and existence of optimal purifications are standard [as documented in 75L](mixedturn-protocol.md). [Optical Stokes projections](https://doi.org/10.1103/PhysRevA.100.063842), Phys. Rev. A 100, 063842, and the [review of nonseparable light](https://doi.org/10.1002/lpor.202100533) are relevant comparators. Four coherent classical amplitudes can carry the same reduced coherency matrix.
* Search included conditional and unconditional entanglement, optical polarization, resource bounds, later speed limits, tomography, purification and averaging over a hidden partner. Public versions, some index results only. No priority claim. The proposed step relates three visible scalar means to conditional mixing with only a speed calibration and an input and output constraint.

## Checks fixed before running

Compare a curve constructed using an explicit coherent partner, a mixed-qubit calculation with fidelity, and a separate numerical maximization at fixed middle purity. Include a completely mixed center, an arbitrarily weak admixture, variable purity over launches and randomized partner basis. Include an example where the mean state misleads. Verify angles, normalization, robustness to the 75M cap errors and the zero-error limit. Test direct examples to $10^{-8}$ and record numerical optima and misses. Include a deliberately wrong assumption of conditioning on survived photons.

For a single prospective test use the same time and angular tolerances as 75M, $a=.30$. Reject a model with mean conditional visible purity at least .75 for a large score. Use 65,536 independent launches per setting, .003 additional probability bias per setting, one-sided risk .001, 20,000 synthetic trials with seed 75014. Include all launches and timestamps. Test a full-strength partner, boundary, adverse cases and the selected-trials control. All extensions to other strengths are exploratory.

## Search log

~~~text
entanglement lower bound "quantum speed limit" mixedness local qubit three scalar observations hidden partner pure global time optimal witness purity
quantum speed limit detect entanglement using reduced dynamics quality of control path motion qubit purity lower bound initial correlations
linear entropy concurrence speed limit minimum entanglement required path time averaged pure state two qubits Hamiltonian norms faster entanglement mediated interaction
nonseparability classical optics concurrence Stokes vector vector beam polarization linear entropy radially polarized spin orbit witness
qubit purification arbitrary chain Uhlmann parallel transport adjacent distances entanglement measure I concurrence Rungta linear entropy squared pure states
entanglement witnesses with untrusted state preparation speed limit adversarial mixture trajectory conditional purity witness medium clock trajectories
"entanglement" "quantum speed limit" "lower bound" concurrence entanglement assisted speedup time optimal quantum evolution bipartite Hilbert space constraints
polarization purity physical two qubit time constrained witness spatial mode nonseparability intensity delay Stokes coupling optical classical 2026
Pauli twirling single qubit uniform Paulis depolarizing channel local twirl identities private randomization physical noise models polarization tomography Stokes
singular values purification overlap amplitude parallel Uhlmann transport SVD local channel realize Bures distances step exact construction geodesic polar decomposition minimal paths
optical degree of polarization Bell classical concurrence Stokes purity linear entropy vector beam nonseparability entanglement review DOI 2024 2025
~~~
