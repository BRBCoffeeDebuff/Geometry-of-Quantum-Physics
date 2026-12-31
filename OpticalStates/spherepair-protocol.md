# 57H · Does the hemisphere record match every binary comparison at once?

31 December 2026 UTC · [Source cb8155f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cb8155f345ab1d6a6406f6edb51b2b3cb792d4b4) · [Plan](../RESEARCH_PLAN.md)

## Question and nearest results

For a single pure two-path input chosen before a later binary analyzer, seek the largest possible classical square-root affinity of the records for any pair of inputs. Test whether one family achieves it for all pairs, including unequal decision weights. A low average information cost as in [44L](bias.md) alone would not answer this.

* [Montina, PRL 109 (2012), Eqs. (10)–(13)](https://arxiv.org/pdf/1206.2961) gives the Kochen–Specker cosine density and its use for simulation. See [32F](../Receivers/hemisphere-protocol.md) and [44M](lean-proof.md) for earlier checks and the distinct average-information question.
* [Chaturvedi & Saha, Quantum 4, 345 (2020)](https://doi.org/10.22331/q-2020-10-21-345), [pp. 9–10, pair calculation](https://arxiv.org/pdf/1909.07293#page=9) and [arXiv:2110.13124, §IX B, Lemma 4, Eq. (166)](https://arxiv.org/pdf/2110.13124#page=28), [related publication](https://doi.org/10.1103/wqhx-qfv1), explicitly obtain equality of the pure-pair equal-prior discrimination values. Treat that result as known. Their multiple-preparation comparisons also warn that binary optimality alone cannot establish a general model.
* [Buscemi & Gour, PRA 95, 012110 (2017), Def. 1](https://arxiv.org/pdf/1607.05735) gives the quantum testing region. Helstrom optimization is its weighted support function. [Hirche & Tomamichel, CMP (2024), Eq. (2.30)](https://arxiv.org/pdf/2306.12343) integrates weighted discrimination advantages. The [57F elementary comparison](nearzeros-proof.md) gives the square-root cost from these advantages for classical laws. [DLMF 19.12.1–2](https://dlmf.nist.gov/19.12) gives the standard elliptic asymptotics. The remaining target is to check the whole weighted curve for the same hemispheres and compare the resulting distance with the optical null result.
* Traced the earlier hemisphere construction, later discrimination work and alternate terms including quantum Lorenz curves, classical simulation and general measurements. [Renner, Tavakoli & Quintino, PRL 130, 120801 (2023)](https://arxiv.org/abs/2207.02244) simulates more measurements using a different record. Related work can use additional data or a different objective. Some indexed results were unrelated. Open portions and manuscripts only, no priority inference.

## Frozen comparison

Conventional binary discrimination uses the positive eigenspace of the weighted difference of two density matrices. The proposed record is one classical direction with cosine density and a hemisphere reader. For any other common record giving the correct projective rates the full-record weighted optimum has to be at least the quantum one. Test equality at all positive weights, and deduce or refute optimality for affinity. Require analytic proof. Compare the classical density integral, independent matrix eigenvalues, direct angular affinity quadrature and integration over the optimal weighted decisions. Include identical, orthogonal, almost coincident, biased and equal-prior pairs. Tolerance $10^{-8}$ absolute. Use seed 55708 for independent sphere draws at six standard errors plus five counts. Break the cosine density by drawing uniformly on the hemisphere.

Test the specific distinction between a record for one measurement and one common to every projective choice. Each individual rate must agree with standard theory, so this is a mathematical check without a predicted experimental discrepancy. Leave the case of one analyzer with more than two outputs to a separate screen.

## Queries

~~~text
1 Kochen Specker hidden variables model qubit optimal Bayes distinguishability nonuniform prior any pair f divergence binary experiment Helstrom classical overlap ontological
2 site:arxiv.org "Kochen-Specker model" classical overlap probability trace distance distinguishability maximally epistemic qubit unequal prior
3 site:arxiv.org ontological models bounded ontological distinctness pair Kochen Specker model discrimination unequal priors Chaturvedi Saha
4 site:arxiv.org 'Kochen-Specker' 'Helstrom' discrimination ontological weighted pair prior Blackwell Hellinger f divergence qubits classical fidelity
5 site:arxiv.org quantum f divergences exact pure states binary quantum statistical experiments classical equivalence Hirche Tomamichel hockey stick minimal surrogate distributions 2025 2026
6 site:arxiv.org 'Kochen-Specker' model qubit ontic states measurements POVM extension projective simulation no go trine measurement minimal information
7 site:arxiv.org qubit dichotomy optimal ROC curve envelope classical distribution Blackwell comparison Lorenz curve binary experiment pure quantum states
8 site:arxiv.org qubit maximal epistemicity arbitrary a priori probabilities ontic distinguishability arbitrary priors maximal nontrivial overlap 'Kochen-Specker'
9 "Kochen-Specker model" "priors" distinguishability pure states Helstrom epistemic nonuniform different priors ontology qubit finite POVM
10 "Kochen-Specker" "unequal priors" ontological model qubit trace distance distinguishability Helstrom optimal state discrimination probabilities arbitrary overlaps
11 site:arxiv.org 'qubit' 'Kochen–Specker model' all POVMs simulation qubit POVM extension contextuality stochastic projective-simulable Renner trine
12 site:arxiv.org 'ontological' 'Kochen-Specker' model fails POVM qubit binary POVMs projective measurement extension trine prepare measure contextual response 2025 2026
13 site:arxiv.org 'Hirche' 'testing' classical pair optimal binary testing Blackwell quantum f-divergences hockey stick quantum Lorenz tradeoff experiment 2026 qubit pure pair classical representation
14 site:arxiv.org quantum f divergence pure states Hirche Tomamichel 'elliptic' Hellinger divergences binary pair experiments hockey stick pure qubit
15 site:arxiv.org 'quantum' 'Lorenz curve' pure states trace distance binary testing Neyman Pearson qubit tradeoff ROC optimal discrimination priors qubit
16 site:arxiv.org qubit prepare and measure POVM two bits shared randomness Renner qubit Kochen Specker model response impossible POVMs simulation
17 site:arxiv.org contextual ontological simulation qubit Kochen Specker model general POVM projective lamps qubit teleportation exact 'Kochen-Specker model' contextuality
18 site:arxiv.org 'Kochen-Specker model' POVM general measurements projective Florian Renner two bits simulate Alice Bob qubit mixture
19 "Kochen-Specker model" "POVMs" qubit  simulation general measurements not possible 'POVM' hidden variable
20 site:arxiv.org 2110.13124 pairwise discrimination nonuniform priors 'Chaturvedi' quantum ontological distinguishability maximally epistemic pure states 2026
21 site:dlmf.nist.gov 19.12 K(k) E(k) logarithmic asymptotic complementary modulus
22 site:arxiv.org 'binary' 'Helstrom' unequal priors pure states minimum error state discrimination trace norm equation
23 site:arxiv.org quantum f divergences 'classical' hockey stick divergence 'pure states' comparison inverse positive minimal binary classical experiment qubit Fuchs measurements
~~~
