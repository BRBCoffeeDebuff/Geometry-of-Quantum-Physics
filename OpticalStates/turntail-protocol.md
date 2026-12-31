# 57T · Can fast weak phases invalidate a clock test?

31 December 2026 UTC · [Source 729a5cb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/729a5cbc4848acf2579a126c7876a513f012d4cf) · [Plan](../RESEARCH_PLAN.md)

## Claims and scope

At fixed winding two in the two-channel model of [57S](twoturnmatrix-proof.md), is its three-setting identity uniformly reliable as the extra harmonic cost tends to zero under a bounded clock energy? Seek two different preparations with the same integrated speed readings and signed means. Compare their split statistics, counting only clean splits and keeping all trials. If clock energy is too sensitive, test whether the harmonic cost of a **transformed analyzer** together with the original loop cost bounds the error without a bandwidth cutoff. Distinguish the noise of net charge from an actual split with no holes.

## Prior results checked

* [Makhlin & Mirlin, PRL (2001), Eqs. 16–18](https://arxiv.org/pdf/cond-mat/0105414#page=3) explicitly express charge variance by the harmonic extension of a conjugated analyzer. That formula is prior work. The normalized projector and their difference observable have different factors. The [earlier comparison](phaseedge-protocol.md) distinguishes a scalar coherent register from a filled system.
* [Vanević, Nazarov & Belzig, PRB (2008)](https://arxiv.org/pdf/0808.3370) distinguish unidirectional events and extra bidirectional pairs. [Hassler et al., PRB (2008), §II D](https://arxiv.org/pdf/0802.0143) treat the Slater determinant. [Ferraro et al., §4](https://arxiv.org/pdf/1809.01927) study electronic Hong–Ou–Mandel noise. [PRB 99 (2019)](https://arxiv.org/pdf/1811.08177) treats heat noise in a different observable. See [57S](twoturnmatrix-protocol.md) for the overlap literature and [32O](../Receivers/leviton-proof.md) for the counting decomposition used here.
* [Deng, Sun & Wei, Theorem 1.4](https://arxiv.org/pdf/2107.08521#page=4) addresses a different failure at degree two, concerning distance to the scalar minimizers. Here the driving maps may even converge uniformly to an exact solution. The point to test is control of a prediction made from squared speeds. Search, selected references and later citations used public manuscripts and indexed material. No priority claimed.

## Before computing

Compare the opposite-root case $a=-b=1/2$ of 57S with two simple unit shifts modulated by phases of amplitude proportional to inverse frequency. Try both common and differential modulations. Hold the two speed summaries fixed where possible. Vary the integer harmonic, the mesh and occupied depth independently. Resolve deterministic moments and a direct occupancy check to $10^{-8}$ on the final grids. Keep a deliberately undersampled control. Retain the calibrated three bases. Test a noncommuting perturbation separately. Report a one-sided or two-sided error on the clean split probability and one prospective test including invalids and bias. Neither the winding nor the act of filling the levels is to be derived from its own counting statistics.

## Queries

~~~text
1 site:arxiv.org Makhlin Mirlin counting statistics quantum pumps geometric harmonic extension noise surface area charge variance integral spin N(t) exact formula
2 site:arxiv.org scattering pump leviton minimal excitations stability high frequency ripple small number holes finite excess energy quantum noise power high harmonics
3 site:arxiv.org electronic Hong Ou Mandel levitons phase fluctuations short pulse high frequency perturbations noise mean particle hole cross correlation finite energy stability
4 site:arxiv.org quantum pumps full counting statistics SU(2) loops shot noise determinant projected harmonic extension charge correlations variance maps
5 site:arxiv.org stability half harmonic maps near equality degree two lack control high frequencies energy low H1/2 harmonic convergence compactness
6 site:arxiv.org leviton electron quantum optics noise current charge shot noise geometric quantum pumps nonideal single-particle counting statistics inequality no holes coincidences
7 site:arxiv.org charge noise quantum pump 'Makhlin' 'Mirlin' geometric counting statistics topology 2026 positive and negative frequencies
8 site:arxiv.org Leviton colliding wave packets full counting statistics particle hole probabilities exchange HOM noise arbitrary voltage signals shot noise quantum Hall review 2025 2026
9 site:arxiv.org 'Makhlin' 'Mirlin' quantum pumps noise geometry two plane counting shot noise harmonic matrix charge variance Abanov Ivanov Slater moment 2008 2026
10 site:arxiv.org charge particle hole generating function counting statistics periodic voltage drive elementary events pair production Vanevic Nazarov Belzig Pauli electron holes unidirectional events binomial
11 site:arxiv.org arbitrary Floquet voltage pulse leviton probability excess charges electron hole pairs shot noise 'geometric' 2025 2026
~~~
