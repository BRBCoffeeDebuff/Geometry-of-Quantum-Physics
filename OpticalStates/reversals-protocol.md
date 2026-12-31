# 45M · What does bounded switching cost a local explanation?

30 December 2026 UTC · [Source e9f2ab0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e9f2ab0c03f0a0ae284ea416f76dad940c184eec) · [Plan](../RESEARCH_PLAN.md)

## Claim to investigate

[45L](onecut-proof.md) leaves the two full-split counters free to turn off and back on at arbitrarily fine steps in the power. In the perfect record problem bound the **expected number of downward switches** of a local answer as its power runs through a calibrated grid, using the same instruction throughout this hypothetical scan. Does bounded expectation force unbounded mutual information? Seek a finite quantitative lower bound and matching leading scaling. Distinguish the mean from a worst-case bound and a measured bandwidth.

## Prior results checked first

* Use [Li's Bernoulli construction, Theorem 8 proof and Lemma 12](https://doi.org/10.1109/TIT.2021.3076986) and the [45L screen](onecut-protocol.md). The elementary observation that sums of jump derivatives remain atomic under absolute convergence is prior bounded-variation theory. [Sason, Theorem 3](https://doi.org/10.1109/TIT.2013.2274515) addresses finite entropy continuity, without the reversal constraint. [Analog Devices, High Speed Design Techniques, §6 around p. 20](https://www.analog.com/media/en/training-seminars/design-handbooks/high-speed-design-tech-sect6.pdf#page=20) uses unary encoding of upper digits and binary lower digits to reduce switching artifacts. Here test groups of unary digits as **probability weights**, charged for entropy and expected transitions.
* [Schuld et al., §II on repeated gates](https://doi.org/10.1103/PhysRevA.103.032430) and [photonic circuits, Fig. 2 and surrounding Fourier analysis](https://doi.org/10.1140/epjqt/s40507-022-00135-0) bound the harmonics of specified circuit responses. A bound on a mean does not constrain each preassigned answer. [Kempf, Eqs. (30)–(33)](https://doi.org/10.1063/1.533244) proves finite interpolation at arbitrary bandwidth. Compare [subsequent yield estimates](https://arxiv.org/abs/1507.07544). Screen included probability couplings, weighted switching, converter architectures, variation, finite Fourier degree, superoscillation and later work. Partial access to some sources. No priority claim.

## Frozen plan

1. Consider a perfect full splitter, $M$ equal power steps, all calibrated probabilities $j/M$. Prove or break divergence for every fixed expected budget. Test zero, fractional, one and two expected reversals. Seek an explicit construction by mixed radices, compare one integer before and after each transition. Try ruling out an ordinary logarithmic lower bound with one expected reversal. Revisit the continuum by a countable set of grids. Do not infer simultaneous responses from observed one-setting frequencies.
2. Independently enumerate small response tables and minimum entropy under a reversal ceiling. Check weighted representations at grids 8,16 and 256 and held-out 1024. Compare analytic expected counts, not a count of distinct patterns alone. Numerical target $10^{-8}$. Explain any nonuniform or very slow asymptotics.
3. Test a passive finite traversal and comparator model against an unconstrained nonlinear comparator and finite bandwidth on an open line. Use a controlled pulse with frozen instruction if available. Compare one step and a fine scan. Preselect the $M=16$ digit example against monotone response under repeated identical internal state with flip error at most .001 per query and aggregate bias .005 in reversal frequency. One-sided risks below .01. If that instrument would violate the premise of the photon trial, say so.

## Queries

~~~text
1 site:arxiv.org bounded variation countable mixture indicator functions absolute continuity atomic derivative finite perimeter coarea formula probability linear Bernoulli process threshold
2 site:arxiv.org linear function representation binary digits finite average variation piecewise constant indicator sets entropy joint coupling switching cost bounded variation Bernoulli marginals
3 site:arxiv.org entropy switching budget correlated sampling minimal entropy coupling Bernoulli process marginal probabilities uniform switch cost common randomness low variation
4 site:arxiv.org optimal Bernoulli process coupling arbitrary probabilities entropy shared randomness low switch costs correlated sampling path total variation monotone coupling
5 site:arxiv.org approximating uniform distribution dyadic digits Shannon entropy bounded variation threshold quantizer quantization entropy lower bound switches linear ramp
6 site:arxiv.org optical phase sweep threshold detector clicks phase superresolution photon harmonics finite bandwidth zero crossings passive interferometer Fourier path bound
7 passive interferometer Fourier degree finite number passes threshold response zeros local detectors variation one parameter phase optical circuit decision boundaries
8 site:arxiv.org temporal optical devices bandwidth superoscillations finite interval threshold detectors zero counts oscillations energy cost Bernoulli representation geometric coupling local hidden variables
9 site:arxiv.org geometric distribution all Bernoulli probabilities subset sums bounded alternations complexity representation switch deterministic random function variation entropy
10 site:arxiv.org pulse density modulation pulse width binary weighted unary mixed radix segmented DAC thresholds glitches number switching steps lower bound entropy segmented thermometer code
11 site:arxiv.org unary binary segmented weighted thermometer DAC mixed radix number switching thresholds average glitch energy count switching transitions ramp
12 site:arxiv.org mixed radix entropy random Bernoulli joint coupling common randomness variation bound bounded switches iterated logarithm binary weights randomness threshold
13 site:arxiv.org superoscillation arbitrary many zeros fixed bandwidth bandlimited Aharonov interpolation Kempf Ferreira conditions theorem
14 site:arxiv.org data reuploading Fourier polynomial degree encoding gates quantum phase shifts optical frequency harmonics photonic circuits total photon number Fourier spectrum phase estimation
15 site:arxiv.org BV real line decomposition special bounded variation pure jump function countable sum step derivative discrete atomic one dimension theorem SBV
16 site:arxiv.org entropy coupling discrete Bernoulli marginal lower bound small supports limited threshold switches cumulative distribution function jump cancellation uniform probability sequence
17 thermometer code segmented DAC switch glitches MSB thermometer LSB architecture unary binary MT-016 DAC architectures Analog Devices
18 site:arxiv.org bandlimited signal superoscillations minimum energy arbitrary interpolation number zeros metric bandwidth Fourier lowpass sinc
19 "mixed-radix" DAC segmented thermometer unary binary glitch DAC energy switch segments probability arbitrary resolution
20 site:arxiv.org entropy of coupling low switching cost noninteractive correlated sampling coupling random variables arbitrary family sparse iterated logarithm marginal constraint information common source digital analog one bit
21 site:arxiv.org monotone coupling variation optimal Bernoulli process sampled from shared random sequence low entropy joint law changes lower bounds finite entropy discrete mixture bounded variation
~~~
