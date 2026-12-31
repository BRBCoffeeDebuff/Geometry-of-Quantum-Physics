# 59X · What survives when the first timestamp can be wrong?

31 December 2026 UTC · [Source 92a8813](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/92a8813901d6c950a0423a88bc63ef6768abc808) · [Plan](../RESEARCH_PLAN.md)

## Claim under test

Keep a single semibounded generator and one fixed projective inspection at every tick. The blank projection provides the post-inspection live state. At the first report read a date and charge any disagreement with the actual tick. Include silence. Neither persistence nor orthogonal first-event amplitudes at different dates are guaranteed. Can the observed fraction of correct first dates still lower bound mean energy above the floor? Check the role of the early window and the effect of invasive blank checks. Seek a bound with an explicit error dependence.

## Prior work

- [Friedman, Kessler and Barkai, Eqs. 3–7](https://arxiv.org/pdf/1603.02046#page=2), [J. Phys. A](https://doi.org/10.1088/1751-8121/aa5191), and [Grünbaum et al., Theorem 1](https://arxiv.org/abs/1202.3903), [CMP](https://doi.org/10.1007/s00220-012-1645-2), relate unitary orbits, projected survival and first returns. Our readout also contains a possibly inaccurate date. A monitored survival vector need not be the projection of an uninterrupted orbit.
- [Gell-Mann and Hartle, Eq. 3.15](https://arxiv.org/pdf/gr-qc/9509054#page=11), conference paper, discusses nesting records. [Boulebnane et al.](https://doi.org/10.1103/PhysRevLett.127.010502), abstract and Eq. 1, treat approximate nondemolition measurements. [Kawakubo and Koike, Definition 1](https://arxiv.org/pdf/1602.06082#page=3), [J. Phys. A](https://doi.org/10.1088/1751-8113/49/26/265201), treats distinguishability of countable states. Here the test is unconditional and uses first reports at fixed spacing. [59V](lastingdate-protocol.md) covers ideal clocks. Accessible papers and indexed searches only, no priority claim.

## Tests

Compare measured date success and silence to the actual generator on independent finite systems. Include a return from the report subspace, wrong labels, a fixed-label device, a moving external label as a broken control, and several time grids. Test small matrix identities to $10^{-8}$ and separate calibration, sampling and smoothing errors. Compare fixed-interval and growing-window limits.

## Queries

~~~text
1 site:arxiv.org approximate quantum nondemolition repeated measurement history stability persistent memory clock ticks register error accumulation noncommutative union bound quantum Zeno
2 site:arxiv.org unsharp quantum clocks tick register finite detection error accuracy robustness clock dimension autonomous first event time resolution operational reliability Woods
3 site:arxiv.org consistent histories approximate decoherence records persistence probabilities sequential measurements quantum clocks errors Gram matrix trace norm classical record
4 site:arxiv.org approximate repeatable measurement disturbance quantum instrumentation quantum objectivity spectrum broadcast record reliability imperfect measurement theorem 2026
5 site:arxiv.org unambiguous time discrimination covariant measurements inconclusive outcome clock phase state energy abstention success orthogonality finite time labels
6 site:arxiv.org quantum arrival renewal equation stroboscopic first detection amplitude relation return monitored evolution Kessler Barkai Friedman arrival time operators contraction
7 site:arxiv.org monitored quantum recurrence probability generating functions survival amplitudes operator renewal function spectral measures Grunbaum boundary unitary
8 site:arxiv.org first detection time stochastic quantum walk renewal equation past measurement memory Zeno energy band clock cost 2026
~~~
