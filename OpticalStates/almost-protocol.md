# 41C · Can a tiny extra disturbance evade the single-wave bound?

29 December 2026 UTC · [Source b3e1358](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b3e135839a5d6fb3e109d7de2582fb1ee67f52d2) · [Plan](../RESEARCH_PLAN.md)

## Screen

Retain [41A's open line](onepole.md), an arbitrary smooth determinant-one multiplication mixer and [41B's density readout](wavecount.md). Impose neither a period, a delay tolerance nor a cutoff on the drive. Look for an explicit bound on distance in **state** to a single ideal pulse from a lower bound on global departure and an upper bound on excess harmonic stretching. This is a new comparison to attempt, with no priority assertion.

* [Kulikov, Theorem 3.1, Eq. (3.1)](https://arxiv.org/pdf/2203.12349#page=6) bounds the hyperbolic area of the superlevel sets of a normalized Hardy function. [Gómez, Kalaj, Melentijević and Ramos, Theorem 1.4](https://arxiv.org/pdf/2411.16010#page=5) give quantitative concentration stability. These prior results address holomorphic functions on the disk. Check how far a scalar estimate goes for a matrix of crossing amplitudes. Use the standard Carleman disk inequality, also immediate from Cauchy–Schwarz on coefficients.
* [Optimal rank-one Hankel approximation, Theorems 3.1 and 3.4](https://arxiv.org/pdf/2004.11099#page=7) treats finite matrices. [Degree-one stability of half-harmonic maps, Theorem 1.3](https://arxiv.org/pdf/2107.08521#page=4) controls scalar degree. [41A screen](onepole-protocol.md) covers exact rank, fractional-linear pulses and the assumption on the determinant. The charged output directions of a matrix loop are unknown. Small error in a vacuum amplitude alone would not locate either orbital.
* [40Z](quiet-proof.md) uses a spectral gap, [40V](visible-proof.md) gives the action of a current on a particle-hole vector and [40Y](chargecost-proof.md) explains why the total density stays unexcited for a special-unitary mixer. Consider the first density harmonic after adapting the clock to the observed particle. Check separately contributions from states with two particles. Do not bound an unbounded operator by Hilbert-space proximity alone.
* Public preprints, published article versions where linked and selected abstracts. Search included approximate rational functions, concentration, near-optimal levitons and sharp functional inequalities. Incomplete coverage of later citations. No inference of a new theorem from search failure.

## Predeclared checks

1. Seek a uniform vanishing error in the 41B one-count ceiling for fixed finite $m$ as $p\to1$ and $\delta=S-p\to0$. Primary target $m=3$, $p\ge1-10^{-6}$, $0\le\delta\le10^{-6}$, ideal exactly-one rate below .70. Check $p=1$, a moving clock, two displaced pulses and more than one active transfer. Break determinant constancy with winding kept zero. Retain any useful weaker conclusion if the target fails.
2. Bound contraction of trace distance for the fixed measurement, including arbitrary low accepted frequencies. Compare the same conventional sea and a calibrated single bosonic input yielding one. One conditional exclusion at the .70 ceiling, with an alternative rate at least .95 and absolute mean error .01. Midpoint decision, one-sided Hoeffding size and miss below .01. Assess independently whether the calibration of the preparation could dominate.
3. Independently propagate polynomial loops with a nearly complete transfer, changes of basis and a weak second promotion. Compare an overlap from occupied determinants against a proof bound. Check projection onto constant anti-diagonals against an analytic disk integral. Vary clock width, temporal resolution, retained levels, dimension and defect separately. Seek $10^{-8}$ agreement for resolved checks. State which tests are examples and which are uniform. No physical trial data.

## Queries

~~~text
1 site:arxiv.org stability Carleman inequality Hardy Bergman disk Burbea inequality quantization coherent state normalized reproducing kernel extremizer H2 Bergman Carleman quantitative
2 site:arxiv.org quantitative stability Faber Krahn Hardy spaces wavelet reproducing kernel Carleman inequality unit disc sharp reverse Hölder analytic functions coherent states Wehrl
3 site:arxiv.org stability near Hankel rank one Hankel matrix Hilbert Schmidt norm approximation structured low rank best exponential discrete stability Kronecker Eckart
4 site:arxiv.org sharp quantitative stability Wehrl type entropy inequalities Hardy spaces Carleman Bergman Kulikov Frank contraction extremizer disk
5 site:arxiv.org stability half-harmonic maps matrix group harmonic maps degree one Blaschke rank one Hankel operators compact Lie groups SU(n) loops
6 site:arxiv.org stability nearly solutions exponential Cauchy functional equation positive real line L2 Pexider sharp inequality extremizers Carleman Hankel
7 site:arxiv.org sharp stability of Strichartz wave convolution exponential functions Cauchy Schwarz Hardy space Carleman inequality extremizers distance Laguerre
8 site:arxiv.org quantitative stability Carleman inequality Kulikov Hardy Hilbert unit disk near equality analytic function norm concentration H2 A4 rank one Hankel
9 site:arxiv.org free current algebra fermionic density particle hole Hankel approximate conformal modes near single pulse bosonization chiral general linear determinant SU(N) trace current
10 site:arxiv.org Kulikov stability inequalities contractive analyticity Hardy space coefficients level set reproducing kernels Bergman disk quantitative
11 site:arxiv.org rank one Hankel approximations stability rational low rank nehari AAK exponential best approximation projection perturbation discrete
~~~
