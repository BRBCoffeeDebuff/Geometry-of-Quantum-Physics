# 60B · What is the sharpest receipt bound given a wave history and a maximum step?

31 December 2026 UTC · [Source ad0848b5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ad0848b5aa62bfb72c5a8b1d4c8b41ef13f7891c) · [Plan](../RESEARCH_PLAN.md)

## Claim under review

Take a pure launch, an autonomous finite contact, positive receiver energy initially zero, a calibrated step limit $\Delta$, an optional bare energy budget $B$, and the full complex overlap function. Is there a device that maximizes **every** receipt tail at **every** time among devices with those data? Allow arbitrary finite multiplicities. Compare a spectral polynomial approximation with ordinary evolution in the full contact. No new law of probabilities.

## Prior screen

- [Parker et al., PRX 9, 041017](https://doi.org/10.1103/PhysRevX.9.041017), [Eqs. 28, 33 and Appendix E, E1–E8](https://arxiv.org/pdf/1812.08657#page=27) are the direct predecessor. Their projector inequality E5 already bounds all tails given the subspace containment E1. Credit the main argument to them. They use operator vectors, a Liouvillian, cap $M$ and initial support through $M$. A nonzero initial value requires care at index zero. Here impose an exactly empty receiver. Check the sharp coefficient, physical attainability with finite budget and exact residual from a return experiment.
- Forward check [Rabinovici et al., Eq. 129 and following discussion](https://arxiv.org/pdf/2507.06286#page=36), review preprint. [Balasubramanian et al., Theorem 1](https://arxiv.org/pdf/2202.06957#page=2), [PRD 106, 046007](https://doi.org/10.1103/PhysRevD.106.046007), compare short-time costs in ordered bases. That optimization fixes no physical exchange range. See also [60A's screen](fork-protocol.md) for Gyhm et al. on power and perfect transfer on aligned chains. Indexed full texts where accessible, no claim of priority.

## Failure tests

Reject for any positive tail excess above $10^{-9}$ under the assumptions, or a mismatch on a proposed simultaneous maximizer. Check exact thresholds including the empty port and budget, noncommuting physical and chain indices, a degenerate receiver and a held-out complex contact. Compare full matrix exponentiation, constrained polynomial least squares in the launch spectrum and a tridiagonal recurrence. Change the time grid independently of algebraic errors. Deliberately allow a jump larger than the calibrated cap. Count all launches. A classical analogue reads normalized intensities, a quantum instrument measures receiver energy on repeated preparations.

## Search log

~~~text
site:arxiv.org Krylov complexity bound physical observables banded hamiltonian graph distance spread cumulative distribution majorization operator size
site:arxiv.org quantum batteries energy charging bound Krylov complexity power quantum walk locality physical observables Krylov subspace bounds energy distribution
site:arxiv.org spread complexity majorization cumulative probability Krylov basis concentration Balasubramanian basis minimality index
site:arxiv.org matrix functions decay graph distance Krylov best polynomial approximation exp hamiltonian spectral measure subspace tail
site:arxiv.org Krylov quantum speed limit energy transfer Fock space distance Hamming operator size upper bound Krylov complexity nearest neighbour
site:arxiv.org 'Krylov complexity' bounds expectation observable bandwidth physical basis average distance transport computational complexity lower bound
site:arxiv.org universal operator growth 'q-complexity' bound K-complexity projectors finite bandwidth theorem operator sizes Parker Cao
site:arxiv.org 'Krylov' 'q-complexity' upper bound probability distribution Parker Krylov operator size complexity quantum walks
site:arxiv.org krylov complexity bounds “Q-complexity” quantum state battery probabilities hierarchy expectation inequality distribution size bound
"q-complexity" "Parker" bound distribution Krylov complexity Liouvillian projectors q complexity inequality extension rigorous
site:arxiv.org Krylov bound operator size complexity Parker appendix E q complexities distribution K complexity tail bound q operator revisited
site:arxiv.org Krylov complexity maximum transport distance bound 'operator size' distribution Pauli weight bound Parker 2026
~~~
