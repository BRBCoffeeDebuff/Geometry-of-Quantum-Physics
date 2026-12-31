# 34E · A physical way to obtain the distance bound

29 December 2026 UTC · [Source 062f2b4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/062f2b43ccefc0d7888630c26b4b2f011a128231)

**Smallest claim.** Prepare the unique equilibrium ground ray of a Hamiltonian depending affinely on externally calibrated force quadratures. Compare two settings using the cost of a sudden change of force and the excitation gap at the final setting. Can a static response measurement enforce the bound of [34A](clock-proof.md) without a prior coherent-state map? For equal frequencies test whether the same force law also supplies the calibrated free energy. Specify the clock independently. Test the scope at zero gap and at unequal frequencies.

## Closest results

* [Hangleiter et al., Lemma 2, Eq. 12](https://arxiv.org/pdf/1602.00703#page=5) bound ground fidelity by energy above the unique ground divided by the gap. Their two-sided estimate assumes a finite maximum energy and a low mean. Use only the one-sided part from the spectral inequality. [Aolita et al., Eqs. 19–20](https://arxiv.org/pdf/1407.4817#page=7) already use the inverse-circuit number expectation in photonic certification. Treat energy-based fidelity certification as prior, including a reversible nulling test.
* [Albuquerque et al., PRB 81, 064418](https://doi.org/10.1103/PhysRevB.81.064418), [preprint §II](https://arxiv.org/pdf/0912.2689), compare the static second derivative of ground energy with fidelity susceptibility. [Onishi and Fu, preprint Eq. 21](https://arxiv.org/pdf/2401.13847#page=3) relate spectral gaps, static response, and quantum weight, with equality qualifications for single-frequency absorption. These are established response ideas. The present check concerns a finite change in an affine force together with reconstruction of a prepared family under time advance.
* [34A](clock-checks.md) already supplies a counterexample to energy and covariance alone. Do not count the same twist twice. The [calibration limits](window.md) remain. A channel contraction argument would still need an input metric or independently characterized inputs. Scan included linear response, harmonic and nonclassical oscillator sources, optical receivers, passive dynamics, verification and later metrology. Limited indexed results and selected articles, no priority claim.

## Tests before derivation

Use an open ball of force labels $x$, real linear force coupling $H(x)=H_0-V(x)$, common quadratic form domain, unique attained ground energy $e(x)$, and a positive independently known excitation gap. Test a negative quadratic $e(x)$, then weaker curvature control. Keep a sudden switch distinct from a slow preparation and count the applied work. Compare the ideal oscillator with a saturable two-level system driven by the same linear force and the same zero-force gap, and with a nonaffine phase depending on radius. Check whether a gap at the origin alone suffices, and isolate hidden uncoupled levels.

Use frequency and energy units one, $H_0$ a number ladder or its first two levels, adjacent matrix elements $-\sqrt{n+1}\,z$ for the drive. Primary comparison is a calibrated switch from $z=.5$ to $z=-.5$, measuring occupation of the new ground, with .005 bias and .01 one-sided errors per specified model. Hold out a complex quarter turn and an unequal-radius pair. Compute excess energies, ground probabilities and gaps by direct diagonalization and separate formulas. Target $10^{-8}$ on converged finite-basis comparisons. Include switch-duration errors by real evolution and refine time and basis separately. Keep all missing outcomes and account for one measurement's actual scope.

## Search ledger

~~~text
n7512  quantum control inversion test relative energy above ground gap fidelity overlap bound Hamiltonian energy witness variational state preparation echo Loschmidt
n7513  energy fidelity witness unbounded Hamiltonian inverse unitary verification quantum optical number operator vacuum target Aolita Hangleiter
n7514  quantum kernel overlap reverse state preparation circuit photon number nulling Kennedy receiver coherent state communication arbitrary states passive contraction
n7515  quantum metrology echo inverse parameter estimation excess energy spectral gap quantum metric fidelity susceptibility displacement quantum Fisher information
n7516  operational wave packet nonexpansion passive energy preserving source channel dilation quantum data processing quantum trace distance pure states frequency gap weighted photon count
n7517  match two quantum states optical nulling receiver excess energy photon number vacuum fidelity comparison Gaussian state verification
n7518  ground state fidelity susceptibility upper bound energy second derivative spectral gap affine Hamiltonian static susceptibility equality harmonic oscillator quantum metric
n7519  harmonic oscillator characterization static susceptibility gap saturation inequality displaced ground state uniqueness commutation relations coherent states
n7520  fidelity susceptibility energy susceptibility gap linear perturbation Hamiltonian ground state stiffness Gu You Albuquerque inequality zero temperature
n7521  quantum geometry measured static polarizability upper bound gap optical conductivity sum rules quantum metric harmonic insulators Onishi Fu
n7522  ground states under static force exactly quadratic ground state energy uniform gap characterization harmonic oscillator Weyl coherent displacement quantum control
n7523  quantum metric static susceptibility upper bound excitation gap saturation response frequency harmonic oscillator equality ground energy force
n7524  site:arxiv.org "fidelity susceptibility" "gap" "energy" Albuquerque upper bound second derivative ground state
n7525  site:arxiv.org fundamental lower bound fidelity of ground state energy above gap Hangleiter target Hamiltonian verification lemma energy overlap
n7526  site:arxiv.org optical quantum state verification Aolita fidelity bound vacuum inverse unitary photon number
n7527  site:arxiv.org static susceptibility bound quantum geometry fidelity spectral gap latest 2025 equality proof harmonic oscillators
n7528  site:arxiv.org displaced ground state saturation phonon gap static susceptibility harmonic oscillator linear force rigidity Berry phase coherent states Kohn theorem
n7529  site:arxiv.org Bregman divergence quantum fidelity bound gap ground state energy convexity Hamiltonian displacement affine
n7530  site:arxiv.org critical scaling fidelity susceptibility Albuquerque Troyer energy formula bounds
n7531  site:arxiv.org "fidelity susceptibility" excitation gap upper bound You Li Gu inequality fidelity susceptibility second derivative energy ground state perturbation
n7532  "fidelity susceptibility" "energy gap" ground state inequality energy curvature bound perturbation fidelity susceptibility gap exact relation derivatives
n7533  site:arxiv.org quantum harmonic oscillator rigidity ground state affine fields saturated sum rule Kohn exact coherent states uniform static force energy gap spectrum
n7534  site:arxiv.org quantum information geometry nonlinear susceptibility upper bounds subgap fluctuations 2026 quantum metric gap
n7535  site:arxiv.org nonclassical ground states driven harmonic oscillator Wigner deformed commutators weighted shift variational quadratic ground energy coherent displacement
~~~
