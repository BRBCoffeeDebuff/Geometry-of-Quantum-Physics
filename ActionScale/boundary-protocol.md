# 33G · Before turning a pulse history into a surface

28 December 2026 UTC · [Source 9149a28](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9149a2887fe39c3836ed31c3e6aeadf028fb45f7)

**Minimal question.** On a single nondispersive traveling mode, measure a real waveform in square-root power units at one cross section. For finite zero-area pulses, does the same positive geometry give the integrated wave action, the common quarter-cycle turn and a true minimum over extensions of the time trace? Can the resulting action be a sum of independent contributions from disjoint time intervals? Separate a minimum over auxiliary fields from a choice of destination by light.

## Earlier work

* [Gross, Nucl. Phys. B 945, 114685 (2019)](https://doi.org/10.1016/j.nuclphysb.2019.114685), [§3.1, Eqs. (3.1)–(3.5)](https://arxiv.org/pdf/1811.07257), already minimizes Euclidean field action with spatial Maxwell boundary data. Here the boundary is the recorded time trace in one channel. No Yang–Mills extension or physical extra dimension is assumed.
* [Caffarelli and Silvestre, 2007](https://doi.org/10.1080/03605300600987306), [Eqs. (1.1)–(1.3), (3.7)](https://arxiv.org/pdf/math/0608640), give the harmonic extension and its Fourier energy at exponent 1/2. [Di Nezza et al., 2012](https://doi.org/10.1016/j.bulsci.2011.12.004), [Propositions 3.3 and 3.6](https://arxiv.org/pdf/1104.4345), give the nonlocal difference integral and its Fourier norm.
* [Phys. Rev. A 100, 023833 (2019)](https://doi.org/10.1103/PhysRevA.100.023833), [preprint Eqs. (13)–(16)](https://arxiv.org/pdf/1810.06932), already relates voltage and broadband photon quadratures in both time directions, including Hilbert transformation. [The electromagnetic scalar product in spatially bounded domains, Eq. (17)](https://arxiv.org/pdf/2404.09031) addresses surface measurements. Recovering an integrated norm need not recover the instantaneous positive-frequency flux.
* Internal overlap is substantial. [Note 07](../LocalPhase/README.md) distinguishes polarization and phase. [26B](../Fields/light.md) uses the nonlocal kernel in vacuum covariances. [32N](../Receivers/memory-sky.md) derives the real-time logarithmic action, and [32O](../Receivers/leviton-proof.md) uses a disk extension in electron counting. These already supply most ingredients. Indexed searches, selected texts and citations only. Retain the result if it unifies calculations or breaks a physical inference. No priority claim.

## Comparison before computing

Fix a mode with power $v^2$ and propagation speed one. Let $f$ be the primitive of $v$, a triangle of height one on [0,2] with peak at 1. Compare adding and subtracting a second copy delayed by 2, 2.25, 3, 4 and 8 relative time units, keeping disjoint energies and every pointwise power fixed. Reserve 2.25 and 8 for checks. Include time dilation by factors .5 and 3 with unchanged primitive height, amplitude scaling, an isolated waveform with nonzero time integral, a finite-band variant and a nonharmonic extension. Ordinary field theory predicts additive energy and the inverse-frequency weighted action. Coherent-state quantum theory predicts the same action in units of $\hbar$ for mean excitation count after vacuum subtraction, with photon number fluctuations. A purely time-local integration of intensity predicts no sign dependence.

Fail unification if the harmonic minimum disagrees with the broadband formula. Fail time-local additivity if the sign pairs differ, or if a derivative-based local density cannot handle a positive gap. Check by a direct frequency integral with a cutoff error, independent real-time quadrature, and a discrete variational solver with resolution and exterior truncation varied separately. Require $10^{-6}$ agreement of converged continuum comparisons and 1% for the finest extended-domain solve. Verify the quarter turn and signs on nonzero periodic harmonics. Use the 3-unit shift for an illustrative two-setting mean-count comparison, normalize each isolated pulse to one expected quantum, 65,536 launches per setting, Poisson shot noise, equal efficiency .8 and .005 known independent background counts per launch. Reject an equal mean for a difference of observed means above .05 in the expected direction. Allow additional .005 absolute bias per mean. Use seed 3307001. Account for efficiency and frequency acceptance. Do not apply this coherent-state test to threshold clicks.

## Search ledger

~~~text
n7151  Maxwell photon number norm Sobolev H 1/2 Dirichlet integral harmonic extension photon number electromagnetic potential Gross Euclidean Yang Mills Poisson action helicity
n7152  photon number integral electromagnetic fields real time nonlocal vector potential homogeneous Sobolev space positive frequency photon Hilbert transform duality action free Maxwell
n7153  radiative phase space Maxwell null infinity photon one particle complex structure Bondi Hilbert transform norm positive frequency Sobolev symplectic form radiation data time derivative
n7154  Dirichlet energy H 1/2 real line harmonic extension Caffarelli Silvestre Douglas formula harmonic conjugates symplectic Hilbert transform phase space
n7155  electromagnetic pulse action photon count time domain conformal invariance photon number Stodolsky waves measurements nonlocal optical helicity Hilbert transform classical action
n7156  causal photon flux half frequency derivative photon number nonlocal field positive negative frequencies time domain broadband photodetection real quadratures finite light pulses Hilbert transform
n7157  analytic signal photons electromagnetic energy photon number minimum principle Dirichlet norm coherent states real wave motion time and action harmonic conjugate pulse distance minimization
n7158  site:arxiv.org electric pulse photon number time domain "Hilbert transform" photons operator voltage transmission line field quadratures frequency action causal fractional Fourier
n7159  site:arxiv.org Gross "Poisson action" classical Maxwell photon number Sobolev H 1/2 conformal Bargmann Wheeler
n7160  site:arxiv.org Maxwell radiation asymptotic phase space one particle Hilbert norm Fourier Maxwell radiation field symplectic null infinity positive frequencies phase space
n7161  site:arxiv.org Dirichlet minimum norm H half harmonic extension Fourier integral Dirichlet principle Gaussian free field Dirichlet energy half laplacian half plane Douglas formula
n7162  "Unidimensional Time Domain Quantum Optics" publication DOI arxiv transmission lines title Blais photon construction Hilbert transform
n7163  "Equivalence of helicity and Euclidean self-duality" DOI Gross
n7164  Caffarelli Silvestre extension DOI 2007 fractional Laplacian harmonic extension
n7165  "Hitchhiker's guide" fractional Sobolev spaces DOI
n7166  "photon number" Dirichlet integral boundary real electromagnetic pulse carrier time classical harmonic extension photon quantization
~~~
