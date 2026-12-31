# 45I · Can all the cancellation paths contribute at full transmission?

30 December 2026 UTC · [Source fe22cfc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fe22cfcd74a4ff1adde6aa6991c1bdb68eb23dac) · [Plan](../RESEARCH_PLAN.md)

## Screen and candidate

The [shared controls](manyshutters-proof.md) consume power even when blocked. Test a different **one-apparatus** geometry. Two pure left contributions, two contributions reversing that left component while going right, and $m$ ordinary contributions with both components positive. Keep the left magnitudes equal. Seek full all-open transmission, with a prescribed power split, while nonnegativity and a grade-two coincidence law still force no double from the dark masks of this one apparatus. Optimize $m$ within the indicated family only.

* Use [Surya and Wallden, Lemma 2, Eqs. (14)–(16)](https://arxiv.org/pdf/0809.1951#page=8) and their later mixed-level analysis around Lemma 3. This is established mathematics. Our question is physical implementation, including a fully transmitted target and an error bound. Compare [45G](doublezero-protocol.md) for the two-photon exception and [45H](manyshutters-protocol.md) for changing contexts, zero covers and the cost of extra controls.
* [Clements et al., optical decomposition, pp. 2–3](https://arxiv.org/pdf/1603.08788#page=2), [Optica](https://doi.org/10.1364/OPTICA.3.001460), give arbitrary unitary interferometer synthesis. Compare [multipath weak-value discussion, Fig. 1](https://doi.org/10.1103/PhysRevA.97.046102). We require a contractive map and a fixed input, no interpretation as simultaneous trajectories or conditioned subensembles.
* [Multipath Interference of Every Finite Order with Commuting Arm Controls, new preprint Theorem 4](https://arxiv.org/pdf/2612.17141#page=6) explicitly cautions against inferring low order from commuting arm operations and quantum two-path faces. Here grade two for the chosen **joint event** is an independent, restrictive premise. Checked also simultaneous null conditions, preselection and later quantum-cover work. Some access via preprint or abstract only. No priority claim.

## Frozen comparison

1. Use normalized two-port target powers $(\lambda,1-\lambda)$. Test equal split, 30/70 and a weak port at 1/10. Seek necessary and sufficient passivity, including spare modes. Derive no double at full strength without comparing different detector realizations. Analyze a noisy tolerance and ask how many controlled configurations suffice. Distinguish full transmission for one input from losslessness to every output after masking.
2. Enumerate all masks in the smallest balanced example of the specified family. Compare field amplitudes to a completed orthogonal transformation, use independent linear programming over event tables with a degree constraint, and deliberately break the premise by independent events with the correct marginals and by two ordinary photons. Refine phase errors separately. Use $10^{-8}$ accuracy on resolved identities.
3. Use the balanced device at full transmission and its dark masks. Compare one excitation, and 10% admixture of pairs, with .8 efficiency, .002 independent dark probability, complete record, and .001 aggregate bias per prediction. Midpoint decision and one-sided error below .01. Budget the structural test separately. Retain any failed small design or impractical precision.

## Queries

~~~text
1 site:arxiv.org quantum covers quantum measure null events antichain strong positivity zero events Surya Wallden multiple covers lower bound three slit
2 site:arxiv.org contrary inferences interference postselection three box paradox full transmission dark outcomes single interferometer weak values anomalous negative amplitudes multiport
3 site:arxiv.org multipath interferometer zero loss constructive destructive path traces detector probabilities weak values three box paradox all light postselection no loss success probability 1
4 site:arxiv.org higher order interference measurements multi-slit identical paths simultaneous destructive interference orthogonality probability 1 discrete Fourier multiport passive
5 site:arxiv.org single photon detector coincidence exclusivity no higher order interference quadratic cover zero probabilities passive interferometer full throughput proof
6 quantum measures null dark event antichain zero cover positive set function operational interference finite detector lossless interferometer
7 site:arxiv.org two tight frames rank one beam splitters rows orthogonal optical passive circuit synthesis isometry null steering multipath
8 site:arxiv.org Clements universal linear interferometer unitary design beamsplitters Reck mesh equation matrix decomposition
9 site:arxiv.org "quantum cover" strong positivity 2024 2025 Sorkin coevents proof zero measure histories
10 site:arxiv.org higher order interference multipath coincidence Sorkin controlled destructive interference under masks phase amplitude saturation agreement single-excitation
11 "quantum cover" beam splitters interference cancellation path three pairwise zero detector probabilities all paths open interferometers weak values 2026
~~~
