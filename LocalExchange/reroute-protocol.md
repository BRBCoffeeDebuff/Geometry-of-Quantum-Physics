# 78P · Can rewiring four receivers reduce the number of private phase controls to one?

1 January 2027 UTC · [Source 15b22a95](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/15b22a95590c6f07545826da3ab5db6e817cd2d5) · [Plan](../RESEARCH_PLAN.md)

## Claim and literature checkpoint

Keep the same ten repeated optical paths of [78O](twoplates.md). Permit permutations of the four output wires separately in each setting, with the two appearances of each supported path still at the **same** physical receiver. A single receiver can get a private uniform phase. The common uniform source angle remains. Each port has one physical output per setting including measured guards. Every pre-existing clock and waveform is committed in advance. Success is exactly one flag on a supported path with the guards silent. Can one fixed private device recover the $6/7$ bound without referring to the name of the sole supported flag?

* Lima, Rautenbach, Souza and Szwarcfiter, [p. 2](https://arxiv.org/pdf/1710.07741#page=2), [Annals of Operations Research](https://doi.org/10.1007/s10479-021-03966-9). Deleting a matching to give a bipartite graph is an established problem. They cite Lovász's partition theorem giving existence at maximum degree three. This addresses odd cycles. It says nothing directly about noisy multiple flags or which matching can occur at an optical port.
* See [78O's screen](twoplates-protocol.md) for the matching polytope, the tree argument and their antecedents, and [78G](samerow-protocol.md) for the original 1996 parity set and physical receivers. [D'Ambrosio et al.](https://doi.org/10.1103/PhysRevX.3.011012) test a KS set with optical states. [Linear-optical test of quantum contextuality with sequential measurements](https://arxiv.org/abs/2605.18112), May 2026 preprint, abstract, specifically requires identical operations between contexts in a KCBS test. Our proposed comparison uses four simultaneous outputs, scalar phase equivalence and independent rotation at one address. These are materially different premises. Followed backward references and later indexed optical and graph work. Search of accessible public sources cannot settle priority.

## Design before calculation

Classify each subset of supported paths which a single private receiver can carry. Use a proper edge coloring for the rest. Fill remaining addresses with measured guards without requiring guard identity across settings. Derive a direct bound or counterexample with all collisions allowed. Test the hypothesis that absence of odd cycles after removing the private paths suffices. Never promote a collision-free argument to an unconditional ceiling. Try a tree contradiction using only some of the remaining shared marginals for each private bit pattern. If unsuccessful use independent linear programs and exact rational certificates. Try to defeat the result with the phase-reader construction of 78O or a variant. Check zero protected paths and conditionally dependent rotations. Include the cost of physically maintaining repeated rows.

Enumerate candidate private sets, verify four by four orthogonality and propagation for each selected wiring, including dark ports. Compare a brute force search for contradictions with a linear relaxation allowing completely arbitrary joint flags at each basis conditional on the fixed private bits, constraints only on repeated unrotated marginals. Check attained scores separately with optical imitations. For recommendations choose fewest private supported paths, then fewest changed supported names from 78G with any choice of the private receiver, then lexical order. Hold back the setting having two guard outputs when checking powers. Use seed 78016, 50,000 launches per setting in the selected case and a broken control, .015 tolerance on records, grids 16 to 1,024 cells per harmonic, absolute probability error below $10^{-9}$, power mismatch below $10^{-12}$.

If successful adopt exactly one prospective test, .95 efficiency, .005 adverse faults per launch, .001 joint calibration risk and .001 tail. Find the first integer threshold with this risk at 2,048 scheduled launches, requiring power at least .99. This replaces the need to give a special label zero credit as in 78O only if it actually works. No apparatus data.

## Search log

~~~text
site:arxiv.org edge colouring Kochen Specker parity proof physical detector labels same output receiver graph projective measurements simple sets
site:arxiv.org Kochen Specker proof seven contexts Cabello Estebaranz Garcia Alcaine colouring symmetric set 10 rays 7 contexts contextuality detection loophole receiver reuse
site:arxiv.org graph bipartizing matching matching cut complexity minimum bipartization matching subcubic graph defective coloring 2026
site:arxiv.org graph edge bipartization matching subcubic minimum deletion odd cycle transversal edge bipartizer matching 3 edge coloring
site:arxiv.org bipartite matching chance correlations cylinder measures odd circuit contextuality compatible measurements graph no signalling gluing Kochen Specker support
site:arxiv.org physical implementation single photon permutations paths Kochen Specker contextuality measurement reuse optical setup detector assignment
site:arxiv.org all markers deterministic subset noncontextuality parity graph state-specific measurements randomization detector labeling fractional matching contextuality
site:arxiv.org subcubic graphs acyclic edge colouring four colors parity odd cycle graph theory context permutation
site:arxiv.org graph maximum cut bipartizing matching odd cycles parity dimension four coloring Kochen Specker 2025 2026
site:arxiv.org integrality bipartite matching polytope marginal obstruction chordless cycle universal covers local constraints two fold cover graph binary LP contextuality
"On the computational complexity of the bipartizing matching problem" journal DOI Lima
site:arxiv.org Lovasz 1966 decomposition graphs degree three defective colorings bipartizing matching Kochen Specker
site:arxiv.org balanced signed incidence matrix contextuality inequalities parity graph matching perfect probability configurations 2026
site:arxiv.org optical quantum contextuality same implementation measurement address permutation 18 vectors 2026 PRL contextuality 2605.18112
site:arxiv.org odd set deficiency bipartite graph matching maximum cardinality exclusive contextuality all labels counting multiple outcomes no-disturbance
~~~
