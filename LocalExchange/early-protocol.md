# 60F · How many receipts can already exceed the step at an early time?

31 December 2026 UTC · [Source 5e2f9e20](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5e2f9e20b7ef12b66886c99b6ff03f36abd78035) · [Plan](../RESEARCH_PLAN.md)

## Claim to try to disprove

With the width $W$ and single-step cap of [60E](fastest.md), does $\sin^4(Wt/4)$ bound the probability above $\Delta$ throughout $0\le Wt\le2\pi$, even without eventual perfect transfer? Seek a shortest proof by best affine approximation to a circular arc. Check whether saturation at one interior time fixes the orbit. Allow a calibrated error in the step restriction. The physical detector has the same threshold on every launch.

## Screen

- The curve itself is a special case of [Christandl et al. Eqs. 14–15](https://arxiv.org/pdf/quant-ph/0309131#page=3) on three sites. [Song Proposition 3.2](https://arxiv.org/pdf/2609.23633#page=8) concerns perfect transfer. [Martinez-Azcona et al. Eq. 4](https://arxiv.org/pdf/2610.03883#page=2), preprint, bound an individual Krylov amplitude by the product of Lanczos coefficients times $t^n/n!$. Here the comparator is a sum over the whole remote subspace at fixed width.
- [Albeverio and Motovilov, Theorem 3.6 and Eq. 3.16](https://arxiv.org/pdf/2111.05677), [J. Phys. A](https://doi.org/10.1088/1751-8121/ac6bcf), control angles between evolving subspaces. [Ness, Alberti and Sagi](https://doi.org/10.1103/PhysRevLett.129.140403) bound departure from the initial ray with bounded spectrum. A state beyond one energy step is also orthogonal to the first derivative.
- [Benzi and Simoncini, Theorem 4.2](https://arxiv.org/pdf/1501.07376#page=6), manuscript, bound matrix entries for banded exponential decay. [Jawecki and Singh, Proposition 2.1](https://arxiv.org/pdf/2312.13809#page=7), manuscript, study unitary rational approximants. Here the trial function is an unconstrained complex affine polynomial. Searches found no verified exact match in accessible sources. Non-discovery proves no priority.

## Tests

At multiple normalized times optimize spectral weights and frequencies independently of the proposed value and propagate finite complex generators. Reject on any excess above $10^{-9}$ or a failed attaining example. Refine the arc and time grids separately. Try an asymmetric spectrum, fixed width with more frequencies, a held-out high-dimensional example, a direct jump and an overly late stop. Check a one-sided finite-sample test at $Wt=\pi$, with timing, width and leakage calibration.

## Search log

~~~text
"best linear approximation" "complex exponential" uniform norm real interval exp ix Chebyshev minimax Wassilijew polynomials degree one
best uniform polynomial approximation exp(i omega x) imaginary axis interval degree 1 linear function complex-valued approximation sine cosine error sin squared
site:arxiv.org degree one best polynomial approximation imaginary exponential uniform error imaginary axis approximation Jawecki exponential unitary
site:arxiv.org time optimal three level quantum system bandwidth maximum probability amplitude perfect transfer two hops sin^4 quantum speed limit forbidden transition orthogonality Hamiltonian
site:arxiv.org "quantum speed limit" survival probability zero Hamiltonian matrix element forbidden orthogonal target Krylov short time optimal bound sine squared bandwidth
site:arxiv.org quantum state transfer maximum probability sin fourth second neighbour amplitude bipartite graph distance bound spectral diameter sin squared
site:arxiv.org sharp Krylov complexity escape probability subspace bandwidth cosine sin^4 speed limit Krylov space bound state distance hierarchy Lanczos
site:arxiv.org "quantum speed limit" spectral range subspace survival angle bandwidth maximal angle Mandelstam Tamm leakage bound projector
site:arxiv.org three site chain fractional state transfer bounds second neighbor quantum speed limit transition fidelity sin fourth time evolution bounded spectrum
site:arxiv.org sharp inequality f(A) off-diagonal entries distance polynomial best approximation Hermitian Benzi Golub decay bound graph sparse matrices interval spectrum
site:arxiv.org tight uniform bound departure initial subspace Krylov energy distribution quantum speed capacity leakage spectral width states "angle"
~~~
