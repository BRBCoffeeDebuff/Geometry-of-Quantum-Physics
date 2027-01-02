# 88E · Can a receiver save photons by waiting only on difficult launches?

2 January 2027 UTC · [Source 66ae498f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/66ae498f5ff925999bec929f288d87204219ab37) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior

Take the repeated binary source of [88C](zzcopies.md), now with a sequential receiver. Charge for each photon requested. Allow adaptive measurements, storage and arbitrary joint decisions on photons already obtained. No querying or altering the source setting. Distinguish mean error at most $\delta$ from error at most $\delta$ on **every** nontied launch. Ask for the optimal rate in mean requests. Seek a lower bound on the complete survival curve from the fixed-copy optimum, including a coefficient from [88D](zzlimit.md). Try to reach the rate by classical batching of the fixed array. Test whether zero error can be reached by allowing an unbounded delay.

* [Ekström and Vaicenavicius, §1](https://doi.org/10.1051/ps/2015012) pose a classical sign-of-drift stopping problem with observation cost. [Jang et al., Theorem 2](https://arxiv.org/pdf/2402.10429#page=5), arXiv version, give infinite prior-mean cost under a frequentist guarantee for their arms. [Russo and Pacchiano, Theorems 3 and 4 and p. 8](https://arxiv.org/pdf/2612.24843#page=8), preprint, already obtain the inverse-error rate at exponent one for Bayesian best-arm identification. Late guesses and declining confidence are prior. Our two-mode calibrated probability can be treated as classical coin data for an upper bound. The lower bound must survive even a joint coherent receiver.
* [Martínez-Vargas et al., Eq. (18) and p. 5 pure-state case](https://arxiv.org/pdf/2011.10773#page=5), [PRL](https://doi.org/10.1103/PhysRevLett.126.180502), use survival and unambiguous decisions to achieve zero error on a **known pair** of distinct pure states with finite mean. [Simpson, Palias and Jose, Theorem 3](https://arxiv.org/pdf/2605.04915#page=3), preprint, give error exponents for a singleton against a composite set under an expectation constraint. Our two continuously approaching families have a common boundary and the prior averages over it.
* Public searches covered sign testing, classical bandits, later sequential quantum results and earlier stopping work. No comprehensive priority assessment. Focus on what changes for this particular continuum and receiver.

## Design

Primary 70/30, duration 4. Hold out 50/50 at 4 and 25/75 at 2. Use fresh batches of $4^j$ photons starting at $j=1$ and ending at $j=L$, $L=2,\ldots,8$. At an early stage require the distance of the fraction from half to exceed $\sqrt{(L-j)\log(2)/4^j}$, otherwise defer. At the last stage break tied counts fairly. Include a broken fixed-confidence boundary, a fixed-size majority and an independently sampled verification of the primary case at $L=6$. Use numerical integration with separate refinement to $10^{-5}$ relative in means, Monte Carlo seed 8805, 100,000 blocks, tolerances five estimated standard errors. Keep the full stopping distribution including the deadline. Distinguish numerical evidence for the chosen boundaries from optimal rates. Set a lab rejection rule for one new comparison.

## Search log

~~~text
Bayesian sequential sign test optimal stopping normal drift expected sample size fixed error smooth prior near zero Chernoff Bather
site:arxiv.org Bayesian best-arm identification expected sample complexity delta prior gap Russo Pacchiano 2026
site:arxiv.org Bayes sequential testing drift sign prior cost per observation small c Chernoff Bather Wiener process Ekstrom Vaicenavicius
site:arxiv.org Bayesian best arm identification expected sample size fixed confidence small gaps prior 2025 2026 infinite mean
site:arxiv.org quantum sequential hypothesis testing expected copies pure states unambiguous stopping time symmetric states Wald optimal 2026
site:arxiv.org adaptive discrimination sign of unknown pure states copies expected number sequential quantum tests composite hypotheses
site:arxiv.org local minimax Bayesian quantum sequential testing pure states mean sample complexity threshold adaptive stopping infinite expected
site:arxiv.org sign of drift unknown magnitude cost per sample integrated risk Bather Bayes optimal decision bandits gap
online sequential hypothesis testing distinguish sign Bernoulli prior mean number of samples 1/delta average Bayesian complexity
site:arxiv.org 2026 adaptive optimal stopping best-arm Bayesian prior frequentist delta-correct infinite sample average identification near ties
unknown bias coin flip less or greater half sign sequential testing average problem Bayesian stopping Farrell boundary expected samples
site:proceedings.mlr.press "Fixed Confidence Best Arm Identification in the Bayesian Setting" Jang Komiyama
"Bayesian sequential testing of the drift of a Brownian motion" published DOI bounded cost
site:arxiv.org "Quantum Sequential Hypothesis Testing" 2026 mixture continuous unknown states unambiguous sequential discrimination
site:arxiv.org sequential quantum "composite" states expected stopping time Chernoff adaptive strategy quantum hypothesis testing 2026
site:arxiv.org "The Shape of Sample Complexity" prior bayesian sign threshold Jang 2026
~~~
