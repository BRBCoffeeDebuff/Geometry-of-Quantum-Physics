# 30W · A finite action-scale comparison from two recording surfaces

28 December 2026 UTC · [Source 512560d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/512560d53077d18681d18f16d2e1ae1bda3cb58a) · [Gaussian ambiguity](surface.md)

## Screen and remaining claim

* [Bröcker and Werner, J. Math. Phys. 36 (1995)](https://doi.org/10.1063/1.531326), §V, already treat the vacuum–one-photon mixture. The section reference was verified through [Frigerio et al., November 2026 preprint](https://arxiv.org/abs/2611.03544), Appendix A, Lemma 3, Eqs. (A28)–(A30) and the paragraph citing §V. That lemma includes coherent superpositions as well. [Dias and Prata, Rep. Math. Phys.](https://arxiv.org/abs/0812.0043) address pure states. Treat all these exact compatible-scale statements as prior work.
* [Lvovsky et al., PRL 87](https://doi.org/10.1103/PhysRevLett.87.050402), [Eq. (5) and Fig. 3](https://arxiv.org/abs/quant-ph/0101051), model loss by adding vacuum. [Babichev, Appel and Lvovsky, PRL 92](https://doi.org/10.1103/PhysRevLett.92.193601), [p. 2, phase settings](https://arxiv.org/abs/quant-ph/0312135), measured simultaneous local quadratures on a divided pulse. Their experiment is precedent for the optical geometry. No data reused.
* [Lvovsky and Raymer, RMP](https://doi.org/10.1103/RevModPhys.81.299), [Eqs. (23)–(24) and subsequent number kernels](https://arxiv.org/abs/quant-ph/0511044), review direct estimation of overlaps from quadratures. [Chabaud et al., PRX Quantum](https://doi.org/10.1103/PRXQuantum.2.020333) study certification with double homodyne. Use standard phase averaging and a vacuum overlap estimator. The narrower goal is a **bounded two-sided comparison** against all oscillator scales outside a fixed interval using readings from both surfaces. Compare single records with paired records under identical input calibration.
* Searches covered spectrum, rescaling, detectors, phase scans, witnesses and Gaussian concentration. Some results only available in indexes or by citation. No priority claim. Test compatibility under the oscillator and quadrature laws only.

## Frozen comparison

Supply a forecast with action step 1 in the [30V units](surface-proof.md). One input has occupation 1 with probability .95 and 0 otherwise. The other is vacuum. Split equally. Absorb known uniform propagation and detection loss into the occupation at the effective input for forecasting only. Detect one quadrature per site simultaneously, with a common uniformly random angle and relative phase undoing propagation. Compare any quantum state at the candidate scale, including an unknown state of the spare mode. Compare ordinary classical fields with actual projected quadratures. Keep all shots.

* Aim to exclude every scale at or below .70 and every scale at or above 1.25. On the reconstructed signal use the vacuum overlap pattern at scale .70 normalized to 1 on its own vacuum. Reject the small scales for mean below −.048. On the reconstructed spare mode use the mean of exp(−2 times the squared quadrature). Reject large scales above .556 if a uniform upper bound holds. Assume absolute systematic errors .010 and .005 respectively, including the angle and gain budget. Plan 65,536 independent pairs, family size below .005 and joint power above .95. Withdraw any endpoint failing proof or design. No unbounded variance premise for tested states.
* Verify with direct quadrature integration, independent oscillator projections and simulation of the two observed arms. Test occupation 0, .40, .50, .95, 1 and transmissions 0, .5, 1, reserving .78 and .37. Include phase error, wrong sign, shuffled pairing and vacuum miscalibration. Target $10^{-8}$ exact, $10^{-6}$ refinement and 99% joint simulation coverage. Distinguish a numerical quadrature grid from actual randomization of angles. Log each failed variant.

## Search ledger


~~~text
m5673  Narcowich Wigner spectrum mixed state convex combination vacuum one photon Fock state losses Gaussian polynomial effective Planck constant admissibility Wigner scaling hbar
m5674  different effective Planck constants same Wigner function Fock states polynomial Gaussian nonGaussian mixed Narcowich Wigner spectrum discrete radial quantum Bochner theorem positivity
m5675  change of Planck constant harmonic oscillator Fock diagonal Wigner distribution phase space dilation scale invariance attenuation single photon Wigner spectrum Dias Prata de Gosson spectrum
m5676  quantum phase space dilatations positive maps Fock states transmission thermal additive scaling Gaussian positivity one photon characteristic function generating function Laguerre
m5677  Wigner functions on non-standard symplectic vector spaces eta positive type admissible Planck constants pure and mixed states counterexamples interval Wigner spectrum 2026
m5678  single photon loss homodyne quadrature histogram uncalibrated vacuum optical tomography efficiency anisotropic quadrature statistics Wigner reconstruction single photons Lvovsky uncalibrated detector 2026
m5679  quantum non gaussianity mixtures single photon vacuum absolute shot noise free calibration homodyne self calibration vacuum noise optical state reconstruct calibrated single photon probability distributions
m5680  scaling Wigner quasidistribution phase dilation negativity spectrum Fock diagonal states in quantum optics radial Wigner functions Laguerre criterion positivité 2026
m5681  unknown Planck constant nonGaussianity operational identifiability Wigner functions Narcowich spectrum convex mixture mixed states example interval active research
m5682  Narcowich-Wigner spectrum exact characterization mixed Gaussian times polynomial Fock states 2026 citations pure state quantum Wigner distribution values Planck constant
m5683  Narcowich Wigner spectrum lossy single photon attenuated Fock state beam splitter mixture analytic expression Unifying entanglement non-classicality 2026
m5684  Narcowich Wigner spectrum lower endpoint lossy photon pure loss channel deconvolution nonclassical depth loss thermal broadening mixed states Laguerre convex mixtures diagonal
m5685  optical homodyne tomography single photon Wigner function mixture vacuum Eq Lvovsky 2001 pulsed single photons efficiency reconstructed density matrix
m5686  mixed quantum states Wigner scalar Narcowich spectrum point examples annulus disconnected radial eigenvalues Gaussian polynomial first excited harmonic oscillator 2026
m5687  Bröcker Werner 1995 mixed states with positive Wigner functions Narcowich Wigner spectrum section V physical states mixtures vacuum single photon original DOI reference
m5688  measuring detector vacuum overlap homodyne pattern function bounded Dawson function photon number probability estimator diagonal matrix element phase randomized homodyne characteristic function Richter Leonhardt D'Ariano 1995
m5689  dual mode single photon homodyne simultaneous rotated quadratures recombine sum difference nonlocal Wigner function efficiency mode reconstruction electronic beam splitter virtual mode homodyne photon subtraction Lvovsky
m5690  estimating hbar lower bound homodyne data rescaled vacuum probability positivity pattern function Wigner spectrum quantum state tomography incompatible unknown Planck constant action scale nonclassicality witness
m5691  finite sample certification Wigner negativity homodyne no tomography bounded witness reduced detection efficiency quantum Bochner matrix photons Chabaud Mari Kiesel 2026
m5692  multi mode optical homodyne tomography reduced single mode virtual beam splitter conditional quadrature procrustean photon loss correlated two mode random phase global phase shared local oscillators shot noise calibration Laguerre overlap
m5693  binary joint distributions classical local Wigner positive single photon split homodyne quadratures classical reinterpretation fixed impedance symmetry vacuum calibrated photon number action witness
m5694  phase averaged homodyne concentration vacuum maximum probability interval Gaussian window Fock state quadrature expectation exponential gaussian bound quantum tomography Chabaud
m5695  photon number pattern function vacuum estimator homodyne Dawson 2 minus 4xF bounded overlap gaussian Wigner fidelity vacuum state estimation balanced homodyne measurements
m5696  maximum Gaussian function expectation random quadrature homodyne vacuum radial projector thermal state scaled quantum uncertainty bounded witness quantum optics phase randomization
m5697  homodyne photon number generating function Gaussian bounded kernels measuring vacuum probability density matrix Wigner function nonclassicality pattern functions unbounded inverse efficiency loss
m5698  minimum variance quantum harmonic oscillator phase averaged gaussian kernel vacuum maximum quadrature small ball probability entire continuum effective Planck constant intervals test homodyne 2026
~~~
