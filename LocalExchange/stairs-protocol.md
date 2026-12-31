# 62M · Can individually affordable copies trap the wave together?

31 December 2026 UTC · [Source 2eb86b27](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2eb86b27c97ff12dd48815d1cfb980c293603fca) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and screen

Extend [62L](step.md) to bits on bonds $1,\ldots,M$, each initially zero, each flipped only at its own link. The $j$th mark costs $D_j\ge0$. Test whether one matrix on the initial segment decides if all bits become readable together with probability approaching one. Compare the maximum common cost with the single cost at distance $M$.

* [Modified Coleman–Hepp model, Eqs. 3.1–3.2](https://arxiv.org/pdf/hep-th/9301116#page=8) already includes energy exchange with each of a line of two-level systems. That paper uses linear dispersion $cp$ and a position-dependent interaction. [Spin environments, Eq. 5](https://arxiv.org/pdf/1603.01916#page=2) address redundant information using a different interaction. Here propagation has a bounded band and crossing a bond flips one bit reversibly. [62K](marker-protocol.md) establishes priority of the link mechanism.
* The spectral tool is the standard half-line Birman–Schwinger test. [Ito and Jensen Eq. 2.7](https://arxiv.org/pdf/1612.01329#page=4) gives its threshold kernel. [Half-line Bargmann bound, Eqs. 5.1–5.2](https://arxiv.org/pdf/math-ph/0211015#page=10) already gives a sufficient weighted budget. We seek a readable joint failure example and the scaling for repeated marks, including necessity. The continuum triangular well is an ordinary Airy equation. These references are arXiv versions. A selective search cannot assign priority to the application or constants.

## Fixed test

Compare $M=2$ at common cost 0.34 in hopping units with each gate alone. Include a paid single bit plus one degenerate bit and larger arrays. Test finite energy counts by enlarging the tail, compare small complete spin spaces to the scalar model at time 60 and check the asymptotic coefficient separately at $M=8$ through 512. Require absolute errors below $10^{-8}$ for finite agreement and at most 1 percent relative difference in the scaled coefficient at 512. Include an intentionally short tail. The full spin solver never evaluates the spectral threshold.

For the joint mark and both one-cost controls, use 40,000 fresh preparations per setting at time 60. Estimate any missing bit by a joint binary read. Reject a calibrated finite prediction only for discrepancies above 0.015, allowing 0.003 systematic bias. Record small effects even if this resolution is insufficient. Ordinary propagation on a line with a staircase potential gives the wave comparison.

## Search log

~~~text
site:arxiv.org quantum measurement "spin chain" "energy" Coleman Hepp reflect particle multiple spins excited detector energy conservation finite mass AgBr
site:arxiv.org Feynman clock quantum computation hopping in linear potential Wannier Stark localization copying information energy cost memory bits
site:arxiv.org "triangular well" half line discrete linear potential bound states lattice Airy threshold critical depth truncated linear potential scattering
site:arxiv.org discrete Schrodinger operator half line critical coupling Birman Schwinger weighted Hardy best constant Green discrete inequality new 2026
site:arxiv.org finite triangular potential well Airy zero energy bound states half line linear potential cut off critical coupling threshold Bessel
site:arxiv.org quantum Darwinism multiple records energy cost redundancy copying environmental information spin chain detector scattering
site:arxiv.org AgBr macroscopic limit energy transfer spin flips modified Coleman Hepp particles Hamiltonian Nakazato Pascazio dissipative
site:arxiv.org "triangular" "Airy" one dimensional symmetric potential well bound states zero-energy odd solution critical potential
site:arxiv.org weighted Hardy inequality discrete chains discrete Bargmann half line number bound states Jacobi operator optimal constants
~~~
