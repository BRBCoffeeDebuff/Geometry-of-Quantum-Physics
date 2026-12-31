# 69Z · Can two launches reveal hidden dimension without an angular law?

31 December 2026 UTC · [Source 197a08fe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/197a08fe6af79ce17fdb5c96950b53df92d1ad8c) · [Plan](../RESEARCH_PLAN.md)

## Candidate

Use the two arms of [69V](armtags.md) after independently extracting reversed light into identical visible output modes. Count everything still unresolved, including a purification. Remove the [fixed dipole law](fivesky.md). Use twelve icosahedral directions or any shared setting distribution. Compare the signed same-direction interference term and the squared cross overlap averaged over two independent directions. Use the matrix rank lemma on the weighted overlap table, allowing arbitrary unequal stable arms. Distinguish repeatable differences between arms from phase or setting changes between replicates.

## Prior work

* [Rank lemma, opening inequality and historical references](https://konradswanepoel.wordpress.com/2014/03/04/the-rank-lemma/), expository source. The trace and squared Frobenius inequality is elementary also for a nonsymmetric matrix. Matched arms give the usual frame potential or purity bound. [Purity circuit, abstract](https://arxiv.org/pdf/quant-ph/0108119), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.65.062320), addresses two independent mixed inputs.
* [Two-state overlaps](https://arxiv.org/pdf/1902.11039), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.101.062110), and [photonic dimension experiment, p. 4](https://arxiv.org/pdf/2104.09235#page=4), [Phys. Rev. Research](https://doi.org/10.1103/PhysRevResearch.3.023031), already infer dimension using overlap data. [2026 work, Eq. (2.6)](https://arxiv.org/pdf/2605.14395#page=4), [Proc. R. Soc. A](https://doi.org/10.1098/rspa.2026.0596), explicitly identifies squared visibility with overlap in the balanced pure case. Implementation dependence in [69V](armtags-protocol.md) still applies.
* Searched prior and follow-up work including pairs of frames, Gram bounds, optical purity, interference visibility, dimension and inaccessible environments. Indexed excerpts and accessible papers. Claim no priority for a rank inequality or for dimension from overlaps. Test a single aggregated comparison for two arbitrary arms with loss, no inversion of small fringe amplitudes and retained absences.

## Frozen test

Write X as +1 for bright, −1 for dark and 0 on absence. Per block use a matching direction and zero path phase once with probability 1/6, scoring X. Otherwise use two independent directions and either 0 or $\pi/2$ relative phase with equal probability. Repeat this pair and phase twice with fresh inputs and score $-X_1 X_2$. Convert zero scores to independent fair signs. Randomize blocks independently. Reject dimension at most four in either arm at 268,334 or more positive signs in 500,000 blocks. Total absolute bias allowance .001 on the mean sign. Require both risks below .001 against the common spin-two response at .8 reversed gain. Include every launch. Other conditions are diagnostics.

Seed 69026, $10^{-9}$ algebra, five standard errors for sample means. Compare explicit mixing and tracing with rank and singular values, both an icosahedron and independent uniform directions, unequal and rotated maps, two-mode competitor, missing events, and loss of phase matching only between repeats. Verify a tight rank-four control.

## Search log

~~~text
site:arxiv.org purity dimension witness Welch bound interferometric test squared overlap hidden environment path interferometry pair swap visibility independent reference quantum states
site:arxiv.org two copy test purity dimension mixed states nonlinear measurements expectation overlap optical interference controlled swap eigenvalue bound dimension witness
site:arxiv.org cyclic dimension witnesses single system dimension overlaps Welch bound pairwise overlaps quantum states 2026 coherence measurements
site:arxiv.org "dimension witness" Hilbert Schmidt overlap "purity" frame potential Welch bound prepare measure pair comparisons
site:arxiv.org Stinespring minimal dimension environment estimated from path interference interferometer witness Kraus rank measured dimension universal quantum channel tomography
site:arxiv.org interference of quantum processes dimension witness hidden environment lower bound purity phase randomized distinguishability overlap multiple interferometers
site:arxiv.org phase randomization coherence visibility squared interferometric intensity second moment reference fringe amplitude optical purity hidden modes determination
site:arxiv.org quantum memory dimension witness inaccessible dimension using Gram matrix photons temporal indistinguishability overlaps mode number Hong Ou Mandel
site:arxiv.org quantum random phase optical coherence second order phase correlations two shot interference visibility path space phase scrambling,
site:arxiv.org complementary channel Kraus rank photon purity two path interference Stinespring measurement multi-mode distinguishability hidden coherence dimension 2026
"Welch bound" "two frames" cross frame potential trace inequality cross Gram matrix dual frames Frobenius bound Balan
"WELCH" bound cross Gram two ensembles dual frames dual frame potential frame trace dimension overlap
"rank" "trace" Frobenius inequality rank lemma squared trace Hilbert Schmidt dimension witness communication complexity
site:arxiv.org two families cross frame potential dual pairs Welch-type inequality trace dual frames lower bounds Welch inequalities 2026
"dimension" interference visibilities pairwise overlaps "purity" estimation single interferometer squared quantum coherence hidden outputs 2025 2026
site:arxiv.org Gram matrix Welch inequality dimension witness distinguishability overlap lower bound quantum dimension prepare measure two families equal index cross
~~~
