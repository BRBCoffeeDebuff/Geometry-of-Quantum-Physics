# 50O · Can a single hidden coordinate prevent a common channel?

30 December 2026 UTC · [Source 3582261](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3582261d66279a80c018b6eb680d331acfc97a95) · [Plan](../RESEARCH_PLAN.md)

## Literature first

The generic obstruction is known. [Acín et al., Eqs. 9–10](https://arxiv.org/pdf/0911.3606#page=3) ([published](https://doi.org/10.1103/PhysRevLett.104.140404)) and especially [Example 7, Eqs. 24–26 and Remark 8](https://arxiv.org/pdf/1708.00756#page=13) ([published](https://doi.org/10.1088/1367-2630/aad8df)) use a three-qubit product-basis witness with two untrusted measurements and one trusted system. They already supply a related counterexample to a common quantum realization. See [Bennett et al.](https://doi.org/10.1103/PhysRevLett.82.5385) and [Shifts contact set, Theorem 1](https://arxiv.org/pdf/2609.39332#page=4) (preprint). Do not claim the general idea or repeat the Shifts calculation. [Calderón's theorem](statecut-protocol.md) supplies planar two-reader completions. Search coverage is incomplete.

## Remaining comparison

Start with the particular [50L right-angle law](zeropair-proof.md) and [50M witness](statecut-proof.md). Treat the first question as a preparation after normalizing the first marginal by a fixed invertible diagonal filter. Use real $X,Z$ questions for the remaining two readers. Can the unmeasured $Y\otimes Y$ correlation alone explain the failure of unaveraged reconstruction? Seek a contradiction between two preparation mixtures with the same center of mass in the disk. A quantum channel must be affine on that disk even for unmeasured coordinates. Positive states chosen separately for each input might be insufficient.

## Checks

Require exact normalization and positivity on all axes. Check the four preparations associated with the original $Z,X$ questions. Bound feasible intervals of the missing coordinate using the full real output matrix. Compare against the filtered witness and a physical control. Test independent numerical matrix constructions to $10^{-9}$. If separate states work but a common channel fails, append a spectator as the three-reader control. Distinguish a failure of affineness from a physical ability to distinguish mixture recipes.

## Queries

~~~text
1 nonquantum assemblage postquantum steering real quantum local pair measurement compatibility affine input normalization filtering no-signalling channel nonlocality POPT incomplete tomography
2 site:arxiv.org post quantum steering no signalling assemblage gleason correlations unextendible product basis filtered mapping local operations bipartite real trusted input two untrusted outputs channel extension
3 site:arxiv.org prepare measure pseudo-state Gleason POPT steering postquantum distributed measurements quantum input channel assemblage incompatibility 2026
4 site:arxiv.org nonnegative triquadratic form real 2x2x2 sums of squares unextendible product basis Calderon Terpstra symmetric extension partial positive maps entanglement witness
5 site:arxiv.org local filtering map quantum state into channel Choi normalized marginal maximally mixed noninvertible filter qubit channel state correspondence steering Bob input
6 site:arxiv.org Shifts UPB three qubits geometric entanglement minimum overlap exact GenShifts Bremner shifts geometric measure bound entangled states 1-3sqrt6
7 site:arxiv.org postquantum channel bipartite distributed measurements unextendible product bases steering measurement incompatibility quantum input two parties GYNI positive maps two qubit preparations
8 site:arxiv.org quantum channel extending equatorial qubits shifts Gleason bipartite localizable single input conditional quantum states negative Choi matrix bilinear form steering unextendible product basis
9 site:arxiv.org general quantum processes local measurement quantum inputs teleportages distributed sampling nonlocalizable channels quantum input steering 2026
~~~
