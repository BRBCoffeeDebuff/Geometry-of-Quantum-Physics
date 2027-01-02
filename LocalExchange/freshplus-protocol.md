# 92K · Can a replacement calibrate a reader that remembers?

2 January 2027 UTC · [Source feab86b9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/feab86b9e13f0c0ede0fe5938ab1cf1e27bbbd7c) · [Plan](../RESEARCH_PLAN.md)

## Is a known phase enough to calibrate a measurement with memory?

Compare two sign decisions chosen independently after a joint source and memory state has been prepared. On signal trials apply either identity or the relative half turn to a path qubit. On calibration trials replace that qubit by a fresh plus and then apply the same equally likely sign. Leave the memory untouched, suppress the switch record and use the same arbitrary binary measurement. Target the real path coherence $x=\operatorname{tr}(X\rho_Q)$ of the original optical marginal. Also try secretly exchanging the paths with probability one half before encoding and compare the best guarantees. Do two success rates give a sharp bound even with arbitrary quantum memory?

## Originality screen

* [Quantum Coherence Witness with Untrusted Measurement Devices, Phys. Rev. Lett. 123, 090502 (2019)](https://doi.org/10.1103/PhysRevLett.123.090502) uses trusted test states and an effective measurement on the qubit, [Eqs. (10)–(15)](https://arxiv.org/pdf/1908.05022#page=7). Here a correlated memory can prevent a single inferred qubit effect from applying to all preparations. The calibrated input must have the original marginal memory.
* [Pollock et al., Fig. 1 and the definition on pp. 2–3](https://arxiv.org/pdf/1801.09811#page=2) give the causal break by replacement, leaving environmental memory. [Branciard, supplementary part B](https://arxiv.org/pdf/1304.2071) uses geometric inequalities for errors on a common state. [Matsumoto, Theorem 5.3](https://arxiv.org/pdf/1209.2392#page=14) does not cover this replacement. The angle inequality, channel replacement and random averaging over swaps are standard tools.
* Searched the accessible papers, references and later work under coherence detection, correlated preparation and measurement, and robust self-testing. The remaining comparison is the exact two-rate region with the same unrestricted receiver memory before and after replacement. No exhaustive priority or publication claim.

## Design and failure

Predeclare analytic bounds for signed contrasts $d=2P-1$ on signal and $a=2Q-1$ on calibration, with lower confidence limits on both. The direct comparator is one photon, real coherence .94, symmetric binary response with visibility .98, and no memory. It predicts $P=(1+.94\times .98)/2$ and $Q=.99$. Ordinary intensities with an affine port response predict the same means. Try correlated phase offsets, a receiver that knows the switch and a reader that discards its memory. A counterexample at any memory size refutes a universal inequality.

Use 50,000 independent launches per arm, exact one-sided .0025 binomial limits, .001 adverse bias per success, all missed logs wrong. Primary comparison uses the hidden fair exchange. Reject $x\le .88$ only above .88 after allowances, total risk .005 given calibrated operations. The unswapped calculation is a design comparison on synthetic data only. No pooling. Generate random quantum effects and states, solve the extremes by an independent check and test saturating examples to $10^{-9}$. Seed 92011.

## Search log

~~~text
measurement device independent quantum coherence certification correlated source detector memory trusted inputs tomography imperfect probe measurement quantum phase discrimination
quantum tester causal break initial correlations calibration replacement channel bound entanglement interference detector arbitrary source measurement shared randomness
measurement device independent coherence witness source measurement correlated trusted inputs phase interference probe memory qubit
interleaved test signal calibration self-testing preparation and measurement shared randomness quantum correlations state fidelity trusted qubit reference
"Quantum coherence witness with untrusted measurement devices" correlations between preparation and measurement memory source subsequent coherent witness devices independence coherence 2025
Gram matrix angle triangle inequality Landau Pollak quantum qubit calibration distinguishability preparation measurement error calibration partially trusted apparatus correlation shared ancilla
Ozawa Branciard error disturbance relation vectors measurement calibration observable state dependent error Cauchy Schwarz geometric inequality
non-markovianity process tensor causal break reprepare independent input conditional measurement memory Pollock
untrusted measurement coherence witness measurement calibration source memory correlated semi device independent qubit states detectors correlations initial devices 2026
"coherence" "measurement-device-independent" "correlated" probe states untrusted measurement shared randomness state measurement correlations qubit measurement quantum resource certification 2025 2026
self testing prepare measure "shared randomness" state overlap trusted transformations self-test qubit semi-device-independent relative Bloch overlap tester shared quantum memory
~~~
