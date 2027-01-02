# 68E · How many different failures does a repeated payment require?

31 December 2026 UTC · [Source e74d6e65](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e74d6e65cb513175cb2cfe4dcb903fd6751f0074) · [Plan](../RESEARCH_PLAN.md)

## Scope and overlap

Reduce [68D's](tiltedports.md) available reserve and bring the two analyzers closer. Keep both fixed assignments and an independent fair analyzer choice after commitment, with **the whole incident waveform program independent of all settings in the block**. Count disjoint groups of four identical payments greedily in a valid record. Call this count $J$. Test whether the average of $2^J$ on complete records, with zero for a defective block, is at most one. The letter $J$ here counts groups and has no connection to the phase rotation. Try flipping all four settings within each selected group. The concern is whether two different paid records can point to the same modified setting string. Compare an ordinary fixed partition. A run model which rereads earlier settings is a control.

* [Recurrent composite events, J. Appl. Probab. 4 (1967), 34–61, abstract](https://doi.org/10.2307/3212298) explicitly considers either a success run or a failure run, following Feller §13.8. Standard renewal counting and waiting-time calculations are prior. [Cullina and Kiyavash, §§II–III, especially fractional relaxations](https://arxiv.org/pdf/1405.1464#page=2), preprint version, describe disjoint packing for combinatorial channels. Here both the locations of the groups and the number of counterfactual strings depend on the actual optical payments. [Game-theoretic statistics, pp. 4 and 7](https://arxiv.org/pdf/2210.01948#page=4), preprint version, cover nonnegative tests and products. Use the established probability tools. [68C](shortwords-protocol.md) and [68D](tiltedports-protocol.md) cover detector and setting precedents. Access limited to indexed sources and accessible texts. No priority claim.

## Design before deriving or testing

Squared overlap .96000 within .00001, total reserve .04, launch ceiling and payment lower bound within .0000005 of one. No other income or transfer, same optical map on every mode. Require a full heat and supply audit. Check virtual energy bounds up to 128 gates and explicitly try relaxing that calibration. Feedback control at exactly .96 with the same total reserve. Count the first available group, then start fresh after the fourth letter. Blanks, missed or multiple payments and failed audits score zero for the block.

Compute the exact count distribution for fair clean independent photons via two approaches. Check every length from 4 through 128, plus an asymptotic limit if helpful. Primary probability of a clean independent fair payment .95 per gate. Try .97, .99 and .90. Try an explicit nonnegative product test with conditional null mean at most one. Use factors $1+\lambda(2^J\mathbf1_{\rm valid}-1)$ with $0<\lambda<1$, choosing among powers $2^{-1}$ through $2^{-24}$ by a reciprocal-moment miss bound before simulation. Choose minimum total launches for false .001 and miss .05. If conservative estimates fail even with positive mean, show the cost honestly. Compare disjoint fixed groups. Keep other designs separate from the primary test.

Attack the injection on all setting strings for short optical programs, including intentionally aligned and repeated patterns, complex states, software relabeling and leaking past information. Check whether a program saturates the inequality. Compare complete enumeration and independent simulation on at least 100,000 blocks, seed 68005, exact tolerance $10^{-9}$ and five standard errors for named frequency comparisons. Record any expensive resource or assumption that moves.

## Search log

~~~text
site:arxiv.org generating function exact distribution number nonoverlapping runs length k either outcome Bernoulli fair coin Feller renewal waiting times
number non-overlapping runs of at least length k either heads or tails Type I counting nonoverlapping both kinds success failure probability generating function exact
site:arxiv.org local bit flip injection disjoint patterns runs hypercube anticode packing prefix code disjoint blocks unequal protection weight enumerator variable sphere packing bounds
site:arxiv.org combinatorial packing variable size error spheres binary channels repeat deletion substitution Hamming bound disjoint neighborhoods sequences code
site:arxiv.org event based photon temporal inequalities memory optical pulses detection loophole runs wait times independent detector readiness block testing concentration overlaps
site:arxiv.org online bounded discrepancy amortized independence greedy interval hitting disjoint sequence Bernoulli fair exponential tilt number patterns
"non-overlapping" "either" runs successes or failures both kinds nonoverlapping runs of length k Feller statistics distribution
number of nonoverlapping runs either successes or failures length k exact recurrence sooner waiting time consecutive like outcomes fair Bernoulli source
site:arxiv.org "non-overlapping" "runs" success failure consecutive waiting time success failure same length Bernoulli patterns counting
site:arxiv.org Chernoff bound e-values betting composite null product score safe testing expected log martingale game theoretic probability test positive mean
site:arxiv.org hypercube sphere packing Y.Song variable sized balls disjoint sets binary codes generalized sphere packing bound combinatorial channel
~~~
