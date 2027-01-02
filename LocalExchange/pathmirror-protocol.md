# 92J · Will an exchange of the paths locate the phase?

2 January 2027 UTC · [Source ad33eb87](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ad33eb8770e19674dde4fcca11a00b0a4d123b19) · [Plan](../RESEARCH_PLAN.md)

## First try every lossless two-path setting

Take one photon in exactly two matched optical paths with arbitrary retained memory. Pick the exchange, phase and mixer after emission. Can any collection of the receiver's classical records force the traveling path state to have nonzero coherence? Include all path-only unital qubit channels and a separate decision with a fresh, independent reader. Do not assume a trusted measurement on the original receiver.

**The main obstruction is prior work.** [Matsumoto, Theorem 5.3 and (13)](https://arxiv.org/pdf/1209.2392#page=14) establishes universal optimality of a maximally entangled input for unital qubit channels, so classical output statistics can be reproduced with a maximally mixed marginal. This is a 2012 arXiv manuscript, with journal status unverified. [Jenčová and Plávala, §4.2](https://arxiv.org/pdf/1603.01437#page=11) discuss the two-channel case in [J. Math. Phys. 57, 122203](https://doi.org/10.1063/1.4972286). The [spin flip, Wootters Eq. (4)](https://arxiv.org/pdf/quant-ph/9709029#page=3) supplies the elementary operation on descriptions. [Theorem 1 of arXiv:2308.15648](https://arxiv.org/pdf/2308.15648#page=5) treats an unknown state with a fixed stochastic measurement error. Its assumptions do not allow an arbitrary correlated memory. [Correlated SPAM, §III](https://arxiv.org/pdf/1508.05633#page=3) illustrates the distinction.

Searches included subsequent channel discrimination and tomography work, including [arXiv:2602.05521](https://arxiv.org/abs/2602.05521). The goal here is a simple construction preserving the use of classical memory for an initially uncorrelated receiver and an observable contrast when a control breaks the equivalence. No claim of priority. Accessible preprints and citation paths only.

## Comparison before the check

Use [92I](singleblock.md) with exact one-photon input, sign $Z$, arbitrary lossless path mixer and optional path exchange. For a known plus state and balanced recombination predict perfect sign accuracy with ideal gates. Compare the complete record for this setup with a hidden fair label and a mixed marginal. Predict chance if that label alone is discarded. Include an additional path replacement by a known plus state, used without telling the receiver. One-photon wave intensities at the two ports also follow classical two-component optics. A stochastic mark from an intensity needs a count rule.

Test without fitting by direct complex matrix propagation, random unital mixtures and multivalued measurements, including a no-answer bin. Seed 92010, tolerance $10^{-10}$ for complete probability vectors. Break the symmetry by changing only the replacement probability. For the two fixed examples compare raw plus frequency after replacement with a .75 dividing line, 200 independent launches, total error allowance .02 in probability. Keep missing records adverse. A separation of those two examples need not constrain every unknown reader.

## Search log

~~~text
qubit simultaneous state measurement tomography unital gates ambiguity opposite Bloch vector initial correlations experiment memory spin flip qubit
quantum process testers state tomography unknown POVM shared randomness trusted transformations unitaries gauge SPAM identifiability
single photon exchange which path quantum eraser ancilla coherence path swap correlated detector witness phase measurement device independent
qubit tomography unknown detector unitary operations gauge freedom SPAM tomography gate set identifiability depolarizing gauge
state measurement tomography unitary transformations initial correlations ancilla process POVM unital qubit gauge freedom inversion Bloch
quantum process POVM testers discriminate qubit unital channels maximally mixed spin flip testers input state process tomography unital channels 2025 2026 qubit maximally entangled probe sufficient
unital qubit channel tester simulation correlated preparation measurement spin flip shared randomness gauge unitary operations tomography state
unital qubit channels discrimination arbitrary ensemble maximally entangled optimal all payoffs tester optimal unital Pauli Jenčová unital qubit channels universal comparison
Matsumoto universally optimal input unital channels qubit theorem generalized Pauli simulation universally optimal decision problem
~~~
