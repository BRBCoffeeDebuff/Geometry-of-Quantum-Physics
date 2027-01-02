# 50Q · Can the four-point contradiction survive errors in measured signs?

30 December 2026 UTC · [Source ffd4622](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ffd46229043d31be930b3f2cbaf3048cec05950d) · [Plan](../RESEARCH_PLAN.md)

## Fixed comparison

Take the [50O two diameters](oneslot-proof.md). The physical null is **any** common qubit-to-two-qubit channel with trusted input preparations and trusted local Pauli readouts. The illustrative alternative is the mathematical right-angle table. No physical source is known for it. Do not use unmeasured $YY$ values as observations.

## Prior work

[Rosset et al., Theorem 1](https://arxiv.org/pdf/1710.04710#page=7) ([published](https://doi.org/10.1103/PhysRevX.8.021033)) consider comparing quantum memories by games. [Dirkse et al., Theorems 1 and 2](https://arxiv.org/pdf/2002.12400#page=9) ([published](https://doi.org/10.1088/2058-9565/ab8d88)) handle systematic corrections and tests for randomized witness scores. [50G](triadtrial-protocol.md) covers the conditional binomial bound. The four-point table here supplies a different linear combination cancelling an unmeasured Pauli product. No measurement-device independence claim is intended. Literature coverage is incomplete.

## Design fixed before trial calculation

Use input order $+Z,-Z,+X,-X$. Test real vectors $(1,0,0,6)$, $(0,1,-1,0)$ and $(1,\pm3,\pm3,-13)$ respectively, chosen as short integer approximations to low eigenvectors of [50O's matrices](oneslot.py). Normalize their outer products by the absolute $YY$ contraction to eliminate the hidden coefficient. Expand in measured Pauli products. Sample one nonconstant term in proportion to absolute coefficient. Count agreement with its coefficient sign. Count missing or invalid records as agreement. Use one lower-tail test, a fresh hidden row at each trial, 500,000 scheduled launches, level 0.04 and 0.01 calibration risk. Budget 0.0005 systematic probability error downward. Target 90% ideal power. If missed, report the failure and indicative size required without changing the test. Check direct Kraus controls, the linear identity to $10^{-9}$ and model sensitivity to independent losses.

## Queries

~~~text
1 prepare measure witnesses Choi matrix postquantum beyond quantum Gleason steering trusted input four preparations binary outcomes channel testing sampling randomized entanglement witness
2 site:arxiv.org semiquantum games measurement device independent channel witness quantum memory channel robustness noise witness semiquantum Rosset
3 site:arxiv.org error robust entanglement witnesses randomized measurement scores confidence martingale measurement errors Dirkse witnesses
4 site:arxiv.org prepare measure four preparations postquantum steering common qubit channel detector independent calibration incompatibility robust witnesses finite experiment 2026
5 site:arxiv.org quantum channel certification four states single qubit inputs interval correlations Farkas lemma semidefinite witness hidden angular measurement outputs two parties
~~~
