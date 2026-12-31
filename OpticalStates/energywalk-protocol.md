# 53U · How long can a finite drive imitate a common phase?

30 December 2026 UTC · [Source c68ac36](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c68ac36145aa0f95a57a1160588cf11148e1ea7a) · [Plan](../RESEARCH_PLAN.md)

## Question and frozen comparisons

Use the [nine tones](gateclock-target.csv) and [53T common phase average](morepulses-proof.md). One known-frequency photon arrives on each use. Let every shift in tone be paid for by a single drive, initially a definite $J$ steps above its lower edge and $H$ below its upper edge. No further energy store, corrections to emitted light, or dropped pulses. Total energy is conserved at each step. Allow energy-dependent unitaries and, for the best case at fixed length, a declared advance program or degenerate counter. Separate a single interaction usable forever.

Seek the least error for the **whole history**. Compare a record of all tones using total variation, the full quantum output using fidelity and trace distance, and a final-energy-only estimate. Test whether projecting and normalizing the target is optimal for both. Compare a real-time constrained wave construction to a paper conditioning argument. Distinguish energy fluctuations, energy consumption and the amount assigned to a photon. A standard prepared quantum train and a classical random sequence with these tone probabilities agree on the frequency record. The trace experiment requires coherent access within an energy sector.

## Screen before extending

* [Åberg, Eq. 1, half-infinite ladder and Appendix D](https://arxiv.org/pdf/1304.1060#page=18), [published](https://doi.org/10.1103/PhysRevLett.113.150402), [Vaccaro, Croke and Barnett, Eqs. 16–21](https://arxiv.org/pdf/1804.05154#page=6), [published](https://doi.org/10.1088/1751-8121/aac112), and [53S](twopulse-protocol.md) on shifts and correlated outputs. A shift rule can fail at the floor. [Collisional battery study, supplement S2–S3](https://arxiv.org/pdf/2105.01863#page=2), [published](https://doi.org/10.1103/PhysRevLett.127.100601), has a random walk with boundary corrections. Target here is the entire outgoing train under any allowed schedule.
* [Chetrite and Touchette Eq. 74](https://arxiv.org/pdf/1405.5157#page=18), [published](https://doi.org/10.1007/s00023-014-0375-8), describe changing a path law by endpoint weights. [Schön et al. Eq. 1](https://arxiv.org/pdf/quant-ph/0501096#page=1), [published](https://doi.org/10.1103/PhysRevLett.95.110503), give sequential isometries. [Exact holographic tensor networks §3](https://arxiv.org/pdf/1806.09626#page=3), [published](https://doi.org/10.22331/q-2021-09-21-546), encode walk heights. Random walks, conditioning, isometries, the trace norm and the state-overlap bound from projecting on a support are established tools.
* Selective manuscript and abstract search included repeated use, state approximation on a subspace, and finite-capacity batteries. No priority inference. The remaining comparison concerns the exact feasible output error in **three different metrics** with a running energy constraint and a common time origin.

## Tests

Use symmetric edges 2, 4, 8, 16 and a held-out asymmetric case $(J,H)=(3,7)$. Try a nearest-neighbor toy, zero shift, nonzero drift, a missing intermediate frequency and a single returning pair that crosses the edge. Enumerate small paths and propagate amplitudes stepwise, then check full output eigenspectra, normalization and overlap against the proposed limit within $10^{-9}$. For longer trains refine by exact integer recurrence and check a separate transition matrix, retaining boundary hits and reentries. Include the example of a fixed finite nonsaturating time budget and state a predeclared trial rule for the first forbidden excursion.

## Queries

~~~text
1 finite energy battery repeated catalytic coherence operation finite ladder random walk boundary quantum channel trace distance lifetime repeated phase reference
2 site:arxiv.org quantum battery repeated action energy conserving gate finite reservoir catalytic coherence lower bound energy buffer depletion coherence degradation stopping random walk
3 site:arxiv.org energy reference quantum phase coherence shift operations multiple copies repeated finite reservoir Vaccaro Bedkihal Aberg catalytic size correlations
4 site:arxiv.org coherent conditioned random walk path state preparation finite memory Doob transform postselection dynamics MPS bounded height random walk Motzkin
5 site:arxiv.org quantum finite energy reference ladder reuse battery quantum clocks degradation repeated gates energy conserving finite battery repeated operations 2026
6 site:arxiv.org trace distance nearest density operator supported subspace block diagonal cq state partial smoothing projection pure state trace norm minimization fixed support
7 site:arxiv.org finite battery size achievable coherent work extraction energy fluctuations walk probability hitting time boundary quantum thermodynamics
8 site:arxiv.org coherent states finite reservoir multiple use implementation unitaries resource battery capacity repeated operations energy conservation Chiribella accumulating energy requirement 2025 2026
9 site:arxiv.org finite quantum ladder battery random walk energy conservation coherent heat engine boundary finite capacity drift diffusion
10 site:arxiv.org conditioned random walk killed at boundary quasi stationary Doob h transform finite horizon conditioning Chetrite Touchette canonical path measure
11 site:arxiv.org sequential generation of entangled multiqubit states matrix product states Schön isometries symmetry U(1) ancilla sequential generation total magnetization
12 site:arxiv.org optimization trace distance density matrix subspace compression gentle measurement lemma exact projector approximation trace norm smoothing fidelity normalized projection
13 site:arxiv.org Aberg catalytic coherence path probabilities random walk lower boundary repeated source qubits constraints energy conserving reservoir repeated pulses full correlations
14 site:arxiv.org Motzkin paths matrix product exact sequential quantum state height cutoff fidelity random walk event approximation Motzkin spin chains finite dimension tensor network
15 site:arxiv.org finite reservoir coherence repeated quantum gate batteries Choi error minimum battery size energy resource repeated gates autonomous loss boundary shift operator
16 site:arxiv.org trace distance closest positive density operator normalized onto projector subspace information projection gentle truncation trace norm SDP smoothing pure state classical quantum block
17 site:arxiv.org random walks in strip energy conservation quantum process coherent phase shifts first passage probabilities atom cavity walk ancilla coherent energy source finite battery 2026
18 site:arxiv.org post selection normalized projection gentle measurement trace distance compressing state support closest state trace norm subspace pinching
19 site:arxiv.org finite reference sequential implementation coherence repeated gates finite ladder 'catalytic' 2026 clock duty energy conservation
~~~
