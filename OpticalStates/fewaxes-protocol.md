# 44O · Finite angular settings for the classical record bound

30 December 2026 UTC · [Source 14460bd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/14460bd32e4a09a4a1be533fbd70b549638ae53b) · [Plan](../RESEARCH_PLAN.md)

## Scope and nearest work

[44N](contrastcost-proof.md) gives a continuous family of lower bounds. Ask for a certified finite set of preparations and analyzers reproducing the ordinary qubit probabilities whose required mutual information exceeds 1.238 bits. Seek a checkable formula and a finite example at one bit using far fewer directions. Keep the input prior explicit. Do not infer a one-shot code.

* [Montina and Wolf, Fig. 2 and pp. 11–12](https://arxiv.org/pdf/1512.03257#page=11), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.93.042315), report approximately 1.238 bits as a lower bound from a nonplanar collection of directions. The task is to give a finite proof route with quantitative error. Resource comparisons require care because the number of directions can be much larger.
* [Hirsch et al., pp. 4–5](https://arxiv.org/pdf/1609.06114#page=4), [Quantum](https://doi.org/10.22331/q-2017-04-25-3), and [inner approximation factor, p. 7](https://arxiv.org/pdf/2506.03045#page=7), [Quantum](https://doi.org/10.22331/q-2026-06-19-2141), cover finite polytopes and mixtures of directions. Compare the [prepare-and-measure study, §III](https://arxiv.org/pdf/2603.01255#page=3), preprint consulted. Alphabet and average code costs differ from the mutual information minimized here.
* Also searched angular rounding, positive kernels, Grothendieck problems, steering and subsequent simulation research. The power-series positivity of kernels and shrinking an inner ball are standard. Access limited on some journal sources. No priority claim. The particular comparison uses the **same** finite rounding on the two sides and asks whether averaging angular alignment gives a stronger certificate than pointwise containment.

## Frozen checks

1. Compare interpolation inside a polytope to rounding the preparation and analyzer by the same rule in the bounded score of 44N. Include anisotropy and identify what fails with unequal rules. Seek a direct elementary estimate with known constants for an equal angular grid. Include equal-area cells as a control. Check information for the actual induced finite prior, then distinguish capacity.
2. Use a grid of $n$ polar rows and $2n$ longitudes. Include $n=4,8,16,32$ and refinement. Test $n=32$ against the reported 1.238 value. Compare angle bounds, direct mean integration and a separate stochastic score calculation. Independent deterministic tolerance $10^{-8}$ on resolved identities. Retain failures of coarse grids.
3. Set one decision at $n=8$ using the bounded sphere kernel $r=.98$ against at most one classical bit, bias .002 probability, size and miss at most .01. If the certificate is insufficient report that. All other meshes and tilts are exploratory. No observed data.

## Queries

~~~text
1 site:arxiv.org classical simulation qubit polytope shrinking factor projective measurements finite directions Werner states Hirsch Bowles Cavalcanti Cosmo Alg quantum preparation measurement inscribed sphere
2 site:arxiv.org depolarizing noisy channel approximate any measurement using finite polytope preparation measurement separately shrinking factor qubit both Bloch sphere polyhedron simulation classical channels
3 site:arxiv.org classical communication cost exact simulation qubit channel Montina lower bound finite classical simulation 1.238 projective measurements high number sphere inner polytope Werner icosahedron
4 site:arxiv.org asymptotic communication complexity 1.238 bits Montina qubit finite projective measurements axes lower bound exact inner approximation classical cost channel
5 site:arxiv.org discretizing unit sphere qubit shrinking factor Bloch sphere regular geodesic subdivided icosahedron polytope inradius local hidden state LHV simulation lower bounds
6 site:arxiv.org Werner state local model projective measurement polytope shrinking factor icosahedron Bowles Hirsch Quintino 2025 simulation SDP quantum steering finite
7 site:arxiv.org projective measurements prepare measure quantum shared randomness classical channel exact capacity cost qubit inner sphere polytope lower bound 2026
8 site:arxiv.org positive kernel rounding sphere quantization Grothendieck harmonic nonnegative coefficients finite dimension Bell inequalities rank one rounding Briet Regev Krivine
9 site:arxiv.org qubit discretization sphere average alignment shrinking factors shared rotations correlations Grothendieck dimension finite polytope Werner local models better bounds
10 site:arxiv.org distance spherical codes discrete convolutions Grothendieck constant rank rounding positive semidefinite Schoenberg Krivine spherical harmonics integral average success
11 site:arxiv.org discretize Bloch sphere projective directions classical simulation communication complexity lower bounds shared axes capacity cos classical Monte Carlo prepare measure quantum roundings
12 site:arxiv.org finite witness mutual information prepare measure Depolarizing asymptotic communication complexity sphere shared randomness finite qubit classical cost Montina numerical discrete game
~~~
