# 53X · How many hidden states can keep a delay fringe visible?

30 December 2026 UTC · [Source a9d0b49](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a9d0b49fc507ba2b818c4e5e17e1ed88b3eda344) · [Plan](../RESEARCH_PLAN.md)

## Smallest question

After [53W](darkseam.md) allow any number $d$ of hidden labels at a cut. Require a stationary device with **every positive delay composable**, linear stochastic transport on those labels, continuous at zero, one fixed input distribution and one fixed bounded readout. No other clock, postselection or change of analyzer with delay. Can one bound the in-phase score over $n$ full periods, starting with an arbitrary preparation, without estimating spectral poles? Seek a bound decaying with $n$ at fixed $d$, preferably proportional to $d/n$ up to constants. Check which resource ordinary signed rotation uses instead.

## Literature checkpoint

* [Verbeken and Ginis, Eq. (2.1), pp. 5–6](https://arxiv.org/pdf/2609.26058#page=5), manuscript, restates Dmitriev and Dynkin §§1–2 and follows their invariant polygon construction. An **eigenvector** of a stochastic matrix gives a polygon that its eigenvalue maps inside itself. Check a finite integral with a boundary term in place of this exact eigenvector. [Agaev and Chebotarev, p. 2](https://arxiv.org/pdf/math/0508176#page=2), [published](https://doi.org/10.1016/j.laa.2004.09.003), give spectral constraints for directed Laplacians.
* [Barato and Seifert, Eq. (5) and the homogeneous ring](https://arxiv.org/pdf/1701.05848#page=2), [published](https://doi.org/10.1103/PhysRevE.95.062409), and [Baumann and Linnhoff-Popien, Theorem S1](https://arxiv.org/pdf/2611.10252#page=8), manuscript, concern ratios of modal frequency to damping and their simultaneous capacity. [Jia, § on thermodynamic bound and Eq. (16)](https://arxiv.org/pdf/2610.23310#page=3), manuscript, studies spectral peak enhancement. A finite experiment could involve many transient terms from an input far from stationarity. Fitting one damped pole would beg the question.
* [Szehr, Reeb and Wolf, Theorem IV.3](https://arxiv.org/pdf/1301.4827#page=14), [published](https://doi.org/10.1007/s00220-014-2188-5), control convergence of powers using spectral data. [Brandner and Seifert, Appendix A, Theorem 1](https://arxiv.org/pdf/1308.2179#page=21), [published](https://doi.org/10.1088/1367-2630/15/10/105003), give a related sector inequality via permutation cycles. [Alternate ticks](https://arxiv.org/pdf/1806.08812#page=3) compare actual tick production. None of these comparisons checked establishes priority for a finite fringe score. Search used indexed results, abstracts, selected full texts and their references, without exhaustive citation coverage.

## Before computing

Compare the mean signed output times the cosine of the applied phase under a uniformly selected delay from zero to 16 periods, primary cap 32 hidden states. Ordinary two-port classical interference and ideal quantum single-excitation recombination both give $1/2$. Keep all launches. Predeclare an independent uniform-delay score test with protected bias 0.02 and one-sided 1% size. Do not search frequencies or windows in the data. A result outside the proved bound challenges only the calibrated model class. Investigate an explicit escape if continuity or the fixed transition rule is dropped.

Try a directed ring, unequal rates, disconnected networks, a defective generator, a stopped chain and zero rates. Cross-check direct time integration against linear propagation and the uniform ring formula to $10^{-8}$ absolute, check the bound to $10^{-9}$. Hold out dimensions 7, 19 and 37. A counterexample ends the proof attempt. Demonstrate that a discrete swap can fool a test that samples half periods only.

## Queries

~~~text
1 continuous time Markov chains approximate quantum oscillations dimension witness finite time damped oscillations Karpelevich Dmitriev Dynkin eigenvalues visibility bounds classical vs quantum clocks
2 site:arxiv.org finite Markov oscillations quality factor bound generators memory time crystals Dmitriev Dynkin Barato Seifert classical clocks phase coherence thermodynamic uncertainty
3 site:arxiv.org classical finite state hidden Markov model simulation Rabi oscillations quantum dimension witness homogeneous continuous time exact finite data phase memory
4 site:arxiv.org finite time Markov chain oscillation bound nonnormal transients finite derivative sector numerical range Hille semigroup directed cycles phase variation
5 site:arxiv.org positive realization damped sinusoid minimal dimension circle cone discrete continuous time positive systems control Benvenuti
6 site:arxiv.org lower bound Markov chain number of states from oscillations autocorrelations finite resolution dimension witness macrorealism Leggett Garg train phase changes 2026
7 site:arxiv.org Markov generator eigenvalue regional constraint Dmitriev Dynkin oscillations finite time stochastic matrices characteristic polynomial sector generator positivity transient lower dimension observation finite samples
8 site:arxiv.org Markov dimension witness oscillation rates hidden memory arbitrary finite data damped oscillations quantum classical lower number of states positive realization no tomography stroboscopic finite precision
9 site:arxiv.org eigenvalues of transition matrix Markov chain rate matrix bound finite states generator sector oscillations rate Q radius nonnormal Markov semigroup operator norm resolvent
10 site:arxiv.org finite dimensional linear systems quantum dimension witness time series Hankel determinant van Enk Cayley Hamilton powers transfer functions memory lags distinguish classical stochastic
11 site:arxiv.org quantitative bounds stochastic semigroup generator finite Markov chains t norm derivative t P' analyticity Dungey Ornstein Weiss
12 site:arxiv.org clock oscillations finite observation times Markov generator stochastic oscillations temporal correlations estimator speed coherence inverse problem 2026
13 site:arxiv.org circulation decomposition numerical range sector condition generators finite Markov chains cotangent sector bound asymmetric Laplacian
14 site:arxiv.org nonstationary finite duration damped oscillation observable Markov generator transient frequency integral bound dimension clock Fourier limit temporal coherence
15 site:arxiv.org Laplacian directed graph sector inequality asymmetry index Brandner Seifert cycle sums doubly stochastic
16 site:arxiv.org finite time Markov processes stochastic oscillations number states transient correlation function nonstationary sector condition coherence finite horizon dimension witness quantum clocks
17 site:arxiv.org irreversibility classical finite Markov process bounds Fourier transform contrast signal oscillation duration finite time response arbitrary time observable
18 site:arxiv.org Dmitriev Dynkin Karpelevich polygon resolvent positive semigroups approximate eigenvalues norm Markov Hille Yosida generator quantitative
19 site:arxiv.org Markov chain semigroup resolvent imaginary axis infinity norm dimension effective bound generator embeddable stochastic matrix pseudospectrum
20 site:arxiv.org Brandner Seifert asymmetry index thermoelectric theorem double substochastic cotangent matrix cycle lemma
21 site:arxiv.org polygon containing rotating vector positive systems invariant polytope eigenvalue region Markov chain approximate rotation angle finite-dimensional cone
22 Dmitriev Dynkin stochastic matrix polygon convex hull eigenvalues angle proof polygon
23 Markov semigroup generator resolvent infinity norm dimension bound imaginary axis positive matrices l1 sector finite dimension quantitative sharp
24 measuring dimension classical Markov chain quantum coherence finite time bound oscillation contrast transient finite-dimensional clocks exponential accuracy
~~~
