# 30V · Does measuring the field and its noise fix a unit of action?

28 December 2026 UTC · [Source edf1ebf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/edf1ebf539feab8e19cab7dbed5fe106ca850023) · [Single history test](looptest.md)

## Screen and smallest claim

Test identifiability of an effective commutator scale from a causal two-surface **linear** optical device. Admit both output modes, all local quadrature angles, absolute field calibration and calibrated displacements. No prior certification that any input is pure, at a known temperature or in the vacuum. Does the output geometry plus the entire family of these distributions suffice? If a counterexample survives, identify exactly which added condition would remove it.

* [Kamenev and Levchenko, Advances in Physics](https://doi.org/10.1080/00018730902850504), [after Eq. (30)](https://arxiv.org/abs/0901.3586), separate state-independent retarded oscillator response and the occupation-dependent Keldysh component. [Clerk et al., RMP](https://doi.org/10.1103/RevModPhys.82.1155), [Eqs. (2.7), (2.14)–(2.16)](https://arxiv.org/abs/0810.4729), connect asymmetry, response and symmetrized noise at thermal equilibrium. [Hsiang et al., Physics Letters B](https://doi.org/10.1016/j.physletb.2019.06.062), [pp. 5–6](https://arxiv.org/abs/1906.00530), distinguish retarded and Hadamard functions. [Galley](looptest-protocol.md) discusses doubling. Use a finite retarded constraint with a response variable. This is a representation without an assertion of two physical times.
* [de Gosson, preprint](https://arxiv.org/abs/1612.05578), §3, Eqs. (11)–(12) and following text, explicitly gives the lower action-scale ambiguity of a Gaussian Wigner function. [Weedbrook et al., RMP](https://doi.org/10.1103/RevModPhys.84.621), [Eq. (17)](https://arxiv.org/abs/1110.3234), and [Caruso, Giovannetti and Holevo, NJP](https://doi.org/10.1088/1367-2630/8/12/310), [Eqs. (2.5)–(2.8)](https://arxiv.org/abs/quant-ph/0609013), give the covariance and channel conditions in their conventions. [Veitch et al., NJP](https://doi.org/10.1088/1367-2630/15/1/013037), [Theorem 1](https://arxiv.org/abs/1210.1783), treats classical simulation with nonnegative Wigner representations.
* [Mariantoni et al., PRL](https://doi.org/10.1103/PhysRevLett.105.133601), [Eq. (2), Figs. 2–3](https://arxiv.org/abs/1003.3194), use thermal microwave inputs and calibrated correlation measurements. Their temperature dependence is additional information. [26I](../Fields/receiver-proof.md#4-finite-comparison-and-incident-quantum-noise) computed a switched receiver covariance. [27U](../WaveHistory/hologram.md) investigated missing power calibration. Supply that calibration here.
* Search included experimental practice, influence functionals, holographic response and subsequent covariance studies. Some hits only accessible as abstracts. Use the prior results, with no priority claim for the application to two recording surfaces.

## Fixed design

One equal-frequency input mode and one unused input port of a passive splitter at the first surface. Use transmission .64. Keep the reflected record and propagate the other mode through a rotation of .73 radians at a positive delay to the second surface. Add independent controlled displacements before the first surface and after propagation. A separate reference supplies the angle and independent calibration supplies the quadratic energy units. Measure one quadrature per site per shot. Compare retarded classical waves, a doubled constraint and ordinary Gaussian quantum optics for the same preparation information.

* Use action unit $A_0$ defined by the independent amplitude standard. Input quadrature covariance $.8 I$, unused port $.5 I$ in these units. Try commutator scales 1, .5, 1.2. Change the port to $.85 I$ at fixed response. Check zero and full transmission, sign of the tap, reversing the delay, and anisotropic inputs. Hold out transmission .37, angle −.42 and scale .63. Compare a direct matrix and independent coupled-mode evolution, boundary value reconstruction, thermal number sums of characteristic functions and joint sampling. Matrix and characteristic tolerance $10^{-8}$, oscillation refinement $10^{-6}$, sampling by simultaneous 99% bounds.
* One proposed variance test on 512 independent gates. Recombine both same-axis readings numerically to isolate the port. Zero-mean calibrated null variance .50 against .85 with .02 adverse variance uncertainty on each side. Reject the low-noise implementation for mean square above .66. Require size below .005 and power above .95. No assignment of a discrete click. Report no power to distinguish exactly coincident laws. All variants are diagnostic.

## Search ledger


~~~text
m5660  Gaussian attenuator channel complete positivity bound added noise matrix commutator thermal environment vacuum Weedbrook Holevo Caruso identify Planck constant covariance matrix noise
m5661  Wigner symplectic covariance matrix different values Planck constant admissible Gaussian distributions quantum mechanics de Gosson Narcowich Wigner spectrum Gaussian state identification hbar
m5662  cascaded open systems optical unidirectional input output theory two resonators temporal boundary signals noise response Gardiner Carmichael coherent cascaded fields
m5663  Feynman Vernon influence functional retarded Green function noise kernel two history closed time path linear response fluctuations field equilibrium holography boundary
m5664  Schwinger Keldysh doubled action retarded Green function independent Keldysh component distribution function thermal noise classical Martin Siggia Rose quadratic bosonic systems
m5665  absolute calibration Planck constant from photon fluctuation response microwave measurement thermal quantum noise thermometry vacuum symmetrized voltage noise homodyne amplifier
m5666  optical Gaussian quantum channels tomography estimation excess thermal noise coherent state output covariance loss passive attenuation model homodyne quadratures classical simulation 2026
m5667  holographic Schwinger Keldysh retarded correlator independent state symmetric noise boundary black holes nonequilibrium fluctuation dissipation response
m5668  measuring unknown effective Planck constant with homodyne quadrature noise vacuum classical stochastic electrodynamics action identifiability linear response experiments 2026
m5669  complete positivity capacity Gaussian channel one mode minimal noise determinant condition Gaussian classical phase space uncertainty matrix vacuum tomography 2026
m5670  Planck spectroscopy quantum noise unbalanced hybrid microwave beam splitter two temperatures Menzel reciprocity cross correlations  microwave 2010 homodyne
m5671  complete positivity Fock channel determinant Gaussian channel T N Eq 108 Weedbrook Gaussian Quantum information attenuator thermal environment Holevo
m5672  Gaussian Wigner functions quantum positive classical simulation homodyne measurements hidden variables Bartlett Mari Eisert probability efficient thermal Gaussian measurements quantum optics vacuum 2026
~~~
