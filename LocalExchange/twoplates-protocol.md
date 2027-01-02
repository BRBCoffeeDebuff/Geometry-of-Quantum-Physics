# 78O · How many private phase controls protect the seven-setting experiment?

1 January 2027 UTC · [Source c1803dfe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c1803dfe9637ef4c667f8100074ce34038b84962) · [Plan](../RESEARCH_PLAN.md)

## Question and baselines

Use [78N](sharedclock.md) with exactly the same four receiver addresses, fresh uniform common source angle, arbitrary local readers with shared clocks, a setting-independent classical pulse up to the random angle, and arbitrary fixed scalar phase changes at each output occurrence. The classical pulse is unconstrained in direction, and the hidden readers may be trained for the apparatus. Any chosen subset of the **four physical receivers** gets fresh independent continuous private uniform phases. No other leaks. Keep two questions separate. How high can the sole-supported-report frequency go? At what efficiency can the entire distribution of the four flags still be copied? Direct counting of one photon in the original state predicts the same label probabilities with or without the plates. Keep blanks, simultaneous flags and guard reports. No tuning the state or addresses to the observed data.

## Literature checkpoint

* Vorob'ev, [Consistent Families of Measures and Their Extensions](https://doi.org/10.1137/1107014), Theory Probab. Appl. (1962), on acyclic extensions. See also Ramanathan et al., [Proposition 1](https://arxiv.org/pdf/1201.5836#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.109.050404) on chordal compatibility graphs. Here different settings form nodes connected by **shared answers**. A tree of these settings permits elementary conditional gluing. The graph in the proposition is a graph of measurements.
* Behrend, [Theorem 22](https://arxiv.org/pdf/1301.7356#page=29), [Linear Algebra Appl.](https://doi.org/10.1016/j.laa.2013.10.001), characterizes the vertices of fractional perfect matching polytopes by acyclic or single odd-cycle components. A loop can represent a missing report. For contextuality see [Acín et al., Proposition 9.4.1, and Kunjwal, Appendix A, as screened in 78H](lostone-protocol.md). Followed references and searched later work on cycles and independence. Public indexed texts and abstracts only. No novelty claimed for the graph facts.
* What remains to check here is the distinction between rotating a whole physical receiver privately and losing the equality of a path as in [78M](unsafeport.md). Private rotations preserve marginal equality and impose independence. A single unknown common angle elsewhere preserves marginal equality alone. Check whether the extremal abstract records have one optical realization with small fixed phase errors, not just context-specific response tables.

## Planned falsification

Enumerate all 16 receiver subsets. Try a forest proof, independent linear programming over local context laws with only shared marginal constraints after fixing private bits, and a constructive comparison using matchings plus half-weight odd cycles on unrotated ports. Require explicit rational primal and upper certificates for full-record boundaries. Separate upper bounds for imperfect data must still count multi-report and empty gates. Propagate a fixed classical field through the seven bases and evaluate local functions on its outputs. Check all pattern probabilities on successively refined phase partitions, target absolute error below $10^{-9}$, plus independent random phases (seed 78015, tolerance .015 on frequencies in 50,000 launches per setting for representative cases). Try breaking the tag phases. Check that the conditional independence proof fails if separate private controls are replaced by a common one. Hold back all two-receiver masks until the one-receiver comparison is specified.

For a prospective lab design choose the fewest private controls allowing a linear flag score with ideal threshold below .94 efficiency and a proof covering arbitrary multiple marks. Resolve ties by smaller normalized null ceiling relative to the ideal photon mean and then alphabetical receiver order. Fix the score before any data. Use independent settings and the same .95 photon efficiency, .005 adverse fault per gate, .001 tail plus .001 joint calibration risk. Use the first power of two from 2,048 to 131,072 with lower bound on power .99 from bounded-variable or binomial tails. Do not claim a practical test if exact independence or phase equivalence lacks independent support.

## Search log

~~~text
Vorobev 1962 consistent families of measures extensions acyclic hypergraph theorem no-signalling joint distribution contextuality
site:arxiv.org acyclic scenario Vorobev theorem contextuality cycle Bell inequalities hypergraph Graham reduction collection trees joint distribution
site:arxiv.org contextuality odd cycle fractional matching polytope graph subgraph exclusive incidence vertices extremal pentagon 2 regular hypergraph Kochen Specker parity proof
site:arxiv.org monogamy chordal graphs contextuality experiments Correlation Kochen Specker no disturbance gluing cycles chordal Ramanathan
site:arxiv.org quantum contextuality measurement independent outcome nodes subset quantum phase random masking receiver Kochen Specker parity proof cycles
site:arxiv.org Cabello seven contexts parity proof subgraph state specific critical contextuality 18 rays minimal KS cycles acyclic
site:arxiv.org optical phase synchronized detectors private phase randomization independent local measurement inputs simulation classical contextuality odd cycle
site:arxiv.org no disturbance Kochen specker outcomes cycle parity proofs state specific 2Reg G odd cycle perfect matching Kunjwal
site:arxiv.org generalized contextuality tree connected subgraphs monogamy weak acyclicity Vorobev 2025 2026
site:arxiv.org contextuality marginal problem 2026 acyclic a priori independent measurements vertices smallest deletion hypergraphs graph theory
Fractional matching polytope half integral vertices unit edges odd cycles theorem Behrend publication DOI fractional perfect b matching 2013
site:arxiv.org vertices fractional matching polytope edges odd cycles Theorem 1 Edmonds half-integral cardinality 2026
site:arxiv.org Vorobev theorem measure contextuality acyclicity hypergraph no disturbance global joint distributions 2025
site:arxiv.org independent randomized measurements classify contextuality parity graph injective colored cycles contextuality witness partially outcome deterministic Kochen-Specker
site:arxiv.org cycle inequalities compatibility no disturbance arbitrary graph joint marginal constraints contextual fraction increased violation loss detectors
site:arxiv.org hidden variable dependent photon contextuality classical light tests partial determinism independent measurement contextual fraction detection inefficiency
~~~
