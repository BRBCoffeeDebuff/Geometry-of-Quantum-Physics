# 42E · What does a second independently tuned chamber buy?

29 December 2026 UTC · [Source 9a54df8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9a54df8d29b0d3dda957208dd264174e5bdc55b1) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Stay within the [42C moment class](spread-proof.md). Send the same signal through one input of a balanced splitter with vacuum in the other port. Each of the two arms gets its own static resonator, pitch, decay, physical stop time and transfer to a register. The event is storage of one in each. Seek the best uniform exponent, including the splitter penalty. Distinguish counting any two stored quanta from requiring one in each particular arm.

* [Carmeli, Heinonen and Toigo, Eqs. (15)–(16)](https://arxiv.org/pdf/quant-ph/0504168#page=7) give the marginals of a covariant phase-space observable. The usual continuous time-frequency transform isometry and these marginal convolutions are prior work. [Localization operators, §1.3](https://arxiv.org/pdf/1411.0953#page=3) gives adjacent concentration methods. Here the analysis window is a one-sided exponential, projected onto the incident half-line, on two independent arms.
* [Time- and frequency-gated coincidence measurements, Eq. (C1)](https://arxiv.org/pdf/1602.03241#page=2) and the [42A comparison](pairblind-protocol.md) cover the two-filter readout. The specific remaining target is a sharp power of $DW$ with known marginal moments and no finite mode restriction. [42D](earlychirp-proof.md) gives the different same-chamber law.
* To test a single pure shape even against advance information, search sign sequences limiting the response to complex exponentials on **any** interval. [Balister, Theorem 3](https://arxiv.org/pdf/1909.08777#page=2) gives the Rudin–Shapiro bound $\sqrt{10(n-m)}$ on the unit circle. Use it as prior work. [Georgia Tech pulse shaping notes, p. 17](https://wireless-systems.ece.gatech.edu/6604/2019-lectures/week9-10.pdf#page=17) discuss the root raised cosine. The issue is preserving positive frequency and both moments while bounding every exponentially weighted partial sum.
* Searched frequency-time measurements, localization and marginal formulas, mode-selective photon counting, multichannel processing, radar and sign-coded pulses. Read open papers and indexed excerpts. No priority claim.

## Frozen comparison

1. Uniform independent pitches in $\Omega\pm8W$, stop times in $\pm6D$, common amplitude decay $1/(2D)$, carrier at least $8W$. Compare with a common static chamber, passive subdivision into more arms and the broadband benchmark. Require a uniform lower bound and try to match it with a pure product or symmetric mixture. Test whether advance knowledge of both photons changes the order. Specify exactly which devices the upper bound excludes.
2. Use $D=1$, sign sequences of lengths 4 to 128 by powers of two, centered unit translates of a pulse with spectral shape proportional to $\cos(x/4)$ on $[-2\pi,2\pi]$, time compressed by the sequence length, and carrier $10W$. Compare all positive signs as a deliberately broken case. Check independent quadrature, the phase-space marginals and time evolution. Refine settings separately and test entangled pairs as well. Aim for absolute disagreement below $10^{-7}$ for refined cases. Scanned extrema are examples only. Seed 4204.
3. Use the same binary promise, trigger records, score, detector parameters, bias and one-sided risk as [42C](spread-check.md), with $D=W=1$ primary. The two stored modes have separate threshold readouts. Include memory time and calibration cost. Compare guaranteed score bounds and all four trigger probabilities for example inputs. Count the broadband result and other parameter variations as diagnostic. This is a standard optical comparison.

## Queries

~~~text
1 two independent detector random time frequency shifted exponential windows quantum photon joint detection lower bound tight frame Moyal short time Fourier orthogonality relation
2 two photon temporal joint spectrogram time frequency resolved coincidence measurement Gaussian filter integrated sum rule Husimi Moyal identity
3 localization operators Gabor coherent states continuous frames density operators trace phase space projection rank number dimensions bandwidth Landau Pollak operator lower bound
4 quantum tomography thermal multimode number modes maximum probability two photon joint spectral projection resolution time frequency finite dimensional symmetric subspace measurement resource
5 time frequency gating two photon counting detector spectroscopy Lorentzian filters sum rule photodetection density spectrogram temporal modes heterodyne joint distribution smoothing
6 Moyal identity marginal formulas spectrogram short time Fourier transform time frequency energy theorem equation Gröchenig marginal Fourier shift integration
7 photon joint spectral temporal detection inequalities time bandwidth lower bounds two detectors independent frequency Lorentzian phase space observables short time Fourier transform Moyal relation marginals
8 multimode single photon receiver number of temporal modes time-bandwidth product quantum memory quantum pulse gate efficiency scaling spectral filter blind
9 covariant phase space observable margins convolution position momentum measurement localization density operator projections Husimi Werner theorem phase space observable
10 two photon quantum optics maximal mode projective detection probability spread mixture state dimension random frame independent coherent filters bandwidth average theorem
11 Rudin Shapiro arbitrary subinterval trigonometric polynomials square root bound Balister Erdelyi flat polynomials consecutive coefficients intervals theorem
12 Rudin Shapiro low peak to average power ratio bandlimited pulse train Nyquist filter photon exponential time frequency dictionary bounded STFT Gabor coherence partial sums
13 Rudin Shapiro continuous phase radar pulse train multiscale bound resonator detection time-frequency flat ambiguity waveform non centered sliding window arbitrary interval
14 root raised cosine spectral pulse orthogonal time translations Nyquist filter ideal band limited spectral amplitude cosine roll off one unit-energy signaling formula
15 coherent state overlap flatness time frequency spectrogram orthogonal translates peak norms minimizing supremum Laplace windowed Fourier transform photon
16 Balister bounds Rudin Shapiro polynomials arbitrary degree intervals sqrt 10(n-m)
~~~
