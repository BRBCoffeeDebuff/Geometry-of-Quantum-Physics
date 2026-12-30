# 45L · How much can a single controlled loss change the information bound?

30 December 2026 UTC · [Source 787d53a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/787d53aa8f4853e09698a3f8ad54102857e3532e) · [Plan](../RESEARCH_PLAN.md)

## Smallest question and screen

Keep [45K's local-record model](quietshare-proof.md), with ideal efficiency and a single incident signal. If $y=1-x$ is always enforced, each side knows the complete setting from its own fraction. Test whether nonmonotone local rules can then beat the divergent perfect-efficiency cost. Next add only experiments with fixed total $1-1/M$ to the $M$-step grid. Seek a stable version for imperfect data.

* [Li, IEEE Transactions on Information Theory, 2021](https://doi.org/10.1109/TIT.2021.3076986), [preprint proof of Theorem 8 and Lemma 12, Algorithm 2](https://arxiv.org/pdf/2006.07955#page=9), already uses geometric splitting, binary digits and a common coupling for Bernoulli laws. Compare [minimum entropy couplings, Lemma 2](https://arxiv.org/pdf/1901.07530#page=4) and [later approximation bounds, Theorem 4.1](https://arxiv.org/abs/2302.11838). This is a classical probability problem once the outputs are forced to agree after relabeling. Use the known construction. Ask about the exact grid optimum and how an optical loss setting breaks it.
* [Kakeya's interval criterion, recalled in Theorem 1.1(2)](https://doi.org/10.1007/s00025-021-01479-2) concerns all subsums of a sequence of masses. This already motivates a geometric tail for complete coverage. [Sason, Theorem 3](https://doi.org/10.1109/TIT.2013.2274515) gives the finite-alphabet entropy continuity bound by coupling and Fano. Use these as prior mathematics.
* [30N](../Absorption/locality.md) supplies two complementary thresholds. [45K](quietshare-protocol.md) covers optical anticorrelation, arbitrary attenuation and ordered densities. Search included optical hidden records, common marginal simulation, finite grids, order tests and later work. Some sources available by abstract only. No priority claim.

## Before derivation

1. At unit efficiency and zero background compare every full split on a grid to the same splits with one fixed amount discarded. Allow arbitrary local records, statistically independent of the settings. Distinguish private noise, common record entropy and mutual information. Check all fractions, finite precision, regularity and the effect of bounding response reversals. Test if every adjacent additional pair is necessary for the sharp conclusion on the grid.
2. Enumerate small common distributions or solve an independent optimization allowing fractional masses. Check the finite construction, the broken control on sacrificed light, and order constraints by binary response tables. Use $M=4,8$ with 5, 7 and 16 held out. Compare information to $10^{-8}$ where applicable. Keep degeneracies and nonunique optimizers.
3. For $M=8$ attempt to rule out at most two bits. Compare one photon at efficiency .998 to a locally coordinated full-split imitation. Dark probability .00001, independently on each counter, up to .0001 two-photon events, aggregate absolute error .0001 per probability. Full records, fixed gates, one-sided family error .01, target miss below .01. Calculate precision needed and check a less efficient .8 control. Distinguish an apparatus test from physical proof of the source model.

## Queries

~~~text
1 site:arxiv.org minimum entropy coupling Bernoulli all parameters geometric distribution bits common probability space simulation Li 2 bits
2 site:arxiv.org minimum entropy coupling family of Bernoulli distributions finite uniform grid binary expansion greedy optimal majorization universal probability generator
3 site:arxiv.org subset sum all integers equal grid minimum Shannon entropy universal probability distribution Bernoulli interval exact source simulation minimum coupling geometric n/2
4 site:arxiv.org Knuth Yao Bernoulli family exact random number simulation common random variable majorization dyadic minimum entropy all Bernoullis distribution functional representation
5 site:arxiv.org minimum entropy coupling Bernoulli distributions arbitrary marginal family geometric flipped coins 2026 entropy splitting majorization 2025
6 single photon anticorrelation local hidden variables beam splitter settings finite randomness entropy threshold complementary simulation trivial Bernoulli common random source finite information
7 site:arxiv.org minimum entropy coupling infinite family of distributions geometric approximation exact reverse compression functional representation 2 bits Bernoulli all
8 site:arxiv.org entropy cost hands common randomness simulation Bernoulli factory simultaneous ordered monotone coupling subsets finite distributions perfect correlation optical photon sampling local models
9 site:arxiv.org universal coupling arbitrary coins 2 bits entropy geometric inverse transform Bernoulli coin exact random variable joint entropy all Bernoulli minimal
10 site:arxiv.org universal random variable simulate any distribution on finite alphabet geometric Cheuk Ting Li coupling entropy minimum majorization Bernoulli infinite
11 site:arxiv.org "Bernoulli" "geometric" minimum entropy coupling all distributions universal fair coin 2 bits geometric distribution Knuth Yao majorization
12 "minimum entropy coupling" "geometric distribution" all possible distributions Bernoulli majorization Li geometric bits universal
13 site:arxiv.org entropy coupling "Bernoulli distributions" minimum joint entropy all family grid 1/n greedy algorithm exact binary 2026
14 "universal" random variable minimum entropy family all probability vectors discrete distributions coin tosses Bernoulli common source geometric distribution representations entropy 2 bits
15 site:arxiv.org minimum entropy coupling functional representation all discrete distributions Bernoulli coins arbitrary marginal canonical coupling dyadic entropy Kocaoglu greedy lower bound profile
16 "minimum entropy" "Bernoulli" "geometric" coupling finite grid entropic all Bernoulli simultaneous simulation lower bound bits theorem dyadic Li entropy
17 site:arxiv.org universal minimum entropy coupling geometric distribution majorized by geometric Bernoulli random variable simulation 2026 lower bound 2 bits
18 site:arxiv.org "geometric" exact randomness generation minimum entropy "Bernoulli" simulation family any Bernoulli distribution arbitrary probability majorization universal discrete entropy
19 site:arxiv.org monotonicity coupling threshold shared randomness order chain Fano inequality binary outcomes local anticoincidence detectors nearest neighbor settings chain entropy Bell information inequalities
20 site:arxiv.org real random variable minimum entropy symmetric family arbitrary bias coin universal discrete distribution interval subsum Kakeya achievement set completeness dyadic
21 Kakeya criterion all subsums sequence equals interval tail dominates each term complete interval achievement sets DOI
22 site:arxiv.org optimal coupling entropy continuity finite alphabets Fano Sason theorem 3 tight bound total variation distance entropy inequality log M-1
23 site:arxiv.org classical minimum entropy coupling greatest lower bound family majorization Schur entropy lemma 2019 Bernoulli
~~~
