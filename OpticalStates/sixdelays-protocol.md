# 58G · Can six delays carry the six pair records?

31 December 2026 UTC · [Source 41ba56b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/41ba56bcffe2986108bcb8d1d03545c7a80fb886) · [Plan](../RESEARCH_PLAN.md)

## Question and observable

In the unresolved-mode model of [58F](returnmodes.md), supply the same normalized wave at delays $0,\tau,\ldots,5\tau$, with distinct prescribed output pairs. Work in action norm and price mean frequency in cycles per step above a known lower edge. Test a fixed isometry with a half-power cap at each port. No periodicity is assumed. Compare against stationary optics with complete time integration. Remove the cap as a control. A fixed clocked mode sorter counts as a supplied timing reference.

## Closest prior results

- [Margolus & Levitin, Physica D 120 (1998), §2.2 Eqs. 14–17](https://arxiv.org/pdf/quant-ph/9710043#page=6) exhibit the equally spaced uniform clock and its mean energy. [Margolus, arXiv:2111.00297, Props. 4–7, Eq. 13 and discussion near Eq. 19](https://arxiv.org/pdf/2111.00297#page=4) treats multiple orthogonal states and widths, including portions of evolution. [Nair et al., PRA 86 (2012), Thm. 2](https://arxiv.org/pdf/1206.0673#page=5) treat cyclic optical phases with integer orders. Credit the orthogonal clock result as prior. [55M](oneorder-proof.md) uses a three-state absolute-frequency inequality. Seek a short proof valid on the positive half-line and a quantitative link from **pair powers** to that clock. A single exit label is shared by several delays.
- [Raymer & Banaszek, Optics Express 28 (2020), Fig. 1 and accompanying text](https://arxiv.org/pdf/2008.09280#page=2) distinguish stationary spectral filtering from temporally selective operations. The comparison here keeps the entire gate. Arbitrary isometries are mathematical limits, with no claim of passive realization.
- Screened indexed arXiv and web texts, including the later clock paper and the earlier works it discusses. Search for interpolation and state exclusion was incomplete. No priority claimed.

## Tests before implementation

Check a six-line spectrum, finite-width bands, perturbing line weights, mismatched labels and an ordinary time-invariant sorter. Test a nonorthogonal implementation after dropping the cap. Optimize the spectral mean independently with nonnegative weights on two meshes. Compare direct propagation to a trigonometric lower bound over off-grid frequencies. Target $10^{-9}$ for matrix identities and $10^{-7}$ for optimization residuals, separating discretization from solver error. Refute a universal cost by any valid cheaper field and measurement. Distinguish incident carrier, spectral edge, external clock and absolute action. The uncapped control need not optimize all possible permutations in this test.

## Queries

~~~text
1 site:arxiv.org Margolus Levitin distinct orthogonal states equal intervals minimum average energy N states time shift bandwidth quantum clock exact bound continuous spectrum
2 site:arxiv.org orthogonal equispaced time shifts minimum mean frequency distinguishable states Hermite interpolation Vaaler trigonometric minorant sawtooth quantum speed limit clock equal spacing Margolus
3 site:arxiv.org passive stationary linear optical time bin discrimination interleaver no active switches orthogonal temporal modes bandwidth temporal mode sorting quantum pulse gate
4 site:arxiv.org time covariant measurement state discrimination energy bound quantum clocks multiple ticks frequency uniform spectrum perfect distinguishability 2025 2026
5 site:arxiv.org equiangular frames POVM perfect discrimination pair outcomes non orthogonal quantum multislat time shifts pure state exclusion unambiguous subset state identification compatibility
6 site:arxiv.org Norman Margolus number distinct states equal separation minimum energy N distinct spectrum finite classical periodic evolution N-1 N
7 site:arxiv.org 'Vaaler' minorant sawtooth function extremal Fourier series fractional part trigonometric polynomial Fejer kernel interpolation
8 site:arxiv.org 'Margolus' 'orthogonal' 'equally spaced' quantum speed limit N orthogonal states bound non periodic theorem multi-state 2026
9 site:arxiv.org 'uniform' 'pure states' Gram matrix states with prescribed measurement probabilities positive semidefinite matrix sum overlap perfect anti-distinguishability list quantum discrimination edge states
10 site:arxiv.org Margolus multi state speed limit orthogonal states minimum energy trigonometric polynomial proof equally spaced time Hermite interpolation 2026 2025
11 site:arxiv.org optical time phase discrimination N symmetric pure states Nair mean energy phase detection Theorem
~~~
