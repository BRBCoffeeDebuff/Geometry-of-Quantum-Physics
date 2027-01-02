# 58H · What do the same meters read between the six delays?

31 December 2026 UTC · [Source de53ae7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/de53ae74eaa0c385c627b1862fa616a63cfbef66) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Keep the [six-delay conditions](sixdelays-proof.md) including the half-power cap. At the least frequency budget, predict all four readings for every delay using only the six prescribed labels. Compare different label orders. Decide if a continuously random arrival can still produce exact pairs at any budget. Seek a bound on a visible intermediate reading under small calibration error, jitter and frequency excess. Compare an engineered linear sorter and the same one-particle evolution, distinguishing power from single-event probabilities.

## Nearest results

- [Margolus, arXiv:2111.00297, Appendix A, Eqs. A1–A4](https://arxiv.org/pdf/2111.00297#page=11) gives the periodic sinc interpolation of vector states. [Bužek, Derka & Massar, PRL 82, 2207 (1999)](https://doi.org/10.1103/PhysRevLett.82.2207) studies quantum clock readings and error costs. Adopt the standard Fourier clock. The question is what six grouped, overlapping pairs fix about separate integrated powers.
- [Hegerfeldt, theorem, Eqs. 1–4](https://arxiv.org/pdf/quant-ph/9806036#page=2), [published chapter](https://doi.org/10.1007/BFb0106784), settles the exact zero-set question for each fixed positive effect with a semibounded generator. [51L, Eq. 2](clocklaw-proof.md) gives an integrated information bound. [Margolus & Levitin, Physica D 120, §2.1](https://arxiv.org/pdf/quant-ph/9710043#page=4) lower-bound the real part of a survival amplitude. Use the elementary estimate for finite resolution. No novelty claimed for any of these results. Screen limited to accessible web and arXiv texts, including follow-ups to the clock bound.
- A forced individual amount is an extra assumption in [58A](wholeframe.md). Here the instrument first reads a continuous wave and we retain every arrival. There is no identification with a count rule.

## Frozen comparison

Check propagation against interpolation and exact integration against quadrature with at least two orders. Treat all permutations of the six pairs as mathematical controls. Test off-grid delays, a positive-frequency perturbation, a sorter perturbation, broad bands and a negative-frequency failure. For finite errors preselect a midpoint window and an observable involving the low pair. Target $10^{-9}$ on exact matrix identities, track quadrature separately. A legal off-grid counterexample breaks uniqueness. A spectrum that violates the frequency budget cannot refute it.

## Queries

~~~text
1 site:arxiv.org positive energy quantum mechanics probability zero almost all times Hegerfeldt theorem localization analytic vectors zero intervals Privalov
2 site:arxiv.org Margolus clock interpolation equally spaced states probability sinc Dirichlet kernel orthogonal finite state cyclic cardinal sample time
3 site:arxiv.org quantum clock equally spaced Hamiltonian optimal clock timing distribution squared Dirichlet kernel phase estimation Fejer kernel arbitrary time Fourier basis
4 site:arxiv.org quantum speed limit stability near minimum energy orthogonal states spectral concentration near saturation Margolus Levitin
5 site:arxiv.org quantum clocks time-of-arrival energy spectrum nearly perfect discrimination robustness projection off grid cyclic clocks Parseval probability time average concentration
~~~
