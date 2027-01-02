# 80R · Can finitely many last signs rule out a right-angle cap?

1 January 2027 UTC · [Source 61d717dd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/61d717dd48e598ee76a1566cc7cf93012817fb08) · [Plan](../RESEARCH_PLAN.md)

## Prior work and limits

[80Q](freeaxis.md) uses every last direction to determine a disk. Seek a finite inequality from frequencies alone that excludes $d(x,x')\le90^\circ$ even with full preparation information. The input distribution and both sign responses remain fixed. Focus on a rare but positive first branch. Do not infer unobserved intersections by multiplying marginal probabilities.

* [Gautier and Kitamura, §3, Assumption 3.1 and identification argument](https://arxiv.org/pdf/0907.2451#page=6), use the hemisphere transform with support conditions for random coefficient choice. [32F](../Receivers/hemisphere-proof.md) treats the continuum pure distribution. Here there may be only a few observed marginals.
* [Tests against noncontextual models with measurement disturbances, PRA (2013)](https://doi.org/10.1103/PhysRevA.87.050101), [Eq. (1) and discussion on p. 3](https://arxiv.org/pdf/1303.3837#page=3), and [Wilde and Mizel, Foundations of Physics](https://doi.org/10.1007/s10701-011-9598-4), [p. 2](https://arxiv.org/pdf/1001.1777#page=2), concern operational disturbance and temporal tests. A hidden angular limit with a freely updated post-state is a separate assumption.
* [Marginal and dependence uncertainty, arXiv version, Theorem 2.3](https://arxiv.org/pdf/1709.00641#page=6) gives a related optimization duality. [Measurement incompatibility and quantum steering via linear programming, Quantum (2026)](https://doi.org/10.22331/q-2026-06-19-2141), [program (9), Theorem 1](https://arxiv.org/pdf/2506.03045#page=8), concerns polytope approximation in a different measurement class. A pointwise linear inequality on signs avoids a continuum distribution reconstruction. These methods are prior work.
* Searched nearby literature in sequential measurements, polytope methods, estimation from halfspaces, geometric bounds and finite tests. Limited open search, no exact right-angle witness found. Neither completeness nor priority asserted.

## Planned search and check

Take $s$ near the negative of the reported pole $n$. A disk wedge of adverse output directions can only be reached from a restricted latitude tail of input arrows. Try bounded signed combinations of observed last outcomes to force enough weight in the wedge. Begin with one or two projection bounds. Search symmetric menus, varying the latitude threshold, preparation angle and final tests as design variables. Optimize before any hardware data, logging failed families. All numerical searches are exploratory. For a retained certificate, give a continuum proof or exact cell enumeration including boundaries. Insufficient sampled directions are not a proof. Thinning or dropping rare branches is forbidden in a proposed experiment.

Compare with the projector formula and unrestricted redraw. Validate a chosen design on simulated held-out directions and by a distinct numerical realization, seed 80018 and at least 200,000 conditional draws, probability tolerance .006. Include a broken detector or inadequate menu. Report calibration sensitivity and count **launched** trials for a prospective single fixed test if a gap survives. If a small design fails, state what its failure establishes and search for a more useful restricted comparison.

## Search log

~~~text
site:arxiv.org finite sequential qubit measurement inequalities angular disturbance Lüders rank one hidden sign sphere prepare and measure contextuality hemisphere cosine
site:arxiv.org "Kochen-Specker model" finite measurements disturbance hemisphere angular lower bound ontic transition cosine draw qubit steering unequal outcomes
site:arxiv.org prepare and measure qubit "disturbance" "invasiveness" finite inequalities ontological models sequential state independent lower bounds classical memory LP
site:arxiv.org finite directions geometric inequalities ontological model measurement disturbance hemisphere cosine hidden motion prepare measure steering Werner state sphere finite polytope
site:arxiv.org "hemispherical transform" inverse estimator probability spherical lune finite sample hemisphere measurements hemispherical integral Rubin
site:arxiv.org "qubit" sequential measurement noncontextuality inequalities projective measurement disturbance temporal nonclassicality hidden memory optimal transport steering support function
site:arxiv.org causal interference noninvasive invasiveness lower bound intervention disturbance "temporal" quantum correlations finite tests Leggett Garg probability change
site:arxiv.org sphere half space sign approximation wedge intersection two halfspaces sum of halfspaces ReLU hemisphere indicator convex angle
site:arxiv.org prepare measure bounded angular perturbation hidden simplex steering LP inequalities qubit sequential classical measurement disturbance lower bound
site:arxiv.org hidden variable models geometric Bell inequalities finite axis sphere measurement dependence single qubit memory projective correlations disturbance 2026
site:arxiv.org "clumsiness" experimental measurement disturbance allowed signalling in time finite invasiveness one qubit angle protocol
site:arxiv.org macroscopic realism "finite" "invasiveness" sign thresholds contextuality inequality measurements temporal correlations middle measurement Leggett Garg 2026
site:arxiv.org inferring multivariate probabilities from finite half space marginals robust probability bounds LP tomography optimal transport dual superhedging polytope
site:arxiv.org "linear programming" "hemisphere" EPR steering hidden state polytope finite measurements qubit sign inequalities projective
site:arxiv.org "probability" "halfspaces" upper bounds marginal half-plane linear programming robust finance digital basket options Fréchet constraints piecewise linear hedging
site:arxiv.org "Cramér-Wold" probability finite projections halfspaces wedge support reconstruction distribution linear program random coefficients Gautier
site:arxiv.org "quantum measurement" minimum disturbance ontological model invasive Leggett Garg projective "state update" single qubit finite temporal Bell inequalities 2025
site:arxiv.org "hemisphere" qubit contextuality inequality measurement disturbance simultaneous violations finite angles joint probabilities steering hidden variable distribution
site:arxiv.org numerical quantum steering polytope measurements finite settings inequality optimal linear program semidefinite dual hidden state 2025
~~~
