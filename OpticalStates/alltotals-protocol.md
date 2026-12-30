# 47S · Can a finite meter read every sum of action?

30 December 2026 UTC · [Source e98210e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e98210e4c53e9a1574c9c5230e531162bef6c415) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

[38Q](spacing-proof.md) tested exact recognition of **zero** by a bounded phase coefficient. Here every total must be named with a uniform chance of success. Allow an unbounded displacement generator with finite preparation energy, position readout and nonzero error. Check the cost of requiring exact total labels, and compare a fixed tolerance in units of action. Inputs are already definite numbers for this test of a meter. This cannot assume the existence of a quantum of action as a conclusion.

* [M-PAM formula, Couillet course p. 64](https://polaris.imag.fr/romain.couillet/docs/courses/digicom/digicom_course.pdf#page=64), also [Alvarado et al., IEEE TIT](https://doi.org/10.1109/TIT.2013.2291865) on high signal to noise. Credit the standard nearest-level error factor for Gaussian shifts. [Bounds on multiple hypothesis error](https://arxiv.org/abs/1005.2880) include binary and pairwise comparisons. Compare [Glancy and Knill](https://doi.org/10.1103/PhysRevA.73.012325) on shift errors in oscillator codes. Seek arbitrary seeds and measurable decisions at a fixed energy.
* [Buscemi, D'Ariano and Perinotti, introduction](https://doi.org/10.1103/PhysRevLett.92.070403) distinguish exact repeatability and discreteness. No repeatability here. [Gotti](https://doi.org/10.1016/j.jalgebra.2018.10.010) covers arithmetic of positive rational monoids. Subgroups of the line, additive semigroups, concentration by symmetric rearrangement, shift continuity and finite decision bounds are standard. Reuse [47R](oneline-proof.md) only where needed.
* Indexed and excerpt access, including [the previous phase references](spacing-protocol.md). No priority inference. Target an exact finite block and infinite worst case comparison and a concrete way to break the apparent argument for quantization.

## Before computation

Use one oscillator, seed excitation cap shared across totals, same gain, homodyne and independent Gaussian blur as [47Q](softmeter-protocol.md). Compare integer, missing-level and incommensurate sums. Work in pointer units. Test a uniform 8-level block at spacing two, $\sigma=.2$ and the 47Q budget. Compare an optimal shaped wave with the equally costly squeezed wave. Test 2, 3 and 17 levels and the other two settings from [47R](oneline-protocol.md). Check a direct confusion matrix against analytic risk at $10^{-6}$. Separate mesh and tail effects. For a blind finite challenge also compare ten equally probable sums $(9-j)17+j(12\sqrt2)$ with labels sent by a distinct side channel. Use $\sigma=.2$ and .002 allowance on probabilities, one-sided .01 errors. Seek a conservative bound valid for any preparation. Retain missed events. Test finite shift tolerance and record the energy after the shift.

## Queries

~~~text
1 optimal M-ary PAM probability symbol error 2(M-1)/M nearest neighbor proof total variation adjacent pairs lower bound arbitrary noise
2 site:arxiv.org optimum probability error equally spaced M-ary symbols AWGN PAM arbitrary detector binary lower bounds Ziv Zakai multi hypothesis pairwise bound classification
3 site:arxiv.org quantum infinite lattice discrimination displaced quantum harmonic oscillator homodyne probability correct optimal input energy constrained GKP lattice error shift
4 site:arxiv.org uniform discreteness additive semigroup positive real numbers discrete subgroups lattice dense sumsets finitely generated numerical semigroup conductor
5 site:arxiv.org perfect measurement energy gaps discrete spectra continuous pointer translation finite energy approximate distinguishability resolution repeatable measurements discretization eigenvalues
6 site:arxiv.org strong converse many close states discrimination trace distance energy limited shift uncertainty measurement spectrum lattice quantization
7 site:arxiv.org characterizing discrete spectra programmable quantum clocks measurement additive outcomes arithmetic lattice Hamiltonian frequencies
8 M-PAM exact symbol error rate 2(M-1) Q function derivation pdf digital communications Gaussian lecture notes
9 site:arxiv.org hypothesis testing multi-class classification error probability lower bound sum pairwise adjacent overlap ordered classes MAP confusion Ziv Zakai bounds classical discrimination
10 site:arxiv.org lattice infinite geometrically uniform states optimal decoding quantum shift invariant unambiguous discrimination translate Riesz sequence phase space
11 site:arxiv.org Fourier analytic additive semigroup relatively dense uniformly discrete Meyer set lattice difference subset sum semigroup
~~~
