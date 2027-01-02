# 65P · Which exit basis do imperfect copies pick out?

31 December 2026 UTC · [Source 83010828](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/83010828a8a8bf86583caa06f0e4099e71fb5e78) · [Plan](../RESEARCH_PLAN.md)

## Narrow target and prior work

Keep one two-dimensional incident mode space. Split a fixed receiver into separately readable fragments, without assuming statistically independent mistakes. Each of $k$ local signs tries to identify the input sign along one Bloch axis. Another disjoint reader tries a second axis. Can the average accuracy and the observed disagreement of the first group bound the rival accuracy more sharply than treating the mean vote as a continuous noisy estimate? Include shared mistakes and compare the second reading to an interference experiment. Check where a supply of energy and a pointer basis entered.

* [Riedel, Main Result, p. 3](https://arxiv.org/pdf/1608.05377#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.118.120402), gives compatibility of exact redundant records under a noncoverage condition. [Gu, Theorems 1 and 2, especially Eq. (20)](https://arxiv.org/pdf/2611.05955#page=6), preprint, distinguishes matching local readouts from nondisturbing facts for a fixed state. Our calibration concerns a channel on several possible inputs. Shared errors are already a counterexample to counting witnesses as independent in [47G](../OpticalStates/onenote.md).
* [Carmeli, Heinosaari and Toigo, Sec. V B and Prop. 2](https://arxiv.org/pdf/1804.09693#page=10), [PRA](https://doi.org/10.1103/PhysRevA.98.012126), reduce guessing two bases to joint discrimination. [Bullock and Busch, Theorem 6.1 and Corollary 6.2](https://arxiv.org/pdf/1512.00104), [J. Phys. A](https://doi.org/10.1088/1751-8121/aac729), study approximate qubit measurements. Use joint measurability and the single-reader limit as established.
* [Nishiyama, Theorem 1, Eq. (8)](https://arxiv.org/pdf/2010.13548#page=2), preprint version, gives a sharp moment bound for Hellinger distance with a freely chosen two-point support. Compare the fixed finite lattice of actual reported signs. Searched by redundant histories, environment fragments, information after measurement, overlap, compatibility and finite-support moment constraints, including later citations. Indexed and accessible texts only. No priority claim.

## Preregistered model and checks

Choose either axis secretly and prepare either eigenstate with equal probability. Use both readouts on every launch. With the first axis let $a$ be the mean correlation between prepared sign and mean vote $M$, and $v$ the mean of $M^2$. Let $b$ be the correlation of the separate binary answer with the secret sign for the second axis. Test $k=2$ orthogonal axes, $v=.65,a=.60$, then other counts and angles. For the first test try to prove or disprove $b+2.4a-1.6v\le1$. Compare the continuous relaxation and direct propagation through a positive quantum instrument. Use independent numerical optimization and a control exposed to the preparation family. Target $10^{-8}$ for the small analytic example. Keep failed variants.

Use 200,000 independent launches per axis, seed 65016. Reject if the score exceeds 1.035 with .006 adverse aggregate bias and independently calibrated state preparation, readout and basis isolation. Include invalid events by a prespecified local sign replacement before any scoring. Compare a device whose second score is .66, switched without changing the first calibration. Quantum probabilities are standard. Compare coherent mode intensities and the energy cost of copying into degenerate or charged registers.

## Search log

~~~text
site:arxiv.org quantum Darwinism select pointer basis redundancy incompatible observables Riedel records approximate joint measurability objectivity environment fragments
site:arxiv.org multiple records compatible observables independent approximate noncommutativity quantum error correction pointer states uniqueness 2025 2026
site:arxiv.org incompatible observables sharp angular error approximate joint measurements qubit Busch Heinosaari noise two bases orthogonal binary qubit compatibility
site:arxiv.org delayed choice quantum eraser noninteracting multiple independent observers conditional correlations product distinguishability visibility wave particle duality
site:arxiv.org which path multiple detectors redundancy quantum Darwinism interferometry distinguishability correlated errors
site:arxiv.org copying measurement outcomes unitary energy conservation degenerate pointer objectivity spectrum broadcast energy thermodynamics amplify
site:arxiv.org C Jess Riedel many records redundantly recorded observables local branching nongeneric state disjoint records
site:arxiv.org quantum Darwinism redundant information complementary observables sharp approximate records conditional independence 2024 2025 2026
site:arxiv.org environment broadcasting incompatibility objectivity joint measurability approximate disjoint generalized probabilistic theories quantum Darwinism
site:arxiv.org approximate broadcasting observables real classical records disjoint regions local pointer quantum Darwinism 2025 2026 redundant channels
site:arxiv.org "objectivity" "energy conservation" quantum darwinism thermodynamic constraints records redundant information 2025
site:arxiv.org sharp lower bound Hellinger distance given means variances Nishiyama fidelity variance two distributions Cauchy Schwarz binary
site:arxiv.org visibility which way many correlated markers mean variance fidelity upper bound Hellinger two slit interference distinguishability measurement records
site:arxiv.org qubit discrimination moment constraints means variances fidelity sharp quantum upper bound contrast variance expectation angle Fleming Bhattacharyya
site:arxiv.org pairwise independent voting reliability bound finite exchangeable Bernoulli variables correlation sharp moment disagreement probability majority jury
site:arxiv.org measurement uncertainty guesses two binary qubit eigenstates post measurement information Ballester Carmeli angle two bases optimal success discrimination
site:arxiv.org "quantum Darwinism" redundancy records imperfect environment variance observable fidelity branching interfering witnesses 2026
site:arxiv.org binary ensembles guessing probability incompatibility qubit "postmeasurement information" angle cosines closed form Carmeli Busch 2025
site:arxiv.org prepare measure random access code qubit biased correlations parity two agnostic mutually unbiased bases optimal jointly measurable finite errors angle
site:arxiv.org monogamy of entanglement games xor relaying guessing measurements different bases optimal qubit agreement arbitrary angle projective
site:arxiv.org "joint measurability" repeated approximate qubit measurements joint statistics angle covariance quantized estimates mean measurement error guessing observables redundancy
site:arxiv.org joint measurements moment constraints probability bias Hellinger distance finite alphabet "moment constraints" Nishiyama support discrete optimal
site:arxiv.org quantum Darwinism incompatibility redundancy bounds minimum entropy guessing probability two bases post measurement information "records"
Nishiyama Tight lower bound Hellinger distance given means variances IEEE publication DOI
site:arxiv.org approximate joint measurement binary quantum observables error less than orthogonal axes measurement calibration Busch Bullock bound figure
site:arxiv.org quantum redundant imperfect copies interference visibility population predictor pointer efficiency wave branch distinguishability path marker Englert complementarity relation
~~~
