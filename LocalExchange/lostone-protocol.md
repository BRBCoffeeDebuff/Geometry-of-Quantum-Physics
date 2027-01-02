# 78H · Can a prewritten list reproduce the entire lossy photon record at six sevenths efficiency?

1 January 2027 UTC · [Source ffd11415](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ffd1141537ff600a12062f9c93f1f14a900b359a) · [Plan](../RESEARCH_PLAN.md)

## Claim

Keep exactly the seven settings, one path state and four receiver addresses of [78G](samerow.md), uniform registration efficiency $\eta$, no dark or multiple marks. Compare all labeled probabilities in every setting including blanks. Seek an exact classical mixture at $6/7$, or a stronger separating statistic if the mixture fails. Interpret a list of nonoverlapping active path pairs as a matching. If the mixture exists, ask for the least expected number of repeated rays whose two answers must differ in a joint coupling above threshold, and the minimum probability of any disagreement. These are counterfactual costs, not separately observable events. Test whether a minimal change of just one answer can realize the entire ideal record.

## Closest work

* [Acín et al., §9.4, Proposition 9.4.1](https://arxiv.org/pdf/1212.4084#page=68), [Commun. Math. Phys.](https://doi.org/10.1007/s00220-014-2260-1), already identify classical assignments in complete-graph matching scenarios as perfect matchings. See also [Kunjwal, Appendix A](https://arxiv.org/pdf/1805.02083#page=26), [Quantum](https://doi.org/10.22331/q-2020-01-10-219), and [Cabello, Severini and Winter, Eq. 8a](https://arxiv.org/pdf/1401.7081#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.112.040401), the convex hull of stable labels. We use ordinary matchings when missed marks are allowed.
* [Postanovsky, 2026 preprint, abstract](https://www.preprints.org/manuscript/202611.1021) already gives necessary and sufficient parity thresholds including losses for permutation-invariant distributions on odd complete graphs. [Related SSRN preprint](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7636801) available here only through search abstracts, on independent bit flips. This comparison has irregular supports of two and three paths, unequal ray weights and a fixed pure input from [the 1996 paper, Eqs. 10–19](https://arxiv.org/pdf/quant-ph/9706009#page=4).
* [Abramsky, Barbosa and Mansfield, Theorem 1](https://arxiv.org/pdf/1705.07918#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.119.050504), normalized inequality violation bounds contextual fraction. [Dzhafarov and Kujala, Definition 3.4](https://arxiv.org/pdf/1511.03516#page=13), author manuscript, defines maximal connectedness by simultaneous couplings. The notions are prior. Seek a direct finite certificate for this one record. No priority claim. Queries include citing work, finite loss models and neighboring combinatorics.

## Independent checks

First try a small rational mixture, using exact arithmetic on the support graph. Independently rebuild path probabilities by projecting the raw four-vectors, solve a linear program on every possible joint record of blank or at most one supported mark in each setting, minimize both costs at held-out efficiencies .03, .45, .82, .856, .87, .95, .991 as well as endpoints and the proposed transition. Require error below $10^{-8}$ and compare actual sampling with the full label frequencies using six standard errors. Retain failures of uniform mixing, discarding blanks and an incorrectly matched ray. Seed 78008. No change to 78G's registered physical decision or additional experimental test.

## Search log

~~~text
site:arxiv.org Kochen-Specker contextuality detection efficiency threshold classical simulation noncontextual models state-specific parity proof missing outcome Cabello 10 rays
site:arxiv.org contextuality probabilistic model parity proofs graph matching polytope perfect matching noncontextual fraction odd set inequality Kochen Specker graphs
site:arxiv.org fractional perfect matching polytope parity proofs Kochen Specker contextual sets graphs matchings noncontextuality KS scenarios
site:arxiv.org probabilistic models KS sets general contextuality graph matching polymatching Edmonds noncontextuality detection inefficiency single photon
site:arxiv.org exact loss threshold contextuality noncontextual KS detection efficiency classical bound optimal witness finite noise 18 contexts
"matching polytope" "contextuality" odd set inequalities noncontextuality Kochen Specker parity ray matching efficiency
site:arxiv.org stable set polytope exclusivity graph noncontextual weighted independent set Cabello Severini Winter 2014 context probability
site:arxiv.org matching polytope Edmonds theorem odd cut sum inequalities matchings graph vertices odd set polytope
site:arxiv.org state specific Kochen Specker 10 rays efficiency threshold maximum noncontextual fraction fair sampling loss detection loophole noisy contextuality
site:arxiv.org 2025 2026 contextuality noncontextual polytope parity proof loss detection single photon state-dependent contextuality marginal efficiency
site:arxiv.org Edmonds matching polytope theorem 1965 x(E(S)) inequalities every odd vertex set |S|-1/2
site:arxiv.org "matching scenarios" classical probabilistic models matching polytope quantum contextuality constraints theorem
site:arxiv.org optimal noncontextuality inequality detection inefficiency single photon parity 6/7 loss Kochen Specker near perfect matching exact classical model
"Exact Bit-Flip Noise Thresholds" parity Kochen Specker loss zeros matchings 2026 complete graph
site:arxiv.org contextual fraction Abramsky inequality minimal fraction contextual models noncontextual fraction coupling Kochen Specker loss detection
site:arxiv.org contextuality by default sum probability disagreement mismatch connections contextuality measure parity proof odd cycle Dzhafarov
site:arxiv.org contextuality minimal number of inconsistencies parity proof 18 ray context mismatch coupling extended contextuality inequalities imperfect compatibility
site:arxiv.org contextuality signaling fraction contextual fraction average direct influences minimum number disturbed events hidden Markov parity contextuality
~~~
