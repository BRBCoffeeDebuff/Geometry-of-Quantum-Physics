# 36B · Which assumption turns an optical device into a quantum instrument?

29 December 2026 UTC · [Source f958fdc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f958fdcfb29044584c58b7c2c6963045b6f73fe7)

Take the [36A state conclusion](rays-proof.md) for the inputs, references and outputs of a local device. Do not assume it respects mixtures. Test a pair with a reference on which the device does nothing. Can we derive the linear completely positive law for all its recorded branches by interchanging a calibrated test of the reference with the local device? Which part is already known? Does one finite-energy reference suffice?

## Prior work

* **Closest structural theorem.** [Wilson and Ormrod, preprint Theorem 2](https://arxiv.org/pdf/2305.20063#page=11) identifies locally applicable mixed-theory transformations with quantum channels, including the independent extension to spectators. [Simon, Bužek and Gisin, PRL 87, 170405 (2001)](https://doi.org/10.1103/PhysRevLett.87.170405), [p. 3 of the preprint](https://arxiv.org/pdf/quant-ph/0102125#page=3), discuss linearity and complete positivity. [Holman, preprint](https://arxiv.org/pdf/quant-ph/0612209) challenges the inference from no signalling alone. Treat the channel reconstruction from local applicability as prior. Distinguish commuting selective tests, statistical independence of unconditioned records and replacement of a conditional preparation.
* [D'Ariano and Lo Presti, preprint after Eqs. 3–5](https://arxiv.org/pdf/quant-ph/0211133#page=1) give tomographic faithfulness. [Channel-state duality, Theorem 1](https://arxiv.org/pdf/1906.11442#page=4) extends the fixed marginal representation. Also see [Holevo, infinite-dimensional Choi correspondence](https://arxiv.org/abs/1004.0196). Prior [31O](../Retention/surface-proof.md) used a Choi matrix for a specified polarization experiment. Treat the inversion, including its infinite-dimensional version, as prior.
* [Herbut, pure-state steering, Theorem 3B](https://arxiv.org/pdf/0809.1631#page=6) discusses the maximum chance of preparing a given direction. [J. Phys. A, DOI 10.1088/1751-8121/aba469](https://doi.org/10.1088/1751-8121/aba469), [Lemma A11](https://arxiv.org/pdf/2003.08153#page=16), bounds energy-constrained channel distances by weighted Choi distances for suitable spectra. Check the assumptions before using such a bound for ordinary oscillator energy. [Shirokov](https://arxiv.org/abs/1706.00361) gives the energy-constrained norm context.
* Screened no-signalling derivations and critiques, infinite-dimensional state-channel correspondence, faithful optical inputs, steering and later uses in continuity bounds. Some text limited to abstracts and excerpts. No comprehensive citation graph or priority claim.

## Fixed comparisons

1. Use one faithful reference with weights $p_n>0$ in the number basis. Require positive normalized joint outputs including all classical branches, unchanged unconditional reference, interchange with delayed calibrated reference tests and local substitution of verified conditional inputs. Identify what follows on a dense set without postulating linearity, what requires continuity and what would require all spectators. Try transpose, a change above cutoff and nonlinear phases. Compare steering and direct optical loss branches, with finite-energy limits and a high-level phase flip. Quantify a finite error bound or show why one fails. Include a reference with a missing component and held-out geometric parameter .37.
2. Test a two-level pair $\sqrt{.75}|00\rangle+\sqrt{.25}|11\rangle$ and an independently calibrated device behaving as identity on pure states. Try a local unitary phase that depends on reduced purity and is a sign reversal at that mixture. Compare $X$ readings in the balanced real basis. Check every marginal, no-response and joint frequencies, including placing the reference measurement before or after the device. Cross-check by explicit matrices and path amplitudes. Refine occupation truncation separately, target absolute error $10^{-9}$ on finite identities. Use a loss branch comparison at transmissions .5 and .73.
3. Primary comparison is the unconditional **joint plus** frequency when the device is first, for the calibrated identity versus the purity-dependent sign. Midpoint, .002 adverse bias per law, directional .01 risk. Keep all triggers. Calibrate time order, source and observer rotations, local records including timestamps and no detections, losses and input preparation independently. All other contrasts exploratory. No physical data supplied.

## Search ledger

~~~text
n8553  derive dynamics quantum operations local transformations complete positivity without assuming linearity remote steering no-signaling Gisin Simon Buzek entangled state locality 2025
n8554  local applicability quantum operations completely positive linear maps derive arbitrary local transformations no signalling Wilson Ormrod Barrett operational measurements nonlinear
n8555  faithful states ancillary assisted tomography D'Ariano Lo Presti continuous variables probe nonmaximally entangled infinite dimensional Choi
n8556  infinite dimensional Choi Jamiolkowski isomorphism faithful density matrix marginal quantum channel Holevo state channel duality weighted inverse
n8557  energy constrained diamond norm bounds faithful probe Choi distance finite mean photon energy truncation tomography bosonic quantum channels nonlinear extensions
n8558  "local applicability" derive dynamics quantum complete positivity Wilson routed locality quantum 2023 2024 2025 infinite dimensions
n8559  "local applicability" measurement quantum operations instruments complete positivity ancilla locality quantum transformations arxiv Wilson 2026
n8560  "infinite-dimensional" "Choi" Jamiolkowski channel state duality marginal faithful Holevo Shirokov theorem
n8561  energy-constrained diamond norm Choi distance cutoff finite energy two-mode squeezed optimal bounds tomography inverse continuity channel comparison Agustín
n8562  no signaling does not imply linear quantum dynamics Simon Gisin complete positivity theorem mixed states nonlinear extension counterexample
n8563  "On the Origin of Linearity and Unitarity" quantum Wilson isomorphism locally applicable transformations
n8564  "Refined diamond norm bounds" objectivity observers energy Choi lemmas
n8565  "Locally Applicable" quantum channels dynamical maps conditions Wilson pure measurement updates 2025
n8566  site:arxiv.org Wilson Ormrod locally applicable transformation quantum linearity 2023 theorem
n8567  arXiv Wilson quantum local applicability unitary dynamics linear quantum transformation Ormrod theorem complete positivity infinite dimensional
n8568  site:arxiv.org bosonic "Refined diamond norm bounds on the emergence"
n8569  site:arxiv.org "Choi" "trace class" Shirokov channels isomorphism faithful fixed partial trace generalized
n8570  remote preparation arbitrary pure state infinite dimensional Hughston Jozsa Wootters theorem range square root steering positive probability finite energy ensemble Hadjisavvas
n8571  infinite dimensional steering range of reduced density operator criterion pure states remote preparation Herbut Schrodinger mixture lemma probability
n8572  "On the Origin of Linearity and Unitarity" Wilson DOI published 2024 2025 local applicability
n8573  probability steering pure state p maximum inverse reduced density operator infinite dimensions theorem Hadjisavvas square root range ensemble HJW
n8574  absolute state preparation probability steering (rho^-1) maximum weights convex decomposition state pure state rank one Schroedinger steering DOI
n8575  faithful Choi infinite dimension single state finite energy channel diamond energy constrained Shirokov theorem spectral distribution optimal worst case vacuums bosons
~~~
