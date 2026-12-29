# 42B · Can a moving clock expose every hidden pair?

29 December 2026 UTC · [Source 1727520](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/17275202f7e1f10897f496f58d36ee405db7aa32) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Use one passive resonator with stored-mode number resolution as in [42A](pairblind-proof.md). Compare a finite list of exact deadlines with a random clock whose support contains an interval. Does the **absence** of two or more stored quanta then exclude any pair contribution? Distinguish an unobserved random choice of physical gate from readout jitter after storage.

* [Colored Hanbury Brown–Twiss, Lorentzian filter discussion on p. 2](https://arxiv.org/pdf/1406.0964#page=2) and [Dorfman and Mukamel, p. 2 and Appendix C, Eq. (C1)](https://arxiv.org/pdf/1602.03241#page=2) use independently time- and frequency-gated correlations. Those provide a more general record than one identical filter on both arguments. [42A's screen](pairblind-protocol.md) covers the known bosonic zero and broadband anticorrelation.
* The [Luzin–Privalov boundary uniqueness theorem, angular limit paragraph](https://encyclopediaofmath.org/wiki/Uniqueness_properties_of_analytic_functions) is stronger than required for an interval. Positive frequencies, the known exponential impulse response, Fourier uniqueness and moment cancellation are ingredients. The proposed claim concerns their combination on the identical-filter diagonal with a missed timing label.
* Looked for joint temporal mode measurements, filtered photon correlations, sliding windows, tomography, timing error and one-sided frequency uniqueness in open manuscripts, published records and indexed excerpts. Familiar measurement methods and uniqueness theorems are prior work. No priority conclusion.

## Fixed comparison

1. Try to evade every pitch and decay at any preselected finite list of deadlines using a common moment factor with double Fourier zeros there. Test whether sweeping the deadline on an interval at one decay and sweeping pitch independently on an interval removes the ambiguity. Include the cases of pooled times and pitches, no known total, only a finite set of physical filters, and loss of the spectral edge. Check exact versus stable recovery. Positive finite-mean states and the one-channel receiver are premises.
2. For a finite-list example take times −1, 0, 1 and the band $[1,3]$. Compare analytic cancellation, direct two-frequency quadrature and an independent time-domain filter integration. Remove one target zero. Use the [42A pair](pairblind.md) unchanged for the timed test and vary window half-width. Refine spectral and timing resolution separately. Numerical tolerance $10^{-8}$. Seed 4202.
3. Primary device uses physical storage time uniform over $[-.25,.25]$, pitch 1.5 and amplitude decay .2, without retaining the time for the statistic. No variation in the actual gate is a broken control. For detection release the stored mode onto the two counters of [42A](pairblind-check.md), keeping their efficiency and dark probabilities and every launch. Assume residual systematic error $\le10^{-5}$ per coincidence prediction for sensitivity analysis. If intervals overlap retain the failure. Otherwise give a midpoint test at one-sided risk .01 and assess the calibration. This specified input test is separate from the ideal open-scan theorem.

## Queries

~~~text
1 time dependent frequency resolved coincidence spectrum same filter zero diagonal two photon wavefunction tomography identical filters all times
2 temporal mode single photon certification frequency resolved second order correlations filter exponential impulse response time-dependent physical spectrum real-time photon detection identical filters
3 continuous sliding window transform uniqueness causal one-sided exponential STFT spectrogram phase retrieval Hardy analytic light pulses instantaneous correlation autocorrelation
4 two photon wavefunction tomography equal time same spectral filter phase retrieval same mode measurements diagonal symmetric projection coherence tomography
5 quantum optics two photon joint amplitude mode selective tomography all identical projection pure pair state Schmidt rank one-photon verification frequency correlations Cauchy wavelets
6 Privalov boundary uniqueness theorem Hardy bounded analytic positive measure zero boundary values disk theorem Luzin Privalov
7 photon correlation spectrum Lorentzian filters time-resolved photodetection arbitrary windows nonstationary correlation detection frequency-resolved counting finite time equal photons two sensors relation
8 temporal mode photon two time amplitudes tomography two photon absorption identical mode spontaneous two photon response joint spectral scanning identical photon count POVM
9 time and frequency gated photon coincidence spectroscopy time resolved Dorfman Mukamel equation two photon gating spectrometer Lorentzian
10 single photon detection temporal jitter wave packet distinguishability time correlation Gaussian jitter detector loss photon statistics time postselection time resolution
~~~
