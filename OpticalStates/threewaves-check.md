# Can one instrument compare all three pairs?

[Explanation](threewaves.md) · [Proof](threewaves-proof.md) · [Literature](threewaves-protocol.md) · [Code](threewaves.py) · [Figure](threewaves_plot.py)

Use the [pinned optical environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/threewaves.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/threewaves_plot.py
~~~

## Checks and controls

* [Direct filter checks](threewaves-data.csv) compare a pair of transmissions on wave amplitudes, a matrix on density coordinates and the formulas for unnormalized branch masses and normalized matches. Compare $p=.5$ with .7, .25, .02, .99 and the endpoints. Include $s=.61,.999$ and endpoints, omitting a zero-mass preparation. All resolved discrepancies below $10^{-9}$. With $p=.02,s=.2$ the sum falls **below** the mixed-history ceiling by .04677. The universal balanced conclusion does not extend to every imbalance. At $s=.999,p=.5$ the predicted excess is about $6\times10^{-14}$. The analytic sign is more reliable than a floating-point subtraction.
* [Numerical searches](threewaves-opt.csv) vary unequal distances on $[0,6]$ and separately two angles on $[0,\pi/2]$. Differential evolution at population multipliers 12 and 32, seeds $45260+i+$ multiplier with zero-based weight index $i$. All maxima within $10^{-9}$ of the limiting analytic values. At weight $27/16$ the algorithm goes to a long, almost degenerate side. The finite tangent case is separately checked at $r=2/3$. No finite box establishes the bound at infinity.
* [Number expansion](threewaves-number.csv) builds coherent states using the occupation recursion from the vacuum coefficient. Keep absolute normalization, no renormalization after truncating. At cutoff 8 one asymmetric case misses by .00119. In the distant case the omitted mass is nearly one even though the tiny overlap is exact with vacuum. At cutoff 128 the errors and omitted masses are below $10^{-9}$. [Random mixtures](threewaves-mix.csv) check 2,000 common mixtures in four coordinates, seed 4526. Their extrema are checks, not statistical limits.
* Reversing the sign of one component of $(1,s)$ in just one of the two variations changes its first match to $(1-s)^2/[2(1+s^2)]$ and the mutual match to zero. The score is now exactly 1. The three powers have not changed. A phase-insensitive calibration will miss this failure.

## Published data already available

[Giordani et al., preprint Table I](https://arxiv.org/pdf/2104.09235#page=6) report three pairwise photonic overlaps with uncertainties using multiphoton interference. Use $A=r_{AB}, B=r_{BC}, C=r_{AC}$ as printed. [All four rows](threewaves-prior.csv) are retained. Their S1 gives $.648+.630-(27/16)(.140)=1.04175$. Moving each entry adversely by its printed uncertainty gives .984. This is a sensitivity box, not a confidence interval. The published significance for their different common-basis inequality cannot be transferred to ours. The other three central scores are below one. The paper was seen before fixing our analysis, and its calibration and selection procedures differ. No claim of experimental rejection.

## One prospective test

Use a heralded single excitation, two matched paths or linear polarizations, and an inverse preparation followed by a fixed return port and its complement. Choose three **direct** settings for normalized vectors proportional to $(1,1),(1,s),(s,1)$ at $s=8/(27+\sqrt{665})$. These are angles $\pi/4,\arctan s,\pi/2-\arctan s$ in the real amplitude plane. Direct rotations avoid conditioning on passing different filters. They test a proposed common representation of these preparations. Equating them to normalized outputs of a physical filter requires an additional comparison with the actual filter, including its rejected events.

Independently establish that the designated analyzer is the model's verification. For coherent preparation verification a matched displacement and a vacuum test give the Gaussian rule. For one excitation the inverse rotation and a port measurement give a projection. Calling an arbitrary port power a coherent-state verification would invalidate the interpretation. In particular the same angle dependence occurs for normalized classical field powers. The narrow null is that **these actual match probabilities** have one common Gaussian-distance representation, possibly randomized across triples.

Randomize pair choices in advance, independent of the source and receiver. Take 5,000 independent launches per pair, 15,000 in total. Count a return as exactly the designated port reporting in a fixed clock window. Keep neither, opposite-only and double reports as nonreturns and retain the full table. At ideal alignment and single-photon efficiency $\eta$, the four probabilities per pair of overlap $K$ are $1-\eta,\eta K,\eta(1-K),0$ in neither, designated-only, opposite-only, double order. Include external heralds even if the signal is lost. Record timestamps and recover between gates.

Require a common multiplicative efficiency $\eta\in[.89,.91]$ calibrated separately from the three comparisons. Bound any additional absolute bias by .002 per rate. Include mode and angle errors, efficiency mismatch, missed gates, dark counts, stray photons, multiphoton probability and residual recovery effects in that allowance. For example, assigning .0005 each to the pair angle error in radians, the chance of a contaminated launch, total dark probability and residual response mismatch suffices by a union bound and $|d\cos^2\theta/d\theta|\le1$. These are requirements for this design, not demonstrated specifications. Test access to route labels and reject the interpretation if the measuring device learns which unknown input it is comparing.

Use **only** the raw score $\widehat A+\widehat B-(27/16)\widehat C>.965$ for rejection. The null mean is at most $.91+.002(2+27/16)=.917375$, and the reference mean at least $.89(1+4/27)-.002(2+27/16)=1.01447685\ldots$. Independent bounded trials give one-sided Hoeffding bounds $\exp[-2ng^2/(2+(27/16)^2)]$ at distance $g$ from threshold. [Size and miss](threewaves-test.csv) are below .00930 and .00642. At 4,500 per pair both exceed .01. The unweighted score, other transmissions and the envelope are design analyses, not additional tests on the same sample. This is a proposal. Standard quantum mechanics already predicts the violation.
