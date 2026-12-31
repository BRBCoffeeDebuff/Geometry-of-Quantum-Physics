# 45H · Can one apparatus test stronger coincidences by sharing its dark controls?

30 December 2026 UTC · [Source 6a09dfc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6a09dfc08bc183bce76f8696e2f7af9d00f6b8dc) · [Plan](../RESEARCH_PLAN.md)

## Screen

In [45G](doublezero-proof.md) two added paths can test only a restricted output vector. Consider splitting a target $(x,y)$ equally among $n$ path groups and using two shared auxiliaries to cover every subset of size $k\ge2$. Require nonnegative joint rates and path order two for the **joint event on these same shutters**. No identification of outputs of different devices by their amplitudes. Seek an input cost and error bound and a physically different construction if this one fails at full power.

* [Surya and Wallden, Eq. (14), Lemma 2](https://arxiv.org/pdf/0809.1951#page=8) already show that dark level-$k$ subsets cover all paths, with the combinatorics needed for an averaged estimate. Use this as prior mathematics. See [45G](doublezero-protocol.md) on coincidence order in conventional optics and [Wallden's discussion of zero covers](https://doi.org/10.1007/s10701-014-9837-6) on why an arbitrary cover is insufficient.
* [Five-path experiment](https://arxiv.org/pdf/1508.03253#page=3) cycles all 32 settings in random order. [De Raedt, Michielsen and Hess](https://doi.org/10.1103/PhysRevA.85.012101) discuss sensitivity to changing physical boundaries. A single masked network is different from independently fabricated apertures. [Query model, Theorem 1.1.1](https://arxiv.org/abs/1704.05043) and [polynomial degree](https://arxiv.org/abs/quant-ph/0305028) use related finite-order restrictions. Sampling a random subset at fixed size gives elementary binomial coefficients.
* Checked multipath covers, later interference experiments, null histories, optical implementations, polynomial averages and joint-measure restrictions. Access partly by indexed excerpts and public manuscripts. No priority assertion for the counting identity or for repetition of [the previous test](doublezero.md).

## Fixed comparison

1. Optimize the passive input budget for the two reused controls, equal left and right targets, and quantify sensitivity to nonzero errors near full transmission. Contrast a uniform fixed-size sample with enumeration. Give a failure if only independent small group identities are used. Try to remove extra paths at full brightness, without assuming dark auxiliaries are free. Differentiate a design-specific obstruction from an impossibility theorem.
2. Resolve exact low-order examples by complete masks or linear programming and propagate through a physical contraction independently at $n=3,4,8,16,32,64,256$, at least $k=2$. Include asymmetric or misaligned arms, missing control tests or a two-excitation source. Test resolved identities at $10^{-8}$. Separate numerical, angular and statistical errors and preserve impractical trial counts.
3. At $n=64,k=2$ with the brightest equal-target choice allowed, compare one excitation with 10% two-excitation admixture. Assess if measurements with the target fully closed in part can actually challenge the joint prediction with all target paths open. Choose ideal efficiency .8 before known background, no discarded launches, size and miss below .01, include a finite residual background or bias. State if a clean third-order test has to measure its own predicted signal.

## Queries

~~~text
1 site:arxiv.org quantum covers in quantum measure theory k level antichain weighted covers Surya Wallden higher order interference approximate quantum cover inequalities
2 site:arxiv.org quantum measures sum rule probability quadratic set function high order interference Sorkin k subsets symmetrization averages nonnegative bound
3 site:arxiv.org higher order interference detection number paths polynomial tests average slit subsets Sorkin generalized dark probabilities quantum cover experiment
4 site:arxiv.org full transmission dark paths interference multipath no loss Mach Zehnder Hardy optical null amplitude all paths preclusion contrary inferences 3 box
5 site:arxiv.org quantum cover zero sets coevent multislit contrary inferences zero covers overlapping events measure theory Sorkin consistent histories zero events
6 multipath interferometry dark coincidence two-port perfect transmission destructive interference quantum cover single particle interference shutter test
7 site:arxiv.org shutter subsets pseudoboolean quadratic nonnegative symmetrization quantum interference higher order property testing local low degree
8 "quantum cover" "strong positivity" "quantum measure" rank null events Sorkin proof joint exclusivity Henson antichain level 2
9 site:arxiv.org "higher-order interference" level k subsets powerset multipath single particle simultaneous use multiple paths reconstruction degree polynomial symmetrization
10 site:arxiv.org "interference" "third-order" completely dark null single path dark output probability click zero detection all double slits experimental five paths multiphoton
11 site:arxiv.org three box paradox dark detector zero probability histories orthogonal amplitude probability coarse-grained class operator contrary inference Hardy experiment
12 site:arxiv.org polynomial method quantum query complexity symmetrization acceptance probability degree univariate average Hamming weight theorem
~~~
