# 63D · What is the least integrated absence at a fixed duration and readout contrast?

31 December 2026 UTC · [Source e7d446eb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e7d446eba17c180b7dcca10137a2f3052226911e) · [Plan](../RESEARCH_PLAN.md)

## Scope and screen

Keep [63C](exposure.md), common controls on a stable mark, absolute difference $D$ on any one final event, dimensionless time $S=\Delta T$, cost $C=\Delta(E_1+E_2)/2$. No bound on the number of hidden levels. Seek a stronger bound from the full complex overlap path. Track separate restrictions from both the marked and unmarked parts. Compare a simple differential growth bound with a geometric optimization of cost plus a multiple of time. Try realizing its equality conditions by two coupled amplitudes with opposite detunings. Allow ideal common zero-duration rotations only in the comparison with unlimited controls. Explicitly test their replacement by finite pulses.

* [Mochon, Hamiltonian Oracles, Eq. 9 and discussion on p. 4](https://arxiv.org/pdf/quant-ph/0602032#page=4), [PRA 75](https://doi.org/10.1103/PhysRevA.75.042313), gives continuous dynamics of the input Gram matrix, common controls and a positive semidefinite constraint. The two-branch version used here is a specialization. [Aharonov et al., §II](https://arxiv.org/pdf/quant-ph/0110004#page=3) supply the time-only obstruction. [63C's sources](exposure-protocol.md) include the integrated query bound and optical exposure literature. [Optimal transducers using symmetries, p. 3](https://arxiv.org/pdf/2610.02133#page=3) separates time complexity from transduction cost. We seek the *joint* boundary for a pair with a common rank projection.
* [Quantum Zermelo navigation, p. 1 and Eq. 1](https://arxiv.org/pdf/1409.3204), [PRL 114](https://doi.org/10.1103/PhysRevLett.114.100502), relates minimum time to a length with a direction-dependent term on unitary operators. Here points in the disk are inner products of different solutions with their phases fixed by the energy convention. [Time-optimal selective pulses, §4](https://arxiv.org/pdf/1810.07134#page=9) treats the closely related pair of opposite detunings, elliptic integrals and selective excitation or inversion. Their control amplitude constraint, targets and objective differ. These preprints and selected citation searches do not establish priority. Count the reduction and any realization as conditional derivations.

## Prospective falsification

Use primary $S=2\pi,D=1$ so the square cycle is a direct control. Include $D=0.3,0.8,1$ at the speed edge and several longer times. Reconstruct the time and cost with independent quadrature, actuate a pulse schedule without injecting target state coordinates into the propagation, and check against a distinct stepwise exponential solver. Try 64 general random complex coupled systems with a rank-three down space, seed 630401. Absolute tolerance $10^{-8}$ for ideal equalities and inequality checks. Include a time-reversed schedule, finite rotation durations, and a comparison to the infinite smooth pulse. Failure of the ideal solution to restore the bit or overspending the proposed bound rules out its sharpness as claimed. Charge elapsed time in the finite test. Do not infer that a pulse which displaces the mark has strict energy conservation.

For a controlled emulator independently score uniform-time absence, final absence and one final sign per alternative. Use 100,000 independent trials per rate, systematic bias 0.001 and simultaneous sampling risk 0.001. Ask separately whether those errors resolve the time penalty above the unlimited-duration curve and the savings over the square pulse.

## Search log

~~~text
minimum integrated probability amplitude phase discrimination finite exposure minimal damage transparent optical phase shifts overlap finite steps photon budget optimal interferometer
site:arxiv.org "Las Vegas" finite time tradeoff query magnitude time upper bound lower bound phase estimation two state Belovs optimal control
site:arxiv.org "phase" frequency discrimination quantum speed "occupation" cost hyperbolic cotangent time exposure integral optimal control
site:arxiv.org quantum adversary optimal control Hamiltonian continuous time finite control query complexity exact tradeoff input Gram matrix
site:arxiv.org quantum gate optimal control minimum Rydberg integrated excitation population time quantum speed limit dark state transfer triatomic nonadiabatic
site:arxiv.org Hamiltonian quantum discrimination energy time product minimal expected energy Margolus Levitin time dependent control occupation state
site:arxiv.org one-way adversary perfect discrimination unitaries Rosmanis tradeoff number queries Las Vegas optimal transducer finite time
site:arxiv.org quantum measurement speed cost loss minimal "exposure" amplitude phase estimation finite interaction time atomic clock damage
site:arxiv.org finite time dissipation cost Riccati inequality controllability minimal quadratic energy coth path sinh integral Dirichlet
site:arxiv.org distinguish Hamiltonians minimum time initial overlap complex trajectory Randers disk Hamiltonian discrimination cost control oracle continuous Barnum Kimmel Mochon
site:arxiv.org "continuous" "adversary" "Hamiltonian oracles" Mochon time discrete oracle minimum exact phase distinguishing controls
site:arxiv.org metric unit disk 2 Randers charged particle Euclidean plus Poincare magnetic hyperbolic geodesic brachistochrone Zermelo navigation quantum phase shift shortest time
site:arxiv.org optimal finite interaction free measurement transparent phase object discrimination adversary trajectory complex overlap optical depth
site:arxiv.org "Las Vegas" "exact" Belovs runtime overhead adversary 2026 catalysts single qubit phase discrimination angular path
site:arxiv.org quantum speed limits phase difference controlled Hamiltonian operator state conversion Gram matrix time-dependent continuous oracle control 2007
site:arxiv.org "elliptic" "exposure" optimal Hamiltonian discrimination Jacobi functions state dependent cost two levels frequency sensing minimum occupation
site:arxiv.org optimal control "elliptic" "Rosen-Zener" singular detuning populations time cost nonadiabatic robust excitation
site:arxiv.org phase object probes photon resource discrimination "elliptic" frequency discrimination Bloch geometric trajectory energy exposure Rabi
site:arxiv.org "Hamiltonian Oracles" gram matrix optimal control exact tradeoff occupation phase time weighted
site:arxiv.org control two spins opposite detunings minimum time elliptic Jacobi simultaneous inversion NMR distinguish selective excitation
~~~
