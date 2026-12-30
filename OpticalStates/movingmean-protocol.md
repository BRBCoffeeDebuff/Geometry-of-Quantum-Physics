# 46T · Can a mean budget force whole storage throughout motion?

30 December 2026 UTC · [Source bea1e01](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bea1e01c040cb77d3bc2830d278f2f27c44a79a6) · [Plan](../RESEARCH_PLAN.md)

## Prior results and scope

Keep the [46S](selfreference-proof.md) joint mean on two optical inputs, the three Choi checks and positive local energy. Now assume that the **total** is conserved by the baseline and both interventions. Work conditionally at fixed total energy, including arbitrary degeneracy and unmonitored spill. No upper bound on the occupied totals, no commutation of local energies at different times. Can the observed endpoint data force both a fixed total and the unperturbed location at almost every time? This is a narrower problem than a speed limit for an arbitrary time-dependent Hamiltonian.

* [Closed systems refuting quantum-speed-limit hypotheses, p. 2 main result after Eq. (6)](https://arxiv.org/pdf/2303.09423#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.108.052421)) directly warns against extending the ordinary Margolus–Levitin argument to general time-dependent systems. See also [Fast quantum computation at arbitrarily low energy](https://doi.org/10.1103/PhysRevA.95.032305). Do not assume that a bound on occupied mean energy alone, absent a conserved total, implies a speed bound.
* [Time-optimal transformations with bounded bandwidth, Proposition 2](https://arxiv.org/pdf/2011.11963#page=3) ([Quantum](https://doi.org/10.22331/q-2021-05-27-462)) and the [46Q literature](during-protocol.md) address bounded driving and geodesic inequalities. [Hamiltonian Oracles](https://doi.org/10.1103/PhysRevA.75.042313) treats discrimination using coherent controls. Also searched follow-up speed limits, spectral arcs and simultaneous evolution. Some sources available via abstracts only.
* [46Q](during-proof.md) gives a sum of squared speeds by varying the intervention start time for fixed total. [46S](selfreference-proof.md) gives a linear witness for the stationary problem. The question concerns a **common sectorwise inequality** that can be averaged before assuming a sharp total. The stationary cosine bound on a single integrated local fraction is not available. No claim of priority.

## Predeclared test

1. Use the 46S sum of active and inactive trigonometric witnesses as the first candidate. Try to disprove a bound by the sector's total phase budget using two- and three-level sequences of noncommuting rotations and unused levels. Compare the relaxation that keeps only an individual speed bound with the one using both squared speeds. Use analytic estimates or rigorous interval certificates if a bound survives. Identify all equality cases including zero total, rare high sectors and spill.
2. Test ordered matrix exponentials, an independent direct update, random piecewise-constant controls and explicit equality examples. Use 2, 3 and held-out 5 storage dimensions, both fractional and projector spectra, seed 4620. Check amplitudes to $10^{-9}$. Any pointwise violation larger than $10^{-9}$ rejects the proposed inequality. Bounds on the continuum require proof. Seek a counterexample when conserved-sector dynamics is removed. Do not confuse individual-time observables with a classical joint history.
3. For ideal versus a specified 10% component with total twice target balanced by a 10% blank, compare stationary and moving alternatives. Use one local shifted projection against the ideal with .0002 absolute probability bias. Require .01 directional errors per model. Do not attribute this contrast to a fundamental failure of quantum mechanics.

## Queries

~~~text
1 time dependent Margolus Levitin bound counterexample positive Hamiltonian instantaneous energy eigenvalue ground state speed limit time dependent commuting
2 site:arxiv.org time-dependent Margolus Levitin quantum speed limit counterexamples arbitrary Hamiltonian noncommuting positive time varying bound 2026
3 site:arxiv.org time ordered exponential relative phase quantum speed limit generator nonnegative bounded constant spectral diameter integrated time sector expectation Ramsey
4 site:arxiv.org quantum speed limits positive bounded generators sum Hamiltonians distinguishability time independent conserved total energy complementary evolution unitary oracle phase adversary bound
5 site:arxiv.org geometry unitary spectral arc Thompson inequality product exponentials eigenvalue angle positive Hamiltonian ordered propagator time dependent eigenphase constraints
6 site:arxiv.org multiple Hamiltonian quantum query complexity time optimal discrimination one bit continuous oracles angular distance positive phase Hamiltonian lower bound adversary dual method
7 site:arxiv.org geometry spherical curves complex phase weighted overlapping geodesic angles phase energy ensemble two simultaneous gates sum speed limit
8 site:arxiv.org Margolus-Levitin bound positive time dependent Hamiltonian operator energy constraints expectation value upper speed limit contradiction counterexample integrated action 2026
9 site:arxiv.org noncommuting bounded Hamiltonians time energy concentration numerical range angular speed limit operator norm unitary positive spectrum common upper bound quantum control
10 site:arxiv.org certifying whole path energy noncommuting generators dwell time energy uncertainty physical clocks quantum measurement positive delays
11 site:arxiv.org time-dependent Margolus Levitin quantum speed limit counterexample stronger assumptions Andersson Hörnedal charging generalizations 2025 2026 follow-up
12 site:arxiv.org two phase hypothesis energy budget conserved total commuting sectors unitary distinguishability oracle action continuous time lower bound sum probabilities
13 site:arxiv.org direct sum sectors quantum speed limit mixed state mean energy maximum energy band width geometric distance numerical range survival amplitude
14 site:arxiv.org time ordered product positive Hermitian matrices unitary phases eigenvalue angle spectral spread entangling gates optimal Hamiltonian quantum control
15 site:arxiv.org moving clock relative phase energy shift complementary controls state transfer time cost inverse certification isometry positive generator
~~~
