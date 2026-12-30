# 49A · How different must instructions be for identical mixtures?

30 December 2026 UTC · [Source 56b803b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/56b803b39b802c3f3520232e16d5b6857d56ea1b) · [Plan](../RESEARCH_PLAN.md)

## Minimal comparison

A balanced interferometer at fixed delay $d$ receives a single photon coherently at two times separated by $d$. Use six equally spaced preparation phases, grouped into a trine and its negatives. Keep both exit signs and timing. Consider the [48Z arrow rule](twoangles-proof.md) on the overlapping time. At each preparation the registered probability of that time is the same. Require a single preassigned disk arrow per arrival. Source randomization mixes the hidden laws. Compare equal mixtures of opposite states and the two equal trine mixtures separately. How large can the common fringe contrast be as a function of allowable hidden discrepancies? Use total variation averaged across the three pairs of opposite-state mixtures, and total variation between the two trine mixtures. State normalization and timing conventions explicitly.

## Prior

* [Spekkens, Eqs. 19–23 and Fig. 1](https://arxiv.org/pdf/quant-ph/0406166#page=7), [published](https://doi.org/10.1103/PhysRevA.71.052108), gives precisely these mixed preparations. [Zhang, Yīng and Schmid, Definition 5, Corollary 2, Eqs. 48–51 and Example 7](https://arxiv.org/pdf/2504.02944#page=12), [published](https://doi.org/10.22331/q-2026-07-30-2180), gives the sharp $1/\sqrt3$ six-state white-noise threshold for a classical state representation. The same disk arises here by restricting a qubit to two coordinates. [Their Example 10](https://arxiv.org/pdf/2504.02944#page=14) illustrates the importance of additional identities.
* [Uola et al., Prop. 1 and argument below Eq. 16](https://arxiv.org/pdf/1604.08724#page=7), [published](https://doi.org/10.1103/PhysRevA.94.022109), gives the planar compatibility limit for three axes, corresponding to keeping only the three opposite-mixture identities. [Marvian, Eq. 42](https://arxiv.org/pdf/2003.05984#page=7), preprint consulted, bounds total variation with inaccessible information. [Mazurek et al., Fig. 1 and secondary procedures](https://arxiv.org/pdf/1505.06244#page=3), [published](https://doi.org/10.1038/ncomms11780), addresses imperfect operational equivalences. Small observed discrepancies alone do not bound hidden variation.
* The exact two-cost interpolation is the residual question. Screen limited to indexed material, selected references and later treatments. No claim of priority. Credit the exact endpoints to prior work.

## Decision and checks

Find the sharp attainable region with both costs bounded if possible. Reduce to densities and finite convex geometry. Verify with an independently generated linear program over arrows and six source laws, check endpoints, intermediate held-out unequal budgets (.07,.11), (.31,.04), (.40,.60) and a variant that drops a mixture constraint. Test all signs including other phase angles using complex optical propagation. Compare absolute errors to $10^{-8}$ on a grid containing the claimed extremal directions, and refine angular spacing separately if needed.

For one proposed comparison use visibility .65, independent efficiency .90, equal time masses and exact opposite-mixture identities, trine TV at most .10. Choose the source and measurement axis independently. Keep all launches. Work out sensitivity at .001 score bias per model, one-sided risk .01. Distinguish a conditional test of the hidden assumption from an experimental estimate of that assumption. No new experimental data.

## Queries

~~~text
1 preparation noncontextuality regular polygons planar quantum states qubits threshold white noise robustness simplex embedding
2 site:arxiv.org noncontextuality polygons GPT trine hexagon equatorial preparations noise threshold simplex embedding
3 site:arxiv.org equatorial qubits simulation noncontextual models finite preparations equatorial measurements sinusoidal affine Bloch disk visibility threshold
4 site:arxiv.org finite polygon quantum states preparation noncontextuality Icosahedron trigonometric response POVM planar joint measurability
5 site:arxiv.org equatorial qubit measurement compatibility regular polygon angles threshold steering cosine LHS csc
6 site:arxiv.org symmetric polygon nonclassicality states thresholds equatorial qubit preparations classicality 'Quantifiers and witnesses' regular
7 site:arxiv.org prepare measure contextuality trine states polygon qubit noise thresholds planar simplicity embedding all equivalences 2026
8 site:arxiv.org planar symmetric directions steering qubit states compatibility threshold Uola Bluhm Heinosaari csc
9 site:arxiv.org state ensembles classicality set of qubit states noise dephasing robustness finite regular polygons simplex embeddable Born realizable noncontextual
10 site:arxiv.org robustness noncontextuality experiments construction secondary preparations equivalences approximate Mazurek operational
11 site:arxiv.org 'nonclassicality' states 'Zhang' 'trine' 'qubit' robustness classical set states polytope dual frame 2026
12 site:arxiv.org 'symmetric' 'planar' joint measurability qubit 1/sin N equatorial Andrejic Kunjwal
13 site:arxiv.org finite quantum states 'nonclassicality' sets of states polygon equatorial frame positive dual simplex optimal spin trine
14 site:arxiv.org polygon generalized probability theory simplex embeddable unit disk noise threshold equatorial qubits state space square regular polygon noncontextual models continuum
15 site:arxiv.org equatorial states regular polygon self testing nonclassicality qubit trine classical noncontextual model equatorial POVM
16 "nonclassicality" "Zhang" polygon classical sets qubit states robustness 2026 classicality noncontextual ontological model Schmid planar
17 site:arxiv.org 2026 classicality set states regular polygons zhang Schmid qubit universal noncontextuality state assemblage unsteerable robustness
18 site:arxiv.org Spekkens preparation contextuality inaccessible information total variation Marvian operationally equivalent noise inequality
19 site:arxiv.org six equatorial states hexagon steering nonclassicality classicality sets of quantum states noise 1/sqrt(3) qubit overcomplete frame 2026
20 site:arxiv.org six state preparation contextuality hexagon trine total variation distance inaccessible information 1/sqrt(3) robustness noncontextuality 2026
21 site:arxiv.org maximal preparation contextuality trine antipodes hexagon inaccessible information distinguishability Spekkens 6 states parity proof noise threshold tv distance
22 site:arxiv.org quantifying preparation contextuality six state trines contextual fraction Spekkens hexagon distinguishability ontological models classic noise steering
23 site:arxiv.org 2026 "nonclassicality" "Spekkens" classicality states partial operational identities noncontextuality relaxed inaccessible information preparation equivalence cost
24 Marvian inaccessible information total variation 2003.05984 DOI publication contextuality inequalities PhysRev
25 site:arxiv.org contextuality relax preparation equivalences total variation distance alternative inequalities Spekkens 2026 6 states quantitative tradeoff imperfect correlations LHS
26 site:arxiv.org preparation-dependent hidden state steering one-sided measurement dependence finite trine noise tradeoffs distinguishability equatorial qubit
~~~
