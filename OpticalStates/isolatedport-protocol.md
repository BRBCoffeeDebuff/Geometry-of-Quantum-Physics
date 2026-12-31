# 53I · What do two calibrations and an isolated port already predict?

30 December 2026 UTC · [Source 9715d07](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9715d07e14124c6055f273d0b5613bf6374a3f7c) · [Plan](../RESEARCH_PLAN.md)

## Claim before testing

Remove the hidden wave representation, distance minimum, change additivity and independent ranking. Take actual settings $g\in SU(m)$ for $m\ge3$. Each setting gives an ordinary normalized distribution over $m$ ordered outputs. Require each output probability to be unchanged by any subsequent special-unitary transformation of just the **other** output channels. Allow different readers, arbitrary phase dependence and no input covariance beyond a setting being specified by its matrix. Can two permutations routing the first column to two distinct output labels suffice? Seek a quantitative result with mean failure $e\le1/16$ on those two settings. Try a biased first reader, second-output permutation, phase offsets, undetected losses and two paths.

The quantum comparison is a single excitation on the first input, a passive coherent mixer and complete mode detection. An ordinary classical wave gives the same normalized intensities. Neither theory supplies perfect isolation or losslessness for an arbitrary apparatus. The question is operational sufficiency for these probabilities. No reconstruction of the microscopic detector is expected.

## Established result and smaller remaining issue

* [Gleason's theorem, Eqs. 1–2 here](https://arxiv.org/pdf/1210.0436#page=1), [original](https://doi.org/10.1512/iumj.1957.6.56050), fixes a nonnegative normalized function on rays in dimension greater than two. [Michael P. Rubin, Def. 2.1, Thm. 4.6 and Thm. 6.1](https://arxiv.org/pdf/2608.16936#page=11), August 2026 preprint, explicitly obtains the Born form from complementary-unitary invariance on maximal contexts and proves a two-level reduction. Treat that result as prior. Def. 2.1 starts with **unordered projectors**. Here the data are initially labelled, phased rows of determinant-one matrices. One row might be read differently by two ports. Determine the freedom left before invoking Gleason and the calibration cost to eliminate it.
* [Noncontextual probability, Lemma 3](https://arxiv.org/pdf/1202.2728#page=4), [published](https://doi.org/10.4236/jmp.2012.311225), and [the additivity critique](https://arxiv.org/abs/2603.06211), [published](https://doi.org/10.1103/mqy7-s2db), discuss what is assumed in the probabilistic step. Compare [threshold calibration §4](https://arxiv.org/pdf/1105.4269#page=11), [published](https://doi.org/10.1080/09500340.2012.656718), which models detection directly. Indexed follow-up and backward checks were selective. A failed search on the ordered case would not establish priority.

## Frozen comparison

Check phase freedoms by finite Fourier grids with determinant fixed, and perturb the normalization and isolation hypotheses. Generate positive matrices with label bias, tilted pure inputs and a deliberately nonlinear reader. Compare the predicted maximal variation with an eigenbasis test directly. Seed 5309, tolerance $10^{-9}$, hold out seven paths. For a single prospective isolation test, keep the first intensity .70, splitting .30 on the other outputs into .15 and .15 by a late independent mixer. Compare normalized fourth powers to the unchanged first-label rate, using 5,000 launches per setting and absolute bias .005 per rate. Use a one-sided conditional test at .025 with .025 calibration allowance. Require power .95, otherwise retain the failed design. Record misses in the denominator.

## Queries

~~~text
1 Gleason theorem frame functions ordered orthonormal frames different functions f_i columns sum constant special unitary group phase independence SU(n) Born
2 site:arxiv.org derivation Born rule detector locality interferometer path independence no effect unused paths unchanged unitary rotations remote beam splitters no signalling Gleason quantum optics multiport
3 site:arxiv.org Gleason's theorem frame functions on unit sphere orthonormal basis independent phases complex space bounded nonnegative frame functions unitaries determinant
4 site:arxiv.org tensor frame functions Gleason ordered different functions contexts apparatus labels f_i orthonormal frames generalized Gleason without noncontextuality
5 site:arxiv.org quantum probabilities beam splitter apparatus path locality isolated outcome invariance space-like separated transformations not affecting detector derive Born rule local operations
6 site:arxiv.org Born rule derives from no-signaling full interferometer geometry measurement independence noncontextuality 2026
7 site:arxiv.org Born rule via non-contextuality no-signaling unitaries of path modes detector path locality premeasurements Mach Zehnder noncontextual 2026
8 site:arxiv.org Born rule by no signaling local unitary invariance envariance Gleason basis rotations unaffected modes detection probability noncontextuality derivation Mason Gleason
9 site:arxiv.org ordered measurement contexts different frame functions normalized all orthogonal matrices sum functions columns Gleason special unitary contexts apparatus labelling
10 site:arxiv.org Gleason theorem derivation Born rule noncontextuality projective measurement orthogonal basis arbitrary SU(d) 2026 refinement theorem context independent operations
11 site:arxiv.org basis invariance only fixed component other outcomes unitary transforms probability derivation Born rule noncontextual states normalized fixed generator unitaries Deutsch
12 site:arxiv.org Gleason proof exact theorem frame functions orthonormal basis positive dimensions 3 real complex finite sphere no continuity
13 "UnItary-orbit classification" "ordered" probability context-independent projective Gleason 2608.16936 complementary unitaries detector ordered labelled bases 2026
14 Gleason's theorem ordered bases functional equation different functions f1 x f2 y f3 z additive sum orthonormal frames solutions generalized Gleason equations
15 site:arxiv.org Gleason theorem stability approximate noncontextuality frame functions finite sets robust Lovasz orthogonality quantitative 2026
16 site:arxiv.org Born rule via unitary restrictions on path transformations unaffected detector 2026 deriving quantum probability isolated outputs different devices calibration
~~~
