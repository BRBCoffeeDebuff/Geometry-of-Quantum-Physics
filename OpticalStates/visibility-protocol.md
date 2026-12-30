# 48V · How many visibility settings can identify the photon distribution?

30 December 2026 UTC · [Source bc59a6c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bc59a6c8827f6a3130b443c269ecc2e02a7535be) · [Plan](../RESEARCH_PLAN.md)

## Screen

* [Photocount reconstruction, Eqs. (1)–(3)](https://doi.org/10.1103/PhysRevA.74.063830), [coincidence calibration, Thm. 1](https://doi.org/10.1364/OE.27.005297) and [48S](darkmode-protocol.md) study binomial loss and detector efficiency. [Richardson extrapolation, Eqs. (15)–(18)](https://doi.org/10.1103/PhysRevA.106.062436) and [photon loss mitigation, §6](https://doi.org/10.22331/q-2026-03-16-2030) address noise extrapolation. Treat the polynomial method as prior.
* [General multiphoton interference, Eqs. (1)–(3)](https://doi.org/10.1103/PhysRevX.5.041015), [path discrimination, Eqs. (5)–(8)](https://doi.org/10.1103/PhysRevA.98.022110) and [distinguishability expansion](https://doi.org/10.1103/PhysRevLett.120.220502) discuss overlap and interference. The question here is the smallest number of strictly nonzero visibility values for upstream number identification with an unknown source, using total versus time-group records. Consulted full text and selected citations where available. Coverage partial. No priority claim.

## Comparison

For the balanced delay, add a controllable **independent auxiliary degree of freedom** in the paths with one-particle overlap $\rho$. Detect both marker components indiscriminately at one exit. This keeps all diagonal transmission probabilities fixed. Compare a change of the first splitter with no added marker, phase randomization without a marker, and fully marking one path. Resolve at least the total number. In a second version retain alternating arrival groups. Allow phase masks, hidden internal states, arbitrary duration $M\ge3$ and known cap $D$. Count distinct visibility magnitudes and the required phase controls separately. Prove sufficiency and seek physical counterexamples with fewer settings. Report stability separately.

## Checks

Recover the count law on two-polarization number patterns at $D=4$, three and five times. Compare total, odd/even and complete time records. Test an asymmetric splitter separately. Test the original 48R mixtures at $\rho=1/2$, efficiency .90 using exactly one count with .001 absolute error per rate, .01 risks. Compare with ordinary phases giving the same first-order visibility. Include exact equal-output witnesses by multiplication if possible. Error tolerance $10^{-8}$ for recovered probabilities with explicit rank thresholds.

## Queries

~~~text
1 photon number reconstruction variable beamsplitter transmission interferometer conjugate losses variable attenuator decoy statistics calibration visibility unknown photon indistinguishability polynomial extrapolate
2 site:arxiv.org photon number distribution no-click probabilities different quantum efficiencies variable beam splitter attenuation inversion upper bounds finite cutoff
3 site:arxiv.org higher order partially distinguishable photons extrapolation visibility polynomial interpolation noisy boson sampling zero noise mitigation transfer beam splitter transmission probabilities distinguishability
4 site:arxiv.org polynomial interpolation extrapolation photon loss photon number reconstruction Chebyshev nodes optimal Richardson photonic quantum error mitigation
5 site:arxiv.org zero noise extrapolation linear optics partial distinguishability visibility polynomial mitigation photon counting interferometer 2025 2026
6 site:arxiv.org optimal polynomial extrapolation Chebyshev nodes Richardson minimum variance optimal experimental design coefficients Krebs Hoel Levine
7 site:arxiv.org variable reflectivity beamsplitter delay visibility inversion incomplete temporal photon number statistics variable beam splitter transmission tomography time-resolved
8 site:arxiv.org photon probability calibration rigor lower bounds photocount variable loss coincidence attenuation reconstruction interpolation finite number exact
9 site:arxiv.org tunable distinguishability which-path marker auxiliary polarization path interferometer visibility loss dephasing photon time delays multi photon distinguishability controlled path
10 site:arxiv.org partial path labeling auxiliary mode interferometer fringe visibility Mach Zehnder complementarity adjustable overlap polarization temporal modes all orders correlation photon
11 site:arxiv.org distinguishability path marker overlap zero-noise extrapolation interferences multi-photon timing visibility settings Gram polynomial
~~~
