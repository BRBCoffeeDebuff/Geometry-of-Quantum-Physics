# 91Y · Can the best single payment always have the same size?

2 January 2027 UTC · [Source 3e15e1e0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3e15e1e0ac0a2959ef88565c8535b7eb8f55105e) · [Plan](../RESEARCH_PLAN.md)

## Does optimizing the time also choose a common amount?

Keep the shared beginning and opposite endings in [91X](onememory.md). Allow silence, but if a positive payment occurs require that the cumulative load jumps once to a fixed $d$ in $(0,1]$ and stays there. Let the designer choose the best $d$ jointly with every optical operation and every possible trigger time. Can such an instrument match the freely valued load? Identify equality cases and keep the target scale separate. This concerns a binary powered load. A quantized optical source and a load limited to two levels are distinct assumptions.

* [Wallden, Dunjko and Andersson, 2014, Eqs. (1)–(3)](https://arxiv.org/pdf/1312.5205#page=2), [published paper](https://doi.org/10.1088/1751-8113/47/12/125303), give minimum-cost measurements and the Holevo and Yuen–Kennedy–Lax conditions. The terminal two-action on/off decision is ordinary Helstrom discrimination after rescaling the priors. Treat it and [binary posterior estimation](firstamount-protocol.md) as prior.
* Compare [classical scalar quantization §5.4](https://pfister.ee.duke.edu/courses/ecen455/digicomm.pdf#page=91), [2026 sequential decision preprint, abstract only](https://arxiv.org/abs/2604.15393) and [91X's related work](onememory-protocol.md). A fixed posterior distribution could be quantized classically. The allowed quantum measurement here changes that distribution, with a fee for waiting at every date. The recent preprint's PDF was inaccessible in this search. No equivalent scheduled payment theorem verified in the accessible material. No priority claim.

## Comparison before computation

Use [91X's](onememory-protocol.md) eight early bins, terminal weight $9/32$, and equal priors. Find an all-calibrations bound over $0\le d\le1$ with a rational certificate, targeting width below $10^{-7}$. Compare an independent terminal optical rotation and direct time-resolved scoring, including waiting, forced $d=1$, a fully variable controller, and identical-input blanks. Hold out uneven wave weights and terminal penalties above one, check boundaries near complete early readout, and find a case with no advantage. Numerical loss check $10^{-8}$ at fixed settings, seed 91025.

One proposed test of a fully variable controller against the best universal size on this task. Use 3000000 independent fair launches at the specified weights. Keep all logs. Compute the average weighted squared error, replace lost records by the maximum, and add .00075 adverse calibration bias and a one-sided .005 Hoeffding allowance. Reject the common-size performance hypothesis if the result is below the certified floor. Calibrate source, mode delay and purity, silent-blank response, trigger timing, reference phase, load and scale separately, or refrain from applying the bound. Forecast losses. Test one schedule only. The goal is to establish whether fixing the jump could be a consequence of the stated optimization, even with a fitted size. Conventional quantum physics predicts both designs.

## Search log

~~~text
site:arxiv.org binary quantum hypothesis testing single fixed nonzero decision action posterior least squared loss one bit quantizer Helstrom quantum decision cost general Bayes
site:arxiv.org binary-state discrimination posterior minimum cost optimal measurement two quantum states arbitrary cost matrix unequal priors qubit Helstrom formula
one-bit Bayesian quantum estimation quadratic loss exact binary parameter threshold quantized optimal Personick posterior two valued output Alice
quantized posterior means estimation restricted decisions squared loss binary one bit binary observations Lloyd Max quantization Bayes estimator zero reproduction level constrained decision Bayesian
quantum sequential fixed prize optimal stopping state discrimination two quantum states binary time resolved cost asymmetric penalty early action single excitation arrival receiver
site:arxiv.org sequential quantum discrimination two pure states finite horizon optimal stopping sampling cost no decision time bins price rejection fixed payoff measurement
site:arxiv.org quantum receiver optimal early decision binary measurements finite duration single photon arrival sequential wave packet coherent state optimal control
site:arxiv.org binary pure state discrimination general bayesian loss posteriors Katz Samorodnitsky 2025 tradeoffs subsequent measurements quantum decision error cost
site:arxiv.org minimum cost quantum state discrimination Helstrom two pure states unequal cost matrix Wallden error rate optimal minimum cost
site:arxiv.org "Minimum-cost quantum measurements" cost state discrimination two states cost matrices Wallden follow up loss Bayes 2025 sequential quantum copies
Minimum-cost quantum measurements for quantum information published doi Wallden
"Projected Dynamic Programming for Sequential Quantum State Discrimination" copies discretization 2604.15393
site:arxiv.org two pure states unequal priors Helstrom error probability minimum overlap binary state discrimination exact bound decision
~~~
