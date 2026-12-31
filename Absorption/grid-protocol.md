# 30X · Can a finite reference menu replace continuous rotation?

28 December 2026 UTC · [Source f4c8622](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f4c8622d16beed7181c4fe23f0d289bcf54a1dad) · [Continuous-angle result](bracket-proof.md)

## Screen and claim

Retain the matched modes, calibration and setting independence of 30W. Seek a uniform error bound on **two specific even statistics** with finitely many common angles. No assumption on photon count or input energy in the exclusion proof. The same mode and a true projection must be measured for all angles. Distinguish common angle error from drift in relative phase.

* [Phys. Rev. A 54, 3682](https://doi.org/10.1103/PhysRevA.54.3682), abstract, links full homodyne reconstruction to a Fock dimension and discusses truncation. [Badbaria et al., preprint](https://arxiv.org/abs/2607.17023), Eq. (13), average a number estimator over a uniformly random angle. [Zaw and Scarani, npj Quantum Information](https://doi.org/10.1038/s41534-025-01098-7), [three-angle protocols](https://arxiv.org/abs/2411.03132), examine different finite-setting sign witnesses. No inference from the inability to reconstruct a whole state to these two scores.
* [Keller, Lasser and Ohsawa](https://doi.org/10.1137/15M1028388), [p. 3](https://arxiv.org/abs/1506.08880), give the positive Gaussian-smoothed phase-space representation. [Chabaud et al., TQC](https://doi.org/10.4230/LIPIcs.TQC.2020.3), [Theorem 1](https://arxiv.org/abs/1905.12700), give an approximate optical equivalence statement under a cutoff. Use only the established positive Husimi measure and Gaussian convolution identity here.
* [Koksma–Hlawka inequality, Theorem 3, lecture notes](https://math.pku.edu.cn/teachers/litj/notes/appl_stoch/lect9.pdf#page=5) is the usual bounded-variation integration estimate. Apply the one-dimensional version to an angular projection, with a self-contained proof. Search covered finite-phase estimates, quantum certifications, coherent-state representations and discrepancy through the date above. Some abstracts and excerpts only. No priority claim for combining the tools.

## Fixed design

Keep both target endpoints .70 and 1.25 and the .95 forecast. Broaden the lower kernel to L = .76 to leave a smoothing margin, and use exponent coefficient s = .5 for the upper test. Try 8,192 equally spaced angles modulo π, independently and uniformly chosen with possible common calibration errors of .000020 radians per angle, plus overall unknown phase. Keep distinct control of relative angle and gain. Attempt a bound via Gaussian convolution, angular variation and monotonicity of the upper score.

* Proposed test on 131,072 independent pairs. Require size below .005 and joint power above .95. Reject small scales for lower mean below −.035 and large scales for upper mean above .800. Budget an extra .005 absolute error on each score. Use the actual finite-grid null bound. Test 1, 2, 4, 16, 64, 512 and 8,192 settings with 127 held out. No searching for a minimum grid or retuning after a failure.
* Check high coherent amplitude, narrow squeezed inputs, common offset, perturbations of the menu, a broken single-axis calibration, and correlated setting leakage. Compare analytical means, deterministic angular sums, independent integration of Gaussian smearing and sampled two-port readout. Absolute target $10^{-8}$ for identities, $10^{-6}$ for refinement, 99% simultaneous sampling coverage. Separate finite-menu bias from shot error and missing channels. All variants diagnostic.

## Search ledger


~~~text
m5699  homodyne quantum state certification discrete angles finite phase randomization pattern functions aliasing uniform error bound without photon cutoff energy truncated tomography
m5700  quantum optics finite quadrature directions nonclassicality proof Wigner function negative witness quadrature measurements without finite photon number constraint Fock statistic pattern functions finite phase averaging
m5701  phase averaging finite local oscillator angles operator norm convergence rotational twirling harmonic oscillator position functions compactness noncompact energy unconstrained Hermite estimates
m5702  rotated quadrature observables angular discretization operator norm sum Gaussian functions harmonic oscillator compactness uniformly approximating Wigner witnesses without energy bounds
m5703  nonclassicality detection only three quadratures precession protocols Tsirelson oscillator finite directions Wigner negativity phase space witness Dawson function detection homodyne 2026
m5704  tomography finite number of phases homodyne photon statistics sampling functions error estimation phase discretization D'Ariano Leonhardt Bužek cutoff energy bound
m5705  quantum Bochner theorem finite number settings measurement Wigner negativity nonclassicality finite phase uncertainty constraints effective Planck constant positivity matrix optimal measurement
m5706  average of rotated Gaussian multiplication operators harmonic oscillator Hermite polynomials compact ideal crossed product Riemann sums operator norm convergence discrete rotations symplectic group analysis
m5707  classical oscillator nonclassicality few quadrature projections Wigner negativity tests reliable realistic detector matched homodyne Kiesel Chabaud Zaw Tsirelson 2026
m5708  Husimi Q function anti-normal ordering heterodyne deconvolution Gaussian witness finitely many angles homodyne sample optical phase insensitive operator norm without energy cutoff
m5709  finite phase settings underdetermination quantum homodyne tomography positivity compatibility limited angle quadratures pattern functions truncation error photon number fidelity Leonhardt Munroe
m5710  homodyne tomography from finite angles reconstruction methods energy independent estimator expectation fidelity bounds quantum CV optical pattern function discretization quantum 2026
m5711  Koksma Hlawka 1D equally spaced trapezoidal rule bounded variation error periodic shifted grid circle discrepancy total variation quadrature angle integration theorem
m5712  anti Wick Weyl symbol heat convolution theorem coherent states Husimi Gaussian smoothing expectations Weyl transforms 1995 Cahill Glauber
m5713  Husimi distribution classical positive quantum homodyne witness bounded variation finite phase randomization measurement discretization continuous variable Gaussian state certification fidelity energy without energy cutoff
~~~
