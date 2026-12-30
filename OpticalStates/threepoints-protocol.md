# 43Y · Can one calibrated angle fix a binary probability law?

30 December 2026 UTC · [Source ee12a34](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ee12a34086fdee46f30f12ac9fd51ccf1d11a429) · [Plan](../RESEARCH_PLAN.md)

## Screen

Let $P(n,t)$ be a measured matched binary probability on the two-mode unit sphere. Consider the centered contrast $K=2P-1$ with self-match one and reciprocity. Ask whether a **mean** match rate at one angular separation, plus a consistency condition involving at most four settings, determines all other pairs. Try uniformly rotated trines (three directions $120^\circ$ apart) at the ordinary prediction $1/4$. There is no assumed output projector or covariance of the response.

* [Caves, Fuchs, Manne and Renes, §IV.B.1, (4.13) and following](https://arxiv.org/pdf/quant-ph/0306179#page=7), [Foundations of Physics](https://doi.org/10.1023/B:FOOP.0000019581.00318.a5), already prove that consistency on all trine measurements leaves only constant and linear harmonics. Their frame function is assigned directly to effects with a normalized three-way readout. [26S](../Fields/square-proof.md) estimates a related rotation gap for signed four-input mixtures. [35W](../OutcomeGeometry/gram-proof.md) uses full Euclidean compatibility of matched probability tables with separately calibrated one-input statistics. The remaining question is how little local consistency on **binary** tables suffices to force the trine identity, including a bound for imperfect averages.
* [The Grasshopper Problem on the Sphere, (14)–(16), (24)](https://arxiv.org/pdf/2603.08579#page=4), preprint, gives the fixed-angle Legendre expansion and the first-harmonic singlet bound in a different optimization over indicator sets. See the [earlier globe-hopping results](https://doi.org/10.1098/rspa.2020.0038) and [companion paper](https://arxiv.org/abs/2504.20953). [Wang, Lemma 2.1](https://arxiv.org/pdf/1803.00336#page=2) records the classical Bernstein bound. [Galley and Masanes, §3](https://doi.org/10.22331/q-2017-07-14-15) classify alternatives including higher spin under assumptions about pure states, transformations and effects. Check consistency of any counterexample as a table separately from a general physical theory.
* [Gehér, Theorem 1](https://doi.org/10.1093/imrn/rny100) and the qubit version cited as [Theorem 1.4 here](https://arxiv.org/pdf/2102.05780#page=2) concern bijections preserving a prescribed angle in both directions. No bijection is supplied here. [Chained Bell self-tests, Theorems 3–4](https://doi.org/10.1088/1367-2630/18/3/035013) use quantum correlations. This is a single laboratory. Public citation trails and indexed searches have incomplete coverage. The trine argument and fixed-angle spectral method are established prior work. No priority claim.

## Frozen comparison

1. Test a positive real Gram matrix of contrasts on each trine plus one arbitrary test direction. Look for the single inequality actually used. Reduce to three points if possible or give a continuous counterexample with antipodal complementarity. Check whether reciprocity, orientation averaging, sharpness and continuity matter. Derive an explicit mean-error bound including a tolerance for a defective inequality. Distinguish a finite bound from an exact theorem. Try a fifth harmonic and a higher tensor power as alternative geometric tables. Check for blind directions on a great circle alone.
2. Compare a direct sphere integration and an independent linear-algebra check on fresh trines, with refinement of the angular grids separate from randomized stress tests. Include nonlinear response and geometric counterexamples. Test the harmonic gap through degree 100 to $10^{-10}$ with an analytic tail proof. Hold out noncoplanar settings and a higher harmonic. Test a detector with missed events.
3. For the primary experimental comparison use a matched binary analyzer on a pair at $120^\circ$ with uniform independent rotations. Compare $1/4$ against $K(n,t)=(n\cdot t)^3$. Both laws can be implemented with conventional systems of different sizes. Use fresh launches, .01 size and miss, bias .1 of contrast. State what can be inferred when the geometric consistency of all four-point tables is untested.

## Queries

~~~text
1 site:arxiv.org binary transition probabilities Bloch sphere reconstruction Born rule positive definite functions Schoenberg Legendre expansion spin quantum bit antipodal
2 site:arxiv.org continuous Bell inequality spherical settings qubit self-test Legendre polynomials rotational average CHSH chained Bell sphere fixed angle correlations
3 site:arxiv.org sphere maps distance preserving one angle Wigner theorem angle between rays Gehér fixed quantum probability
4 site:arxiv.org spherical averaging operator eigenvalues Legendre second eigenvalue upper bound odd functions fixed angle S2 correlations Gegenbauer Schoenberg
5 Schoenberg sphere positive definite correlation functions Legendre polynomial bounds spin systems quantum qubit Born rule spherical triangle Bell inequality
6 site:arxiv.org Born rule distinguishability pure states transition probability spin half overlap symmetry group Gram matrix reconstruction Galley Masanes alternatives
7 site:arxiv.org inequality quantum correlations spherical cap equal angle maximize Legendre 1/2 Bell correlation sphere grasshopper
8 site:arxiv.org Grasshopper problem on the sphere spherical Bell upper bound Legendre harmonic coefficients spin antisymmetric antipodal Lawn Hall Kent correlations angle 2026
9 site:arxiv.org qubit alternatives possible transition probabilities odd Legendre polynomials spherical harmonics Galley Masanes spin factor 2024
10 site:arxiv.org Born rule quantum probability reconstruction spin 1/2 spherical harmonics matrix transition Legendre Schoenberg nonstandard probabilistic theory Gisin
11 site:arxiv.org continuous Bell spherical correlation self testing singlet fixed angle Legendre coefficients spherical convolution positive definite correlation kernel Tsirelson chained inequalities
12 site:arxiv.org Wigner theorem qubit single angle preservation maps sphere 60 degrees spherical distance Gehér sphere
13 site:arxiv.org Legendre polynomial bounds Hilb Bernstein inequality sharp uniform estimate l sine 0.5
14 site:arxiv.org trine frame function 3 quantum states qubit equilateral Born rule POVM Caves Fuchs Renes Rungta trine spherical harmonics
15 site:arxiv.org qubit quantum probability trine Gleason POVM four point positive Gram correlations Born rule stability
16 site:arxiv.org stability Gleason theorem qubit trine frame functions harmonic analysis approximate robust frame functions sphere orthogonal
17 site:arxiv.org Born rule transition probabilities qubit positivity Gram matrices finite local Euclidean submatrices small subsets trine theorem Gleason
18 site:arxiv.org Caves Fuchs Manne Renes trine restricted frame function only degree 1 harmonics stability 2025
~~~
