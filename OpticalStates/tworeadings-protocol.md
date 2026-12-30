# 54B · How much of a round phase space can measured fringes reconstruct?

30 December 2026 UTC · [Source 1fa7d47](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1fa7d473b554d97f517045997cd49a6dcf2543ba) · [Plan](../RESEARCH_PLAN.md)

## Aim

[54A](fringeplane.md) assumed a full unit ball. Remove it. Allow arbitrary convex sets of normalized affine dimension at most two at each link, affine station operations and affine bounded final readings. Keep the [ten stations, twelve ticks and fixed reference](freshphase.md). No extra signal carrying earlier choices, common trial variable outside this state description or feedback. Seek a small list of individual **mean readings** which forces the complete table, operations in measured coordinates and inner and outer limits on the state sets. Check stability to bounded error. Break the conclusion with one extra coordinate if possible. The minimal dimension hypothesis itself needs testing.

## Closest precedents

* Linear inversion with reference preparations and measurements is established gate set tomography. [Blume-Kohout et al.](https://arxiv.org/abs/1310.4492), manuscript checked, and [Nielsen et al., §§3.1–3.2, Eqs. (34)–(35)](https://arxiv.org/pdf/2009.07301#page=12), [published](https://doi.org/10.22331/q-2021-10-05-557). The equivalent matrix interpolation step is [cross approximation, §I and Fig. 1](https://arxiv.org/pdf/2207.06397#page=2), manuscript checked. [Tensor cross approximation error, Theorem 4](https://arxiv.org/pdf/2207.04327#page=8), preprint version, concerns approximate rank and interpolation. We assume an exact affine dimension cap and ask about errors in reference means.
* [Mazurek et al., p. 8, duals of realized state and effect sets](https://arxiv.org/pdf/1710.05948#page=8), [published](https://doi.org/10.1103/PRXQuantum.2.020302), and [three-level follow-up, p. 13](https://arxiv.org/pdf/2108.05864#page=13), [published](https://doi.org/10.1103/PhysRevA.105.032204), already distinguish observed inner sets from compatible outer sets. [Data-driven inference, Theorems 1–2](https://arxiv.org/pdf/1812.08470#page=4), [published](https://doi.org/10.1103/PhysRevA.102.062407), studies device inference and gauge. See [the earlier polygon and self-testing search](fringeplane-protocol.md). This work applies those ideas to a chain of different local controls. The finite sparse design, its error budget and the hidden-state failure case are the comparison to check. Literature access was selective and no priority is inferred.

## Predeclared comparison

Classical coherent paths and an ideal qubit both give $y=\cos(2\pi\sum_i j_i/12-23\pi/12)$. At all-zero interior settings use two terminal settings 0 and 9 for each initial tick, plus all remaining terminal choices for initial ticks 0, 4, 8. For each single nonzero interior setting repeat the three initial and two terminal anchors. Hold out multiple nonzero interiors, especially the string starting 11, 1, 1, ending 11, with other positions zero. No fitted reference or unobservable probability conditioning.

Test exact recovery to $10^{-10}$ in arbitrary affine coordinates, held-out strings, bounded errors through 0.005, an extra coordinate and analytic convex bounds. Test the extreme polygon completions. Use an independent algebraic reconstruction and sequential propagation. A sparse check that fails to force the table in the stated dimension invalidates the claim. Include a one-sided or simultaneous 1% procedure with all launches retained.

## Queries

~~~text
1 gate set tomography linear inversion minimal fiducial states effects single layer circuits similarity transformation observable operator model spectral learning affine reconstruction prepare measure
2 generalized probabilistic theory finite data state effect spaces inner outer polytopes operational theory reconstruction tomography self consistency rank prepare measure disk cosine dimensions Mazurek
3 site:arxiv.org gate set tomography linear gate set tomography fiducial circuit inversion Gram LGST gauge transformations similarity
4 site:arxiv.org generalized probabilistic theories experimental bounds real inner and outer state and effect spaces dimension GPT tomography finite data effect polytope
5 site:arxiv.org quantum finite rank temporal behavior spectral learning Hankel submatrix reconstruction non stationary quantum process matrix product operator tensor train skeleton pivot robust cross interpolation
6 site:arxiv.org real quantum theory regular polygon prepare measure rotation minimal dimension planar operational tomography rank disk polygon arbitrary effects
7 site:arxiv.org progressive quantum process tomography multi gate protocols finite dimension adaptive tester operational state space tomography fiducial effects self test generalized probabilistic theory polygon shadow
8 site:arxiv.org hidden dimensions quantum mechanics violations operational tomography shortcuts higher dimension false rank GPT shadows projection Spekkens 2025 2026
9 site:arxiv.org robust gate set tomography error accumulation theory independent finite tomography gates similarity stability spectral reconstruction linear rank
10 site:arxiv.org tensor train cross interpolation error propagation maximum entry rank growth error accumulation sequential probability distributions tensor network tomography condition number
11 site:arxiv.org data driven inference range dual state space generalized probabilistic theory Dall'Arno ellipse minimal volume dimension self consistent tomography
~~~
