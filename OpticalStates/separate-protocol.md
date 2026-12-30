# 45S · Two independently randomized local phases

30 December 2026 UTC · [Source b62ee77](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b62ee77b308391bc5f80eb6f6fbd2b0b9260984f) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

For a fixed coherent pulse divided by a passive splitter with vacuum at the unused input, apply two private independent uniform phases to the outgoing arms including at the full settings. Neither phases nor other setting information reach the receivers except through the probes. Use the three settings of [45R](vacuumtest.md). Ask for the sharp minimum of the balanced double rate from the average full response. Allow arbitrary prior entanglement and test whether the proof can be made using just nonsignalling on the local photon number inputs. The dead time, gates, measured raw bits and external clock stay as before. Do not infer conditional nonsignalling from an averaged record alone.

* [Allevi et al., JOSA B, Eqs. (2)–(3), §5](https://doi.org/10.1364/JOSAB.30.002621) describe the Poisson mixture and beam splitting. [Cao et al., New J. Phys., Eq. (2.7)](https://doi.org/10.1088/1367-2630/17/5/053014) give the residual photon-number classes modulo the number of equally spaced phases. Use these optical identities as prior work. Randomizing one common phase and two independent phases are different operations.
* The two-variable lower bound at fixed marginals is the Fréchet–Hoeffding bound. See [Puccetti and Wang, Statistical Science, Theorem 3.1 and Eq. (3.2)](https://doi.org/10.1214/15-STS525). The likelihood ratio ordering is the classical [Neyman–Pearson lemma](https://doi.org/10.1098/rsta.1933.0009). [Tsitsiklis, pp. 167–182](https://web.mit.edu/~jnt/www/Papers/J020-88-detection_large.pdf) addresses a large number of sensors and fusion of messages. [Deshpande and Kulkarni, Part I, Theorem 5.1 in the preprint](https://arxiv.org/pdf/2307.01762) classify quantum advantage in a specified binary team problem. Our local observation alphabet can be infinite and only one joint coefficient sign is used. Look first for a direct combination of established results.
* [Benchmarking single-photon sources, Quantum, Eq. (13)](https://doi.org/10.22331/q-2022-12-13-875) bounds measurement errors relative to a reference counter model. Here receivers are unrestricted on a specified source family. See [45R](vacuumtest-protocol.md) for earlier nonclassicality and quantum input tests. Search included subsequent work on classification, sensor networks, phase averaging, single-photon experiments and fixed-marginal bounds. Some sources accessible only in abstract or preprint form. No priority asserted.

## Proposed comparison

1. Find a proof or counterexample at full mean .8 and $\mu=3.8$, including arbitrary losses internal to the receivers. Try exact support lines, a direct linear program of feasible responses and a small finite enumeration. Treat $\mu=1,3,10$ separately. Distinguish the role of vacuum. Check whether the proposed argument still applies to a common phase. Supply a control that uses relative phase.
2. Record the full click table of an extremizer and two conventional sources. Compare exact Poisson tails, independent truncated methods at increasing cutoffs and one finite phase alphabet. Aim for $10^{-8}$ agreement after tail control. Include additional input strengths and finite phase counts as numerical validation independent of selecting a score. Keep every failed reduction.
3. For one prospective decision use the calibrated interval [3.79,3.81], the [same one-photon, pair and background model](vacuumtest-check.md), .002 absolute error per measured rate, all launches and both one-sided risks below .01. Quantify the extra phase control or any required isolation. Compare precision and assumption count against the three probes. No new laboratory data.

## Queries

~~~text
1 site:arxiv.org independent phase randomization each output coherent beam splitter Poisson photon number anticorrelation detector-independent nonclassicality threshold single photon
2 site:arxiv.org phase randomization relative phase common phase beam splitter coherent sources correlated number dephasing independent phase photon number diagonal states detector
3 site:arxiv.org commuting quantum inputs semi quantum game non-signalling no advantage binary outcomes Fréchet inequalities shared randomness Bell signs jointly achievable negative
4 site:arxiv.org bipartite Bell inequalities monotone negative coefficients joint terms clicks two inputs all signs submodular local bound non-signalling no advantage
5 site:arxiv.org countermonotone coupling Fréchet Hoeffding lower bound two Bernoulli nonlocal no signalling correlation extremal joint across settings
6 site:arxiv.org bipartite optimization maximum weight independent set minimum cut vertex cover fractional bipartite polytope submodular energy pair variables binary antiferromagnetic
7 site:arxiv.org quantum nonclassical light measurement independent unknown detectors correlations phase randomized classicality criterion Poisson statistics coherent generalized phase
8 site:arxiv.org independent Poisson detector number lower bounds coincidence shot splitter arbitrary shared memory photon antibunching click detector response energy
9 site:arxiv.org extremal dependence concepts countermonotonicity Fréchet lower bound theorem Puccetti Wang 2015
10 site:arxiv.org threshold randomized likelihood ratio two Poisson distributions Neyman Pearson optimal detection randomized ROC Poisson noise
11 site:arxiv.org discrete phase randomization trace distance continuous number modulo coherent state fidelity few phases Cao phase randomization
12 site:arxiv.org phase randomized coherent beam splitter common phase Poisson photon number correlations phase averaging coherent state random optical preparation 2025
13 site:arxiv.org Bell nonlocality frustration free bipartite ferromagnetic graph inequalities no advantage no-signaling correlations binary inputs marginal pair all one sign
14 site:arxiv.org passive decoy states correlated phase randomized coherent states independent phase randomized output beam splitter photon number common phase correlations trace distance
15 site:arxiv.org detector independent nonclassicality 2025 2026 coherent pulses Hanbury Brown Twiss lower bound single photon detector response imperfect unknown
16 site:arxiv.org Fréchet bounds Bell inequalities nonlocal box probabilities marginals Hall positivity joint probability local measurement correlation binary
17 distributed hypothesis testing threshold structure independent sensor observations fusion AND binary decisions randomized policies detection person by person optimal Tsitsiklis Neyman Pearson theorem
18 site:arxiv.org sharp Poisson Neyman Pearson stochastic orders hockey stick privacy loss max likelihood ratio two rates Poisson threshold
19 "Decentralized Detection" Tsitsiklis likelihood ratio quantizer finite alphabet theorem optimal independent observations threshold detection
20 site:arxiv.org hypothesis testing simple Neyman Pearson lemma ROC randomized test theorem classical likelihood ratio 2024 tradeoff
21 site:arxiv.org no-signaling binary outcomes marginal probabilities joint Fréchet bounds fixed marginals Bell positivity theorem maximal nonlocality
22 site:arxiv.org application threshold policies nonlocal team decision shared randomness two agents quantum advantage binary actions loss function submodular
23 "The Quantum Advantage in Binary Teams" necessary sufficient cost no signalling local Deshpande 2026
24 site:arxiv.org Bell games no quantum advantage binary teams classification coordination local no-signalling costs observations 2025
~~~
