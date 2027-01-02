# 68P · Can the two exits of one filter replace the source calibration?

31 December 2026 UTC · [Source 1c3133c0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1c3133c0a730ec2f02ba70869a6e15b428cfa59b) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Use the same physical P before and after a binary projective splitter Q. Retain **both** output arms Q and $I-Q$ and test the power sent outside P on each. The source may be fully coherent, mixed, of unknown rank and very uneven. Keep the two arm labels distinct with the same final reference. Study the signed difference, allowing small input leakage outside P and output errors. Test the [68N](backfilter.md) reset in Q alone, leaving the other exit intact, and the [68O](biasedbeam.md) impostors. Both quantum and classical predictions refer to normalized power or unconditional probabilities. No identification with an actual heat payment.

* The zero-leak symmetry is prior. [Marriott and Watrous, Fig. 2, (4)–(5) and the measurement string formula on pp. 11–12](https://arxiv.org/pdf/cs/0506068#page=11), [Computational Complexity 14 (2005)](https://doi.org/10.1007/s00037-005-0194-x), already give the probability of every equal/opposite pattern within a two-projector block. [Farhi et al., following (5)–(7), p. 8](https://arxiv.org/pdf/0912.3823#page=8), [PRL 105, 190503](https://doi.org/10.1103/PhysRevLett.105.190503), reuse it in state restoration. We only need two steps. The probability of one change and one repeat is independent of their order.
* [Budroni et al. (7)](biasedbeam-protocol.md) give the projective sequence law. [Kumar, Shukla and Mahesh](https://doi.org/10.1016/j.physleta.2016.09.004), [abstract and measurement description](https://arxiv.org/pdf/1607.05723#page=1), experimentally compare Lüders and refined von Neumann updates. The present alternative is redirection into an accepted direction. Also checked question-order identities, repeatability, quantum disturbance and later sequential measurement tests. Access limited to retrieved texts and indexes, no priority claim.

## Design before testing

Derive the best preparation leakage bound using an operator identity or disprove it. Include a bypass from the same precommitted source to the final P as an independent control. Test the original .25/.745 example with 11 shared directions out of 300 and no reset on the complementary arm. Use one primary one-sided test with bounded error for a small bypass escape probability and false and miss below .001. Declare exact shot numbers and nuisance limits from the proof before trials. Keep all failures and detector losses. Compare the burdens with 68O. Attack by resetting both exits, phase error, unmatched exits, input admixture coherent versus incoherent, commuting filters and basis changes. Compare direct matrix propagation against a two-plane decomposition and independent leakage optimization, refine settings separately from shot noise. Algebra tolerance $10^{-9}$, seed 68016 and five standard errors on grouped trials.

## Search log

~~~text
site:arxiv.org "QQ equality" "Lüders" sequential projectors repeatability response questions transition equal probabilities ABA dichotomous
site:arxiv.org "response replicability" sequential projective measurements conditional ABA QQ equality noise projectors order effects
site:arxiv.org sequential probability return to orthogonal complement equal escape yes no projective measurement first state A-B-A repeatability
site:arxiv.org probability "ABA" repeatability measurement disturbance yes no complementary projection equality quantum conditional measurements
site:arxiv.org qubit sequential probabilities "PQP" double commutator block norm complementary measurement nondisturbance Lüders temporal
site:arxiv.org measurement disturbance quantified transition probability return after selective projective measurement sum over complementary outcomes variance commutator
site:arxiv.org "sequential projective" measurements constraints temporal moment matrix three repetitions arbitrary dimension
site:arxiv.org experiment witness Lüders instrument self testing state independent sequential measurement generalized phase detection projection
site:arxiv.org "response replicability" "ABA" QOE RRE projective measurements Ozawa Khrennikov QQ-equation dichotomous instrument probabilities
site:arxiv.org "PQP" "response replicability" Wang QQ equality Lüders equivalent measurements psychology intermediate outcomes opposite
site:arxiv.org Lüders rule witness binary sharp projection test distinguish von Neumann measurement vs Luders three sequential outcomes experiment
site:arxiv.org complementary projections A B A "Lüders" probability "QQ" repeatability identical flip outcomes escape noise
site:arxiv.org "commutativity" "response replicability" 2026 binary questions order effect experiment quantum instruments
site:arxiv.org operator identity projectors "QQ equation" symmetry echo binary measurement projectors YN NY decision reciprocity
"response replicability" "QQ" Ozawa order effects quantum probabilities psychological projections
"ABA" three consecutive questions probability Lüders repeatability no yes no yes yes no equal "question" projector
"QQ equality" probability order effect third measurement binary yes no repeatability 2025 2026 extended identities
site:arxiv.org quantum measurement random bits certification noncommuting two projectors "Jordan" sequential basis repeat three alternating measurement outcome independence
site:arxiv.org "Marriott" "Jordan" alternating projective measurement binary sequence measurement outcomes Watrous quantum rewinding acceptance
site:arxiv.org "Quantum Arthur-Merlin games" Marriott Watrous amplification probability "number" projectors consecutive measurements eigenstate
site:arxiv.org "alternating measurements" projectors "Bernoulli" Jordan lemma quantum state amplitude estimation history
site:arxiv.org Szegedy "alternating" quantum measurements projections independent probability same outcomes consecutive "Marriott" measurement
site:arxiv.org two projections independent trials alternating quantum measurements "agree" binomial Marriott Watrous theorem
site:arxiv.org 2025 "alternating" "measurements" "Marriott-Watrous" histories phase estimation Jordan lemma
"Quantum Arthur-Merlin Games" Marriott Watrous 2005 DOI in place amplification
site:arxiv.org measurement disturbance upper bound square root leakage complementary quantum projections P Q P disturbance difference probabilities gentle measurement lemma
site:arxiv.org "Banaszek" "measurement disturbance" postselection trace norm square root signal detection leakage imbalance experiment
site:arxiv.org secondary "sequential measurements" commutator measurement order projectors probabilities inequalities experimental test 2025 2026
~~~
