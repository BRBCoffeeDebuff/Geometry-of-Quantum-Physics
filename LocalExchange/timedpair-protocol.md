# 66Y · How much can three lamps gain from a blurred clue about their partner?

31 December 2026 UTC · [Source faee1dbf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/faee1dbf2e94ab9b179268d9593e506e0069f1ce) · [Plan](../RESEARCH_PLAN.md)

## Screen

Revisit the [66W](watchedtap.md) equal pairs with complete histories as the inputs. Conditional on all prior instructions, each active station receives one of two known distributions depending on which partner is present. Fresh local randomizers are independent across stations and hidden from the receivers. Any randomized binary decision on the local observation is allowed. Maximize the sum of disagreement probabilities. Seek an exact reduction to two binary tests. Ask whether just one scalar distance between a lamp's two input distributions suffices.

* [30N](../Absorption/locality-proof.md) gives the timing loophole. [30O](../Absorption/shuffle-proof.md) and [30P](../Absorption/noise.md) already treat local randomization, field-noise costs and total variation bounds for a **four-station** score. The latter deliberately gives up a Gaussian sharpness claim. The three-station pair score only needs a probability of different bits. [Kujala and Dzhafarov, Theorems 13–14](https://arxiv.org/pdf/1503.02181#page=9), [Foundations of Physics](https://doi.org/10.1007/s10701-015-9964-8), already solve compatibility inequalities for binary cycles with measured discrepancies. Our constraints are on the conditional observation laws before any decisions, including their full tradeoff between two error rates.
* The Neyman–Pearson test and the equal-covariance Gaussian formula are standard. See [Dong, Roth and Su, preprint Eq. (6)](https://arxiv.org/pdf/1905.02383#page=10), [published](https://doi.org/10.1111/rssb.12454), and [Cohen, Rosenfeld and Kolter, Theorem 1](https://arxiv.org/pdf/1902.02918), ICML 2019. Searches included decentralized testing, timing leaks, disturbance, later interferometry work and correlated decisions. The question here is the attainable **three-pair** score. No priority assertion.

## Comparison

Compare two uniform arrival windows of length 10 shifted by 1 time unit, and a binary noisy partner indicator with the same total variation distance. For a Gaussian timestamp with two means separated by $d$ standard deviations, compute the optimum or bracket it to $10^{-6}$ at $d=.1,.25,.5,1,1.5,2$, and at equal total variation .1. Give any limits of the numerical bracket. Check finite channels by enumerating all deterministic rules, including a held-out asymmetric table. Refine continuous integration independently of any optimization. Include common access to the private randomizer as a broken control.

Primary proposal uses the uniform arrival windows on all three lamps, with .03, .96, .01 number weights, .85 efficiency and .0001 false probability per station in a gate wide enough to admit either window. The delays are added after interference. Collect all patterns, including out-of-gate and missing flags. Use 20,000 launches with independent uniformly chosen settings, seed 66025, and reject the local score model above .772, allowing .012 adverse bias. If a time unit is 1 ns, use a gate covering both windows plus independently determined pulse and jitter margins. The receiver may resolve times perfectly. Its only setting information must come from the specified local observation and prior seed.

## Search log

~~~text
site:arxiv.org triangle inequalities cyclic binary contextuality with inconsistent connectedness total variation distributions signalling errors Specker anticorrelation optimum
site:arxiv.org randomized smoothing Gaussian noise optimal total variation robustness certified input distributions Neyman Pearson Cohen
site:arxiv.org finite precision noncontextuality inequality measurement cross talk disturbance quantum tests Specker compatibility loophole disturbance bounds detector response hidden variable
site:arxiv.org coherent state displacement noisy signal detection binary receiver additive Gaussian noise photons on off detector no click probability displaced Fock state detector efficiency
site:arxiv.org randomization noncontextuality test small optical misalignment hidden variable detector thresholds smooth Gaussian noise precision loophole classical interferometer classical light
site:arxiv.org overcomplete measurements phase randomization no click photon displaced mode mismatch dark counts classical fields indistinguishable pulse tag receiver
site:arxiv.org 2026 finite precision contextuality loopholes continuity hidden variable models operational equivalence field quantum optics interference prepare reset noisy measurement
site:arxiv.org binary triangle distributed hypothesis testing Gaussian ROC optimal team decision decentralized detection anticorrelation nonlocal game imperfect inputs success probability
site:arxiv.org two players anti coordination correlated Gaussian noisy signals conflict game threshold ROC extrema XOR correlated equilibrium team decision gaussian
site:arxiv.org quantum contextuality triangle game noise imperfect setting information Gaussian optimal detectors XOR measurement dependent distribution
site:arxiv.org Gaussian isoperimetric Bobkov function inequalities Mills ratio probability Gaussian quantile robust binary decentralized detection total variation product normal distributions tests
site:arxiv.org Gaussian trade-off function hypothesis testing Neyman Pearson Gaussian distribution ROC Dong Roth Su definition Gaussian differential privacy
site:arxiv.org triangle Bell inequality noise imperfect controls hidden communication measurement dependent local detectors Gaussian binary contextuality minimum error case tags detection time
site:arxiv.org Mach Zehnder delayed choice arrival correlation optical randomized time delay hiding information detectors timing tags quantum optics
Dong Roth Su Gaussian differential privacy DOI 2022 Gaussian hypothesis trade off function eq 6
~~~
