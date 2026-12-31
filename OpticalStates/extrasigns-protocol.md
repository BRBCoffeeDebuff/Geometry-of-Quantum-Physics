# 49Q · Does the finite obstruction survive extra sign changes?

30 December 2026 UTC · [Source db43127](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/db43127c4a74bfa953a5f4a849c22b96307b0d36) · [Plan](../RESEARCH_PLAN.md)

## Target and comparison

Remove the one-switch hypothesis of [49P](tangentbox-proof.md). First test its integer inequality on general deterministic assignments, then seek a constructive decomposition of the same finite auxiliary table using additional sign changes. Distinguish the 18-label subproblem from a full interpolation with external copies of the endpoints. Check all sign probabilities of the latter even if the restricted linear solver is already infeasible. The physical table at the vertices of an extrapolation has no operational status.

## Literature

The established tools include [Montina and Wolf, Sec. VI](https://arxiv.org/pdf/1609.06269#page=4), preprint version on computing distance to the local polytope with an oracle, [sparse recovery](https://arxiv.org/pdf/2001.11455#page=1), [published](https://doi.org/10.1103/PhysRevResearch.2.023198), and [symmetric multipartite decompositions](https://doi.org/10.1103/PhysRevA.109.022205). We also looked for one-sided formulations and follow-up work. The preprint [2612.17107](https://arxiv.org/abs/2612.17107) surfaced in search, with limited indexed access. [49P](tangentbox-protocol.md) covers the measurement interpolation. The question here is whether the special edited table remains feasible once signs may change several times. A failed search is not an originality claim.

## Decisions

Preserve the $6^\circ$ case and its rounded integer certificate, with $8^\circ$ and extra contacts as design controls. Test exact corner probabilities at shared endpoints and nearby independent angles, including duplicated settings. Search by sparse differences and additional deterministic strategies if warranted. Isolate an inequality on a small subset whenever possible. A rigorous rejection of arbitrary assignments needs a checked bound or an immediate negative probability. Floating solutions are exploratory, with $10^{-8}$ residual tolerance. Require exact identities for a claimed positive simulation. If a finite problem fails, try to isolate whether the vanishing triple was changed too widely. No negative result at extrapolated settings will be interpreted as a physical measurement.

## Queries

~~~text
1 Bell local hidden variable polytope many settings deterministic response strings local decomposition column generation optimizing hidden strategy Hamming flips coefficients symmetry
2 site:arxiv.org Bell polytope local decomposition classical simulation efficient linear programming column generation membership local bound Frank Wolfe see saw constraint generation oracle multiple measurement settings tripartite corrs
3 site:arxiv.org efficient algorithm local polytope Bell inequality Pitowsky locality projection nearest point Montina Wolf complexity optimization 2025 2026
4 site:arxiv.org Bell inequalities finite settings local polytope sparse decomposition conditioned one party arbitrary response local deterministic restricted strategies column generation
5 site:arxiv.org Bell polytope local model probability distribution estimation support deterministic assignments column generation revised simplex primal dual local polytope constraints setting number 2026
6 site:arxiv.org Bell locality finite polytope exact certificate vertex enumeration H representation faces local hidden variable cutting plane separation oracle Frank Wolfe arxiv 2024 2025 2026
~~~
