# 44C · Can the order of small-angle averaging matter?

30 December 2026 UTC · [Source 702a058](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/702a058e8601e9ae8116b9a1250c154359286047) · [Plan](../RESEARCH_PLAN.md)

## Screen

Keep the sphere and angular triangle inequality of [44B](localangle-proof.md). For reciprocal matched tests with perfect opposite settings, average the unconditional miss rate over all ordered input pairs separated by $\pi/N$ before any derivative. Try to infer a qubit law from near saturation at a sequence of finite spacings. Look for a quantitative estimate even at angles off this grid.

* [Wehner, Theorems 1–2](https://arxiv.org/pdf/quant-ph/0510076#page=3), [Physical Review A](https://doi.org/10.1103/PhysRevA.73.022110), uses a global real vector representation of quantum correlations to bound the chained Bell expression. [Šupić et al., Eqs. (3)–(6), Theorems 3–4](https://arxiv.org/pdf/1511.09220#page=4), [NJP](https://doi.org/10.1088/1367-2630/18/3/035013), and [subsequent robustness results](https://doi.org/10.1103/z4tp-mc5z) study bipartite quantum self-testing. For even chains our minimum score has this familiar comparison. No Bell locality or self-testing conclusion is sought. [Bloch sphere colourings, Theorem 1](https://doi.org/10.1103/PhysRevA.90.062124) and the [later angular expansions](https://arxiv.org/abs/2603.08579) concern particular correlation tables. We have single-laboratory matched tests and only angular triangle constraints.
* [Logaritsch and Spadaro, Theorem 0.1](https://arxiv.org/pdf/1112.0122#page=2), manuscript, on metric-valued Sobolev energy and [Davoli et al., Theorem 1.2](https://arxiv.org/pdf/2302.05653#page=3), manuscript, on nonlocal energies address related derivative limits. They motivate averaging differences before passing to a derivative. We need a finite-angle estimate, no assumed Sobolev regularity and a distortion test for measured probabilities. [43Y](threepoints-proof.md) includes a single-angle false positive. Searches of publicly accessible text and citations are incomplete and imply no priority.

## Frozen checks

1. Compare a random great semicircle split into $N$ parts with $N=3,4,6,12,24$ and unbounded $N$. Derive the minimum and a quantitative stability estimate if possible for $N\ge4$. Check whether exact saturation at one scale implies the full table. Test a missed or imperfect opposite calibration, a jump hidden from pointwise differentiation and a loss of continuity. Seek predictions at an arbitrary separation, in particular cosine $2/5$.
2. Independently minimize a finite chain of angular costs, including starts near endpoints, and compare direct three-dimensional rotations of nonlinear responses with any analytic bounds. Check a singular staircase with increasing resolution. Vary angular spacing and spatial resolution separately. Hold out $N=9$ and an anisotropic map. Target $10^{-8}$ in resolved finite optimizations. Retain deliberately failed controls.
3. Single prospective comparison at $N=6$ uses independent random ordered pairs and binary mismatch, comparing ideal response with the cube of the contrast implemented by three-copy parity. Use .01 size and miss, absolute total bias .1 of contrast. Report needed precision to infer a separate angle using the stability theorem. Do not identify this with a Bell experiment.

## Queries

~~~text
1 site:arxiv.org sphere antipodal metric energy rigidity average angular displacement random arc chained Bell quantum correlations π/n error bounds
2 site:arxiv.org chain Bell inequality cos pi n positive probabilities spherical metric angle self testing chained rigidity sum of adjacent distances minimum
3 site:arxiv.org harmonic sphere maps nonlocal energy difference quotients sphere convergence Bourgain Brezis Mironescu integral squared chord length nonlocal Poincare equality
4 site:arxiv.org metric geometry Sobolev Korevaar Schoen energy difference quotients slicing into curves sphere nonlocal maps antipodal rigidity lower bound
5 energy rigidity antipodal maps sphere metric Sobolev global deviation nonlocal sphere method of rotations Poincare
6 site:arxiv.org chained correlations Bell spherical angles random directions singlet antipodal probabilities grasshopper robustness finite distance fixed jump π/k 2026
7 site:arxiv.org lower bound twisted discrete chain unit spins arccos squared energy antipodal endpoints Poincare geometric rigidity
8 site:arxiv.org maximum quantum violation chained Bell inequalities Wehner Tsirelson Braunstein Caves angular correlation sum bound 2n cos
9 cycle elliptope Laurent positive semidefinite completion cycle graph metric polytope arccos triangle PSD correlation matrix Barrett Johnson graph arxiv
10 site:arxiv.org sphere metric equal-distance preserving transform angular distance homeomorphism Gehér Wigner fixed angle unit sphere selfadjoint Lipschitz
11 site:arxiv.org 'antipodal' 'Grasshopper' optimality hemisphere jumps single angle chained Bell qubit correlation robust 2025 2026
12 site:arxiv.org angle sum quantum chained inequalities self testing robust 2025 bipartite arcsine triangle condition
~~~
