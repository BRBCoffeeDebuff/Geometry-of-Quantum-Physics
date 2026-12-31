# 50D · Could a single bit suffice on the early branch?

30 December 2026 UTC · [Source c417d4e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c417d4ed0985b8471c66ad5f4d81cb090d9b0d8b) · [Plan](../RESEARCH_PLAN.md)

## Narrow question

Use the unknown input, independent equatorial settings and central decoder of [50C](trinecut-proof.md). Keep the qubit with a preset probability $15/16$. Permit only two classical message values on the remaining branch. The branch flag is known. All classical data shared across the cut, including a setting-independent random seed specifying which early measurement was used, count toward the alphabet. Local private randomness is free. Test a single two-outcome early measurement, including biased effects and arbitrary postprocessing. Any generalization to a state-dependent branch must be justified separately.

## Prior comparisons

[Busch and Gudder, Theorem 4](https://arxiv.org/pdf/1303.6589#page=6), [published](https://doi.org/10.1023/A%3A1007573216122), give the maximal multiple of a ray projection below an effect. [Bounded classical communication, Theorem 3.1](https://arxiv.org/abs/2610.06722), preprint consulted, addresses a communication scenario. [Compatible radii, Proposition 3](https://doi.org/10.22331/q-2025-10-31-1902), and [50C's screen](trinecut-protocol.md) distinguish planar and spatial measurements. A binary parent cannot produce nonparallel sharp axes. Here a later qubit branch may supply most of each effect, so that fact alone is insufficient. Searches by strength, joint measurability, memory and classical alphabet cost include selected recent work. Priority unverified.

## Decision

For fixed classical axis upper-bound the mass that can be subtracted while keeping each late effect positive. Seek an exact obstructing setting in the orbit of the [50B perpendicular test](allcuts-proof.md) or another triple. Compare the formula with a direct convex optimization with angle refinement. Check phase rotation, tie cases and seed 5004. Require $10^{-10}$ effect agreement. If a bit works, give the conditional probabilities and a uniform proof. Countercheck by hiding an extra random setting from the accounting.

## Queries

~~~text
1 minimal classical alphabet binary message prior measurement qubit incompatibility weight fraction quantum memory postprocessing projective single axis simulable all planar measurements
2 site:arxiv.org incompatibility weight compression qubits minimal classical memory rank 1 projective decoding linear programming binary postprocessing simulation cost steering common subobservable
3 site:arxiv.org three outcome optimal planar POVM trine binary measurement compatibility radius optimal number of outcomes classical simulation average quantum dimension memory cost 2026
4 site:arxiv.org qubit POVM binary common component postprocess rank-one positive subtraction effects maximal lower bound shorted operator strength Busch effect along a ray
5 site:arxiv.org Lyapunov positive operators quantum effects operator strength quantum probability projection maximal coefficient decomposition shorted effects variance Busch Gudder
6 site:arxiv.org compatible measurements with limited shared randomness minimal classical dimension mother measurement outcomes cost 2026
7 "Effects as functions on projective Hilbert space" Busch Gudder strength theorem formula lambda effect strength inverse square root
8 site:arxiv.org "strength" effect projection Busch Gudder rank-one operator maximal strength Molnar geometric mean Hilbert
9 site:arxiv.org quantum measurement postprocessing order classical simulation parent POVM minimum number outcomes qubit compatible measurement 2026
~~~
