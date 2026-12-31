# 56Z · How does a finite counter change the high-brightness requirement?

31 December 2026 UTC · [Source bfeec05](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bfeec05dda580aa725fc42b66d2850f528a86e5b) · [Plan](../RESEARCH_PLAN.md)

## Comparison before the limit

Use the [56Y experiment](allthresholds-proof.md) on one pair of preparations. Hold background $b>0$ and late variance $0<\epsilon<1$ fixed. Increase pulse mean $\lambda$. The display clips a Poisson number at $K\ge1$. Determine the leading cost law for fixed $K$, for an unlimited display and for caps that grow with brightness, including whether some intermediate growth just keeps a fixed cost per mean count possible. Check whether a single upper tail already certifies the leading cost. The reader may be optimized for the pair. Require exact output laws even at very small probabilities, then challenge that premise using finite precision.

## Prior work and access

* [56Y's screen](allthresholds-protocol.md) covers Gaussian rearrangement, entropy control and exact comparison of ordered outputs. [56W](manymarks-proof.md) supplies an exact random writer for unlimited counts without feedback and [56U](counttail-proof.md) gives the normal quantile asymptotic for a fixed Poisson mean. [Harremoës, §8, Corollary 3 Eq. 8](https://arxiv.org/pdf/1601.05179#page=25) ([Kybernetika](https://doi.org/10.14736/kyb-2016-6-0943)) relates Poisson tails to standard normal quantiles via signed likelihood. These estimates are prior work.
* [On reverse hypercontractivity, Theorem 1.14](https://arxiv.org/pdf/1108.1210#page=5) concerns Markov mixing and two-set probabilities. [Second-order converses, Theorem 2.4](https://arxiv.org/pdf/1812.10129#page=19) considers a different hypothesis test with product samples. [Tsang, Prop. 3](https://arxiv.org/pdf/2103.08532#page=3) ([Quantum](https://doi.org/10.22331/q-2021-08-19-527)) treats a Poisson relative entropy. [One-bit quanta image sensor, Theorem 4](https://arxiv.org/pdf/2208.10350#page=10) considers saturation in an imaging setting. These comparisons do not by themselves determine the cost of exact synthesis after a fixed unobserved noise increment.
* Search included reverse concentration, high-power signaling, censored counts, shot noise, control, detector saturation and optical imaging. Public references and selected citations only. No priority claim.

## Further screen on precision

[Ray and Schmidt-Hieber](https://arxiv.org/pdf/1608.01824#page=52) discuss approximate comparison with total variation and [one-bit sensor noise](https://arxiv.org/abs/2203.06086) concerns the measurement context. Indexed matches. Here the blank remains exact while the second input can incur an absolute probability error.

## Tests fixed here

Compare finite upper and lower bounds to [56Y's independently optimized values](allthresholds-data.csv) in the overlap range. Use direct Poisson and normal functions when resolved and log-space tails or analytic enclosures outside that range. Include different late fractions, fixed and increasing caps, high backgrounds and the zero-late-noise limit. Check the size of finite corrections instead of inferring convergence from a fitted exponent. Quantify the number of trials needed to resolve a saturated miss rate and state exactly what remains measurable. Use $10^{-7}$ as the absolute probability tolerance where resolved.

## Queries

~~~text
1 Gaussian channel reverse hypercontractivity entropy lower bound large deviation hypothesis testing small set expansion Gaussian correlated rare events lower bound probabilities
2 site:arxiv.org Ornstein Uhlenbeck semigroup sharp relative entropy decay Gaussian measure e−2t exponential entropy dissipation entropy contraction
3 site:arxiv.org correlation Gaussian tail rare events Borell reverse hypercontractivity two-set asymptotics low probabilities noise stability
4 site:arxiv.org Gaussian channel feedback binary high power signal fixed false positive minimum energy missed detection exponent terminal noise standard receiver
5 optimal cost synthesis Poisson saturated detector large deviations Gaussian quantiles entropy capped Poisson distribution phase transition level growing intensity
6 site:arxiv.org Poisson photon counting saturation high flux quantized Poisson channel Chernoff relative entropy under censoring detection error exponent
7 site:arxiv.org Gaussian two-function inequality reverse small-set expansion hypercontractivity Mossel Oleszkiewicz Sen gaussian exponential square roots probabilities two rare events Borell
8 site:arxiv.org feedback control minimum energy achieve probability of terminal set Brownian motion relative entropy rare event Schrödinger theory square root exponent
9 site:arxiv.org Poisson hypothesis testing high intensity counting saturated censored upper limit deadtime counts large deviation likelihood ratio
10 site:arxiv.org Gaussian channels noise output relative entropy lower bound KL probability of rare binary event with additive noise cost inverse control maximum probability
11 site:arxiv.org large deviations of Poisson tail normal quantile gaussian inverse approximations poisson upper lower tails inverse Mills temme
12 site:arxiv.org source simulation Poisson from Gaussian terminal conditional control relative entropy minimum saturated Poisson outputs
13 site:arxiv.org large deviations Poisson tail probabilities sharp bounds KL divergence factorial Stirling Proposition Teicher
14 site:arxiv.org exact inequalities Poisson tails normal signed log likelihood Harremoes Tusnady inequality Poisson Gaussian quantile upper lower bounds
15 site:arxiv.org Poisson upper tail Chernoff bound tight Canonne simple tail bound Poisson distribution
16 site:arxiv.org Poisson detector censoring saturation maximum number photons quantization QIS high photon limit noise
17 site:arxiv.org Blackwell comparison approximate deficiency total variation simulation postprocessing binary statistical experiment randomization criterion Le Cam
18 site:arxiv.org detection censoring very high brightness binary photon noise no observed zeros probability confidence limit quanta image sensors saturation Poisson
~~~
