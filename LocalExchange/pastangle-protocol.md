# 81S · Does the shortest path through detector records leave room for memory?

1 January 2027 UTC · [Source c0804fe9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c0804fe9c0ac3be965c72e059445cb9acfd223d7) · [Plan](../RESEARCH_PLAN.md)

## Prior result to skip

Aaron Lax [Theorems 2–3, Remark 1 and Eq. 23](https://arxiv.org/pdf/2604.27339#page=11), 2026 preprint v2, already derives the calibrated projective readout from square-root regularity and non-expansion in the Fisher metric. The angle convention below divides the Fisher distance by two. [27P](../WaveHistory/narrow-protocol.md) and [35N](../OutcomeGeometry/ramp-proof.md) credit that work. Do not claim a new single-readout derivation. With an already calibrated global projective measurement on a tensor product the same theorem immediately gives the product distribution.

## Smaller question to test

Measure a binary tag **before** preparing a fresh input on a single meridian. Let the tag stand for the visible past or a predictor computed from it. Allow arbitrary stable conditional response probabilities. Cap the statistical speed of the *joint* log of tag and current output by the speed of the current wave on this meridian. Compare with a speed cap in each separate tag group, and with correct pooled rates alone. Ask for the sharp ability to predict the next balanced sign using the tag, given a uniform upper bound on wrong-pole probability in each tag group. Test whether a causal sequential apparatus with exact calibration can reproduce correlated signs. Try to break the noisy extension.

* Braunstein and Caves [PRL 72, 3439](https://doi.org/10.1103/PhysRevLett.72.3439), see also Barndorff-Nielsen and Gill [p. 4, proof of the information inequality](https://arxiv.org/pdf/quant-ph/9808009#page=4), [J. Phys. A](https://doi.org/10.1088/0305-4470/33/24/306), bound classical information of a fixed quantum measurement. This applies separately for a truly fresh qubit at a fixed past.
* O'Connor, Campbell and Landi [Eqs. 14–15](https://arxiv.org/pdf/2401.06543#page=3), [NJP](https://doi.org/10.1088/1367-2630/ad345c), average conditional Fisher information over pasts in a Markov setting. The elementary identity for a fixed distribution of pasts needs no Markov order. Here ask how much redistribution of speed between histories a single averaged bound permits. [Coherence-sensitive readout, abstract](https://arxiv.org/abs/2512.13949) studies failures of basis-only calibration for a different error model.
* [26R](../Fields/chords-proof.md) uses mixture identities. [44E](../OpticalStates/divider-proof.md) relates an integrated statistical speed and an action moment. [53D and its extension](../OpticalStates/rankread-proof.md) use independent records. Searches covered later work, calibration errors, distinguishability and sequential estimation. Indexed accessible results, no priority assertion.

## Predeclared disproof attempts

Two equal-probability tag groups, pole error cap .01 per group, midpoint query and all launches. Compare the maximum average success for guessing the sign from the past under the two distance hypotheses. Require a continuous apparatus law for a whole meridian attaining any proposed geometric maximum. Use an independent nonlinear optimization of conditional angles with the two travel budgets, several starts and a direct square-root distance check on refined meshes. Target agreement .00002, analytic inequalities to $10^{-9}$. Hold out 0, .0001, larger errors through .5 and skewed tag weights. Include a reused hidden uniform variable, a rotated qubit analyzer and a non-quantum controller. Seed 81019, two trial sizes, .006 sampling tolerance for the primary simulations. One primary test at overall .01.

## Search log

~~~text
site:arxiv.org "Born rule" Bhattacharyya coefficient Hellinger statistical distance monotonicity nonexpansive upper bound transition probability measurement calibration fidelity Wootters
site:arxiv.org "Born rule" statistical distance Fisher Rao geometry square root probabilities orthogonal eigenstates Wootters derivation Born probabilities quantum mechanics shortest geodesic
site:arxiv.org Born rule derivation quantum state fidelity monotonicity channels statistical distance Wootters calibrated eigenstates Fuchs Caves measurement
site:arxiv.org quantum fidelity measurement Bhattacharyya coefficient Fuchs Caves minimization proof positive operator fidelity classical distributions
site:arxiv.org "Born rule" "data processing" fidelity statistical distinguishability unique probabilities Hilbert amplitudes measurement derive from distance
site:arxiv.org sequences of trials quantum measurement memory tensor calibration computational basis outcome probability fidelity independent repeated measurement self-testing prepare and measure
site:arxiv.org derive independent outcomes sequential Born rule exchangeability tensor product prepared states noninteracting systems correlation measurement distinguishability statistical distance
site:arxiv.org "Wootters" derivation probability amplitude squared rule statistical distance Fisher information derivation optimal transmission quantum probabilities 2025 2026
site:arxiv.org robust certification measurement channel basis states fidelity worst case diamond distance readout errors calibration average classical probability coherent error
site:arxiv.org self testing prepare measure incompatible measurements dimension fidelity bounds whole sequence measurement error product coherent state POVM sharp computational basis
"Born rule" "statistical distance" "Wootters" derivation directly calibration distinguishability Hellinger quantum probabilities angle projective measurements
site:arxiv.org "Born rule" "Fubini-Study" geodesic probability angle Fisher metric "derivation" information geometry amplitude Wootters Gleason
site:arxiv.org derive Born rule "transition probabilities" non expansion fidelity pure states Hellinger distance measurement distinguishability quantum probability projective basis
site:arxiv.org "Born rule" "Lipschitz" quantum state probabilities statistics distance derivation orthogonal basis self testing angle
site:arxiv.org quantum measurement fidelity bounds "classical fidelity" projective measurement average readout error diamond norm coherent readout correction trusted states computational basis
site:arxiv.org coherent readout error process measurement "computational basis" worst error POVM diamond norm fidelity computational basis detector tomography coherence high dimension
site:arxiv.org "Fuchs" "Caves" classical Bhattacharyya coefficient quantum fidelity optimal measurement theorem eq povm root
site:arxiv.org 2026 nonexpansive probabilistic measurement statistics Born rule derive Hellinger angle monotonicity projective statistical load
site:arxiv.org measurement detector tomography projective measurements "coherent" readout errors large dimensions Hellinger infidelity diamond norm 2025 2026
site:arxiv.org qubit projective measurement error basis fidelity classical fidelity POVM robust entangled memory coherent superposition classical calibration error
site:arxiv.org "2604.27339" readout Fisher contraction calibration Lax measurement results stability Born rule
site:arxiv.org Fisher information causal history conditioned measurement data processing chain rule conditional Hellinger product distributions statistical distance calibration Born probabilities geodesics
site:arxiv.org Fisher information joint distribution average conditional information chain rule sequential measurement channel classical Fisher quantum information adaptive measurements metrology
site:arxiv.org square root probabilities Fisher Rao orthant path conditional statistical distance conditional distributions Fisher metric fixed marginal product simplex geodesic
site:arxiv.org near shortest path stability spherical geodesic variance conditional probability calibration contextuality predictable measurement qubit preparation error fourth root history
site:arxiv.org measurement self testing sequential history memory robust single qubit measurement calibration polar errors Fisher information distance probabilities 2026
site:arxiv.org "quantum Fisher" information upper bound classical Fisher information Braunstein Caves measurement inequality Gill
site:arxiv.org non expansion calibration Born single projective measurement stability metric non-Born Lipschitz Lax robust uniqueness 2026
~~~
