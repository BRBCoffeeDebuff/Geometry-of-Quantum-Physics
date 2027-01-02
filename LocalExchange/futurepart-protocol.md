# 91R · Does an unreceived ending determine an earlier record?

2 January 2027 UTC · [Source aa469098](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa469098a001b6e1c3ff8c33df4604885a19fa92) · [Plan](../RESEARCH_PLAN.md)

## Is the future doing any work?

[91P](unusedwave.md) predicts eligibility by matching the **unreceived** end of a signal to the unused waveform. Before treating that as a physical mechanism, calculate the largest possible confidence of a named early answer using arrived modes alone. Try to express the deficit as the least squared mismatch on the missing end, prove invariance under a future-only operation and perturb the exact match. Compare finite error tolerance with strict zero-error decisions.

* [Croke et al., manuscript (6)–(7)](https://arxiv.org/pdf/quant-ph/0604026#page=2) give the known maximum-confidence method, used already in [91P](unusedwave.md). [Experimental follow-up](https://arxiv.org/abs/quant-ph/0610237). [Tadej and Życzkowski, (65)](https://arxiv.org/pdf/quant-ph/0512154#page=18) give the four-slot Hadamard family. Use $u=i\exp(ia)$ with $u=\exp(i\theta)$. No claim for the family or general state filtering.
* [Beckman et al., Theorem 2](https://arxiv.org/pdf/quant-ph/0102043#page=4) discuss semicausal operations and equality of reduced states. [Delayed-choice comparison, §3](https://arxiv.org/pdf/2307.14687#page=8) concerns an eraser. The local trace identity we need is elementary. Here the question is whether a least distance calculated in missing time bins has any extra physical content once the input templates are constrained. Searches used indexed material and open manuscripts. No priority claim.

## Test before calculation

Use columns 2–4 of (65) as equally likely single-excitation preparations, column 1 unused. Compare a fixed sum port on the first two slots with an optimized announcement of the first label. Sweep $\theta$ including zero and $\pi/2$. A later unitary on only slots three and four should leave every early statistic unchanged. A label-dependent later modulation can invalidate full orthogonality. Retain this broken case. Hold out larger codes and two or more spare modes. Compare direct eigenvalue, prefix projection and tail residual within $10^{-8}$, seed 91018.

For one null test use $\theta=\pi/3$ and choose identity or a half-turn of the last slot independently **after** the first two slots and their record are sealed. Record both early ports and silence or corrupted gates on every trial. With 100000 independent attempts per arm, test raw sum-port probability for the third label on a separate fixed-label block, pooling nothing by future detector outcome. Use a two-sided threshold $.002+2\sqrt{\log(800)/(2N)}$, total risk .005. Bias allowance .002 is for an independently calibrated differential change. Forecast a timing leak that makes the second slot use $u=1$ instead. Other comparisons are diagnostic. Distinguish quantum probabilities from classical intensities.

## Search log

~~~text
site:arxiv.org delayed choice quantum eraser no signaling reduced density matrix trace preserving operations later detection early outcome Wheeler delayed choice apparent retrocausality
site:arxiv.org semicausal no signalling quantum operations causality bipartite local trace preserving maps quantum channels Beckman
site:arxiv.org maximum confidence quantum state filtering error rate single state versus remainder confidence qubit inconclusive rate quantum hypothesis testing Neyman Pearson tradeoff pure vs mixed effects closed solution
site:arxiv.org quantum state filtering unambiguous discontinuity linearly dependent states robust maximum confidence small error asymmetric single state against two states
site:arxiv.org 4 by 4 complex Hadamard matrix parameter family Fourier matrix F4 Tadej Zyczkowski classification Eq
site:arxiv.org robustness of unambiguous single photon time bin discrimination small phase errors maximum confidence detection experiment
~~~
