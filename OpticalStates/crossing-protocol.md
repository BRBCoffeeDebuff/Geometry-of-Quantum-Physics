# 50P · Do crossing chords completely decide two-reader channel compatibility?

30 December 2026 UTC · [Source 6e6ada8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6e6ada8e4d50d489e184b2f2f74cd70faeb17d96) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Use one unknown planar input disk, two trusted real-plane qubit questions, positive normalized records, affine input dependence and separate projection laws as in [50O](oneslot-proof.md). For each pure phase calculate the interval of admissible missing $YY$ correlations. Interpolate the endpoint intervals along any chord. At the crossing of two chords, must the two interpolated intervals overlap? Test necessity **and sufficiency** for a common quantum channel. Seek the exact uniform interval enlargement needed if they fail.

## Prior work

[Helly's convex intersection theorem](https://encyclopediaofmath.org/wiki/Helly_theorem) and [Wąsowicz, Theorem 1 and Corollary 2](https://arxiv.org/pdf/0807.4061#page=3) ([published in Studia Mathematica 120, 1996](https://arxiv.org/abs/0807.4061)) supply the method for finite-dimensional selection, the latter on a line. [Pusey, Appendix D Theorem 1 and four-preparation analysis](https://arxiv.org/pdf/1506.04178#page=7) ([published](https://doi.org/10.1103/PhysRevA.98.022112)) uses relations between mixtures for preparation noncontextuality. Here the target is the existence of a channel, with just one inaccessible real correlation per input. [50N](phasecompletion-protocol.md) and [50O](oneslot-protocol.md) give the needed factorization and related steering results. No priority claim for the selection method. Citation searches are incomplete.

## Frozen comparison

Test the continuum claim without continuity assumptions on choices of hidden states. Distinguish passing a finite set from controlling the whole circle. For regular polygons compare exhaustive four-point intersections to a separately solved minimax linear program at $10^{-8}$. Refine grid and change its origin separately. Include a physical control and an abstract false shortcut using only diameters. Treat the enlargement as error in interval coordinates only. Do not interpret it automatically as trace distance or sampling tolerance.

## Queries

~~~text
1 affine sandwich theorem convex upper concave lower function existence affine selection interval generalized barycentric pairs four points Helly theorem convexity
2 site:arxiv.org affine selection multifunction compact convex interval affine sandwich theorem convex sets barycenter Edwards theorem pointwise constraints Helly dimension
3 site:arxiv.org qubit channel compatibility measurements joint measurability four states preparation equivalences 2x2 contextuality Pusey parity convex quadrilateral 4 preparation witness affine constraints
4 site:arxiv.org quantum channel extension partially specified states semidefinite cone quantum process tomography restricted measurements linear programming number input state witnesses 2026
5 site:arxiv.org simplex embedding 4 preparations two measurements affine hidden response intervals preparation contextuality theorem arbitrary qubit prepare measure operational equivalence four points 2025 2026
6 site:arxiv.org Helly affine selection convex sets hyperplane transversals parallel vertical segments Chebyshev approximation best uniform dual signed measures Radon points
7 site:arxiv.org preparation noncontextuality operational equivalences four qubit quadrilateral chords hidden degrees of freedom intervals contextuality tomographic completion 2026
8 site:arxiv.org unit disk affine sandwich theorem interval-valued affine selection four points Helly dimension Chebyshev approximation minimax equioscillation linear programming
~~~
