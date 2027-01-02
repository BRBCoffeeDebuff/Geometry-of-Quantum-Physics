# 75D · If both paths have the shortest possible length, how many changes can fit between timing checks?

1 January 2027 UTC · [Source 9a25feae](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9a25feae003223546bc0432f71cd379945271ed0) · [Plan](../RESEARCH_PLAN.md)

## Scope and closest results

Drop synchrony. Keep the matched real axes of [75A](followturn.md) and let both local angles run monotonically from zero to $\pi$, including rests. A local test input initially in arm zero follows a shortest pure-state arc. Test whether agreement at a few stops bounds whole-path motion, and whether adding randomized joint readings helps with imperfect drives. See [75C](turnbound.md) for the exact synchronized comparison. Distinguish the calibration input from the actual entangled state.

* [Albeverio and Motovilov, Thm. 3.6, Eq. (3.16)](https://arxiv.org/pdf/2111.05677), [J. Phys. A](https://doi.org/10.1088/1751-8121/ac6bcf), bound angular speed of subspace evolution. [Cafaro and Alsing](https://doi.org/10.1088/1361-6382/acce1a) discuss qubit geodesics with speed-optimal Hamiltonians. We keep length fixed and allow arbitrary timing.
* [Hamazaki, Fig. 4 and App. C](https://arxiv.org/pdf/2110.09716#page=9), [PRX Quantum](https://doi.org/10.1103/PRXQuantum.3.020319), bounds sums of absolute currents in terms of edge amplitudes and transition energies. See also [subsequent multiple-observable velocity limits](https://doi.org/10.1103/PhysRevResearch.6.013018). We use only the elementary edge bound and the connection of integrated absolute currents to activity for minimal rates from the [75C screen](turnbound-protocol.md).
* Searches included pulse control, speed limits, timing, synchronization, graph transport and later results. Checked selected articles and preprints plus abstracts. No priority claim. The specific remaining target is an extremum with prescribed common angle checkpoints and a comparison that can use separate, randomly stopped launches.

## Design

1. Compare monotone shortest local paths with equal length and the same pair at each checkpoint. Seek the largest mean number of Alice changes. Check a single gap, uneven gaps, equal spacing, direction reversals and nonzero timing error. Verify both a direct integration and a discrete optimization over monotone schedules on an independent lattice. Test an unseen schedule. Require absolute error under $10^{-5}$ for the finest continuous integration of the examples. Identify all travel, speed and coupling assumptions and the signs of flows.
2. Try a joint sample at a random local drive angle. Include the finite supplies of 75B, an ordinary undriven arm and a deliberately misweighted sample in clock time. Primary comparison uses synchronized versus sequential turns within four equal intervals. Record joint disagreements on 8,192 independent launches. Allow .01 absolute calibration and loss bias, a one-sided .001 Hoeffding margin and 20,000 synthetic replications with seed 75004. Reject the ideal synchronized implementation for excessive mismatch. Other comparisons are exploratory. Discuss what an agreement would imply for the path assumptions.

## Search log

~~~text
Schrodinger graph local quantum speed limit probability currents expected total jumps bound activity Fubini Study operator norm
Fubini Study speed integrated transition flux graph currents Hamazaki local conservation laws speed limit quantum Markov activity
Bohmian Bell jumps probability current flops upper bound jump rates coherence even odd parity sectors Hamiltonian stochastic hidden motion qubit
two qubit geometric quantum speed limit time optimal inversion Bloch sphere geodesics Rabi pulse timing errors
quantum speed limit bipartite probability quantum transport angle arcsine integral bound graph cut subspace Fleming
"minimal jump" "integrated" geometric probability current bound quantum trajectories energy Bell process Georgii Tumulka
time varying quantum speed limit population tracking geodesic stability near optimal state transfer pulse control perturbations qubit
lattice quantum walk probability currents bipartite graph integrated absolute current quantum speed limit transition probabilities Mandelstam Tamm
"speed limits for macroscopic transitions" "probability current" Hamazaki 2025 optimal later work
bipartite Hamiltonian transition probability derivative subspace speed limit arcsine quantum speed limits graph population projector arxiv Albeverio Motovilov
quantum jump "probability current" synchronization time sampling trajectories optimal bound synchronous drives qubit entangled Bell pair
"quantum speed limit" Fubini study geodesic Bloch sphere qubit Cafaro rotation optimal-time evolutions arxiv
monotone curve time lag bound maximum integrated sine phase difference scheduling coupled oscillators
~~~
