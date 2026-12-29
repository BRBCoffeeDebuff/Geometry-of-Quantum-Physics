# 41W · Can one tunable resonator replace the shaped reference?

29 December 2026 UTC · [Source dc914f3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dc914f3309a64c214146c78835d9e767b7c7f1df) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Take a positive-frequency wave on a single channel and its mixed-state extension. Fix the clock deadline. Can changing the center and linewidth of a lossless one-port resonator yield the whole density matrix from stored fractions alone? Check whether exact uniqueness has operational content.

* [Eberly and Wódkiewicz, JOSA 67, 1252 (1977)](https://doi.org/10.1364/JOSA.67.001252) introduced the physical spectrum. The [later explicit Eq. (1) and phase-space overlap on p. 1](https://dielslab.unm.edu/sites/default/files/Wodkiewicz05.pdf#page=1) give squared gated Fourier amplitudes with bandwidth and center parameters. Choosing a one-sided exponential reproduces the readout proposed here. Attribute the observable to prior work.
* [Yamamoto and James, §3 and Eq. (20)](https://arxiv.org/pdf/1403.1698#page=13) derive rising exponentials for passive memories in a Markov field. This supplies the optimal capture mode before restriction to positive frequencies. Compare [41U](twogates-proof.md) for a single all-pass zero and [earlier causality work](earlyshare.md).
* [Axler, first page](https://www.axler.net/Berezin.pdf) defines the diagonal Berezin transform. [Stroethoff and Zheng, JMAA 278 (2003), p. 127, injectivity paragraph](https://math.vanderbilt.edu/zhengd/poly.pdf#page=3) describe the known uniqueness in analytic reproducing-kernel spaces on a polydisc. The general diagonal argument is prior work. Here we must prove totality for the particular spectral half-line, check time causality, and quantify what a fixed deadline misses in finite precision.
* Searched physical spectra and follow-ups, gated time-frequency imaging, single-photon tomography, resonator absorption, analytic coherent states, phase retrieval and operator transforms. Read open sections and indexed excerpts. The 1977 record was used alongside its accessible later formula. The search does not establish priority. The restricted measurement and the test on [41V's invisible pair](blind.md) are the points of comparison.

## Fixed comparison

1. The ideal receiver is a linear one-pole all-pass scatterer with center $a>0$ and amplitude decay $b>0$ in the units of [41U](twogates-proof.md). Incoming and outgoing time traces, plus stored norm at zero, obey passive balance. Allow scanning both parameters over an arbitrary open patch on identically prepared copies. Compare a conventional unitary mode measurement and classical energy storage. Challenge uniqueness with mixtures, negative frequencies, finite settings and displacing the entire pulse towards later times. Track which norm is stored.
2. Primary case $a=2,b=1$. Compare the two pure [41V inputs](blind-proof.md) with direct ideal storage readout, independently calibrated additive error at most .01 per state and midpoint choice, one-sided risk .01. If the contrast fails to clear the margin, report failure. Do not select a new primary. Use absence of coupling, detuning, delay and a scan as diagnostics. Track missed trials.
3. Compare direct frequency quadrature, driven time propagation and flux balance with controlled tails. Refine duration, quadrature and time tolerance separately. Require $\le10^{-7}$ final absolute error and $10^{-10}$ rank threshold. Diagnostic inversion on a fixed rectangle $a\in\{.25,1,2,4,7\}$, $b\in\{.2,.6,1,2,5\}$ for three and more modes. Seek analytic worst-case statements. Synthetic counts seed 4131.

## Queries

~~~text
1 single photon wavepacket tomography cavity scanning frequency linewidth detector chronocyclic spectrogram Lorentzian causal filter time resolved mixed state universal reconstruction
2 Eberly Wodkiewicz physical spectrum time dependent filter linewidth spectral inversion autocorrelation reconstruct coherence scanned Fabry Perot pulse
3 Hardy space normalized reproducing kernel diagonal Berezin transform injectivity operators complete coherent state tomography upper half plane
4 quantum state tomography analytic coherent states Hardy space Berezin symbol determines operator diagonal positive frequency Cauchy wavelet
5 single sided cavity photon temporal mode time reversal storage Lorentzian tunable linewidth rising exponential input output all pass energy storage
6 single photon temporal density matrix measurement scanning exponential filter frequency time reconstruction spectrogram physical spectrum temporal tomography wave function photon exponential
7 coherent phase retrieval Cauchy transform continuous wavelet STFT truncated exponential window spectrogram uniqueness causal decay
8 Wodkiewicz Eberly 1977 time-dependent physical spectrum light Lorentzian spectrometer filter time width equation doi physical spectra
9 Berezin transform determines operator normalized reproducing kernel operator unique bounded Axler theorem proof holomorphic variables
10 zero dynamics principle rising exponential cavity perfect absorption single photon Yamamoto James quantum linear systems input output equation
11 physical spectrum of light time dependent reconstruct two time correlation varying bandwidth frequency filter invert Laplace spectrum quantum optics tomography
12 single photon temporal wavefunction density matrix complete tomography quantum pulse spectrometer linewidth filter cavity time frequency tomography time resolved Fabry Perot
13 Privalov boundary uniqueness theorem H^2 upper half plane vanishes set positive measure Cauchy transform positive frequency Hardy
14 time dependent physical spectrum inversion bandwidth Wodkiewicz Eberly spectrum filter 'coherence function' Laplace transform time spectral inversion positivity single fixed time
15 short time Fourier transform exponential one sided phase retrieval Laplace transform holomorphic wavelet tomography coherent state quantization affine group measured frequency-scale state determination
16 Lorentzian time-resolved filter optical intensity inference tomography photon wavefunction real time spectrum unique reconstruction detuning bandwidth spectrum Wigner distribution
17 "Berezin transform" "injective" operators reproducing kernels bounded Berezin symbol uniquely diagonal operator polarized theorem analytic
18 Berezin transform injective bounded operator reproducing kernels holomorphic diagonal polarization Bergman Hardy theorem
~~~
