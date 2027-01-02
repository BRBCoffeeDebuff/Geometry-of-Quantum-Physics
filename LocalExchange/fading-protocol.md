# 60Q · How well can a phase scan measure coherence when the phase drifts?

31 December 2026 UTC · [Source f19fecee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f19fecee81f6558c5acf393fd4ff2d121aecd32d) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Within [60P](paired.md), randomize the relative phase independently of the occupations. Keep all other parameters fixed and calibrated. Relate the whole binary coincidence fringe to the negativity after averaging over unobservable local phases. Determine a sharp stability exponent for absolute error in the fringe. Attack the claim with uniform, two-point, rotated and many-point phase laws, finite phase steps and zero efficiency.

## Closest results

- [Vidal and Werner, Eqs. 1–4](https://arxiv.org/pdf/quant-ph/0102117#page=1), [PRA 65, 032314](https://doi.org/10.1103/PhysRevA.65.032314) define negativity. [Khasin, Kosloff and Steinitz, Theorem 1 and Corollary 2](https://arxiv.org/pdf/quant-ph/0701005#page=2), [PRA 75, 052325](https://doi.org/10.1103/PhysRevA.75.052325) already reduce it to the sum of absolute off-diagonals above the diagonal for Schmidt-correlated states.
- [Sperling and Vogel, Eqs. 1–4 and 9](https://arxiv.org/pdf/1206.0165#page=2), [NJP 14, 055026](https://doi.org/10.1088/1367-2630/14/5/055026) dephase one squeezed pair, including wrapped Gaussian noise, and treat correlated number states. See also the phase diffusion work cited there as [27](https://doi.org/10.1103/PhysRevA.79.022122). [Michálek et al., Eqs. 12–13](https://arxiv.org/pdf/2007.08310#page=3), [Phys. Rev. Applied 14, 024003](https://doi.org/10.1103/PhysRevApplied.14.024003) infer negativity from intensity moments with a particular noisy twin-beam model.
- The Poisson integral on a disk and its smoothing of circular Fourier modes are standard analysis. Here the question is the pair of radii fixed by **this** four-mode source and lossy threshold readout, including the best possible error exponent. The [optical references in 60P](paired-protocol.md) apply. Limited indexed searches including later title references, no priority inference.

## Independent checks

Use the original settings and a bright case $\mu=1,a=b=0.95,x=y=10^{-4}$ for a second-harmonic demonstration. Hold out a skew discrete phase law with unequal efficiencies. Check the complex first four coefficients by direct phase quadrature, negativity by finite partial transpose and the analytic tail bound, tolerance $10^{-9}$ plus truncation. Separate numerical aliasing and statistical error. Use a single predeclared second-harmonic score on fresh pulses for an equal mixture of phases 0 and $\pi$ versus uniform phase. The readout and source model still assume quantum mechanics.

## Search log

~~~text
site:arxiv.org relative phase unknown discrimination compressed thermal pair phase random phase second harmonic visibility phase oversampling Fourier aliasing Poisson kernel interference squeezed states
site:arxiv.org relative phase distribution photon interference tomography multiphoton fringes phase diffusion squeezed PDC double pair coherence higher orders
site:arxiv.org phase retrieval quantum tomography higher order coherences phase cycling distinguish phase randomization discrete randomization optical source homodyne blind spots unbalanced harmonics
site:arxiv.org interference relative phase optimal uniform phase settings phase randomization discrimination Poisson kernel trapezoidal minimax potential polarization circle equal spacing inverse square
site:arxiv.org phase randomized laser discrete phase mixtures distinguishability unambiguous Legendre polynomials Hong Ou Mandel interference higher harmonics phase calibration
site:arxiv.org maximally correlated negativity Schmidt correlated Khasin Kosloff trace distance formula
site:arxiv.org phase diffusion negativity two-mode squeezed vacuum logarithmic negativity dephasing entanglement numerical Fourier Schmidt-correlated
site:arxiv.org negativity phase randomized entanglement quantification phase noise dephasing squeezed states phase diffusion entanglement quasiprobability Vogel Sperling
site:arxiv.org quantifying entanglement negativity from two-mode interference fringes multiphoton correlation harmonics high dimensional frequency visibility threshold phase noise twin beams
"Negativity as a distance from a separable state" optical negativity Schmidt-correlated phase damping optical interferometry 2024 2025
"Entanglement quasiprobabilities of squeezed light" phase diffusion squeezed dephased entanglement experimental 2025 2026 witness negativity
"Poisson kernel" phase distribution squeezed state twin beams fourier threshold detectors interference photon pairs visibility recording phase randomization
Poisson kernel convolution conditional stability estimates Holder exponent harmonic continuation three circles interior circle inverse problem inverse Laplace analytic continuation
~~~
