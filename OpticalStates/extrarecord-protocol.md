# 57O · Does even one ideal trine require more information than all binary analyzers?

31 December 2026 UTC · [Source 862f4a3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/862f4a3f8f1b2607917c0818aaf78b64ad3d69ee) · [Plan](../RESEARCH_PLAN.md)

## Scope and screen

Drop the cosine-law premise. Let $X$ be uniform on the unit Bloch sphere. A general classical record $M$ is prepared before an independent analyzer, and must reproduce the exact pure-input projective table for every binary axis. Ask how much further mutual information is required if a single fixed trine is available as an alternative. Compare separately with trines in every orientation.

* [44L](bias-proof.md) and [44M](lean-proof.md), especially the posterior stability inequality in the opening claim of 44M, are internal mathematical results used as premises. [Their screen](bias-protocol.md) traces the published Kochen–Specker and Montina values, [Montina, PRL (2012), (10)–(13)](https://arxiv.org/pdf/1206.2961) and [Montina, Pfaffhauser & Wolf, PRL (2013), (15) and following](https://arxiv.org/pdf/1301.4441). A lower bound on uniform-input mutual information is a distinct task from one-shot message length.
* [Renner et al., PRL (2023), protocol p. 3](https://arxiv.org/pdf/2207.02244) gives an exact general measurement simulation with shared randomness and two bits. [Bounding classical cost, preprint](https://arxiv.org/abs/2603.01255) studies finite prepare-and-measure behaviors. Neither a two-bit upper bound nor the failure of one optimal realization shows a **positive gap for arbitrary records**.
* [Chaturvedi & Saha, Quantum 4 (2020), pp. 9–10](https://arxiv.org/pdf/1909.07293) treats binary discrimination and ontological excess. [Classical, quantum, and general probabilistic state-discrimination profiles, preprint, Theorem 4.3 and Proposition 4.4](https://arxiv.org/pdf/2609.17920) treats profiles and overlap inequalities. The comparison below combines a three-label score with binary pair errors. [57I](sixtrine-proof.md) bounded the score only for one fixed distribution of stored directions.
* Followed terminology for communication complexity, classical simulation, POVMs, overlap and randomized directions. Manuscripts, selected text and abstracts only. No claim to bibliographic completeness or priority.

## Frozen comparison

Test for a strictly positive increase over the ideal projective minimum $\ln4-1/2$ nats. Use [57I](sixtrine-check.md) signs. Compare its six-input score with the sum of the three smaller densities in the pairs of ordered inputs ending at each label. Contrast arbitrary rotations of the analyzer with one fixed analyzer and a small common random rotation of the preparations. Do not assume that the near-optimal record has a uniform preferred axis. Point evaluations of an average posterior error are invalid. Include bounded density spreading, exact calibration of the binary comparisons, full use of every label, and loss of the bound when the visibility falls to the trine threshold.

Check the algebra with seed 55715, tolerances $10^{-9}$ deterministic and six standard errors plus five samples for means. Compare exact spinor predictions, direct samples of a random rotation and a cosine record, and a classical record that reveals its preparation. Keep physical rates separate from an information bound requiring an inaccessible record or an independently controlled classical channel. No signal against quantum mechanics is predicted.

## Queries

~~~text
1 classical communication cost simulating qubit POVM lower bound mutual information projective measurement gap Kochen Specker classical hidden variables 1.27865 bits all POVMs trine
2 site:arxiv.org classical communication cost qubit POVMs lower bound more than projective qubit communication complexity asymptotic Montina classical information simulation 1.2786
3 site:arxiv.org 'classical' 'qubit' 'POVM' mutual information lower bound qubit simulation compression 1.28 bits projective general qubit 2025 2026
4 site:arxiv.org 'POVM' 'projective measurements' 'asymptotic' Montina communication cost classical qubit Renner 1.28 bits classical capacity simulating quantum channel
5 site:arxiv.org strict separation asymptotic communication cost qubit simulation POVMs projective lower bounds mutual information self-test prepare measure 2026
6 site:arxiv.org '1.28 bits' Montina qubit POVM 'communication complexity' Kochen Specker classical simulation general measurements 2026
7 site:arxiv.org cost classical simulation qubit channel POVM '1.28' bits mutual information finite lower bound Montina extended 2026
8 site:arxiv.org Montina simulation common classical information qubit arbitrary POVM assignment density lower bound communication mutual information compression quantum channels 2026
9 site:arxiv.org general POVM arbitrary qubit simulation minimum 'entropy' shared randomness communication cost protocols Renner trine generalized measurements asymptotic 2026
10 site:arxiv.org 'classical cost' 'simulation' 'POVMs' projective vs general distinction one qubit classical mutual information exact optimal 2025 2026 Montina
11 site:arxiv.org 'classical simulation' 'projective measurements' 'POVMs' qubit quantum prepare measure separation mutual information number of bits communication 2026 triad
12 site:arxiv.org 'classical' 'trine' state discrimination epistemic hidden overlap POVM binary pair minimum three projective distinguishability Chaturvedi Saha Leifer 2026
13 site:arxiv.org beta gamma algebra product beta random rotations uniform spherical cap distribution isotropic rotations density sphere
14 site:arxiv.org Kochen Specker trine measurement ontological excess distinguishability weighted overlap triple experimental inequality hidden variable model mutual information
~~~
