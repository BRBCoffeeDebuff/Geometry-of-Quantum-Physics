# 63A · Can an entangled reference improve the private input guarantee?

31 December 2026 UTC · [Source 613aa120](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/613aa120aed2928a125d6aceed39f6083789250f) · [Plan](../RESEARCH_PLAN.md)

## Scope and screen

Keep [62Z](private.md) and its proved range $gT\le\pi/4$. Allow any one input, possibly entangled with an untouched reference, and a single final binary decision on the accessible output and that reference. Each candidate must implement an input-independent channel on this launch. Optimize the smallest guaranteed difference of binary outcome probabilities. Compare with the four random probe score and the previous upper witness. Seek a one-variable geometric optimization of the signal rather than separate estimates of radius and angular variation. Test whether a suitable pair attains the same bound for all entangled inputs.

* [Minimax discrimination of two Pauli channels, Eqs. 18–19](https://arxiv.org/pdf/quant-ph/0507081#page=4), [Convex approximations of quantum channels, Eqs. 1 and 8–9](https://arxiv.org/pdf/1709.03805#page=2) and the [62Z channel literature](private-protocol.md) supply the ordinary trace-distance and diamond-norm comparisons. Two states or channels being compared can each be chosen from a set here. Restricted common transformations are a different problem.
* The projections of the disk and their attainment follow from [62Y](frame.md) and [62X](meridian.md). The scalar weighted arithmetic-geometric mean variational identity is elementary. Use these as prior. The remaining question is whether one pair saturates the resulting guaranteed signal including all reference probes. Selected preprints and citations only. No claim of priority.

## Fixed test

Primary observation at 0.5 for frequencies 0.25 and 1.25 in inverse-time units and transverse norm bound 1. Include $T=1/8,0.3,2\pi/17,4\pi/17,\pi/4$, the free limit and an additional wrapped phase. Refine a global angle grid with an interpolation error bound and compare an independent scalar search. Compute the two physical channels in the laboratory and compare their response to independent pure joint states, a maximally entangled input and the four local probes. Seed 630101, target $10^{-8}$ for final channel and signal checks apart from grid tolerance. Keep the less informative angle bound and an input-disclosure failure from 62Z. Use a signed bias allowance 0.003 and per-hypothesis risk 0.001. Count the primary design once.

## Search log

~~~text
site:arxiv.org optimal distinguishing phase covariant qubit channels diamond norm coherence difference entanglement discrimination generalized dephasing
site:arxiv.org minimax composite quantum channels robust diamond one shot symmetric group covariant qubit channels discrimination entanglement advantage Choi trace norm
site:arxiv.org qubit channel discrimination transverse Bloch plane distinguishability single shot diamond distance phase difference off diagonal
site:arxiv.org Grushin sphere attainable set linear functional support geodesics product two coordinates minimum time optimal control
site:arxiv.org geometric mean variational formula concave homogeneous infimum linear functions product matrix fidelity two variables arithmetic mean
site:arxiv.org bounded transverse noise Hamiltonian discrimination two frequencies optimal four input channel testing quantum control adversarial metrology 2026
site:arxiv.org Sacchi Pauli channels optimal discrimination without entanglement minimax weights two Pauli channels same basis
site:arxiv.org dephasing channels optimal discrimination without ancilla diamond norm random unitary Pauli channels
site:arxiv.org qubit minimax discrimination uncertain convex sets diamond norm channels least favorable pair single shot
~~~
