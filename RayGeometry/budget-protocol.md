# 34J · Does an energy budget for the force channels determine a whole wave?

29 December 2026 UTC · [Source 4f97e9f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4f97e9f2f4b1de17c9855c8117eec62fbd67c1cb)

**Smallest claim.** A free source has a positive clock $H$ and a unique vacuum. A linear map $W$ from its energy form domain to a frequency label tensor a remaining source state intertwines free time with the sum of the label and remaining clocks. Assume $\|Wv\|^2\le\|\sqrt H v\|^2$. Couple a classical complex signal $a$ by subtracting $2\operatorname{Re}\langle a\otimes v,Wv\rangle$ from free energy. If the equilibrium reaches $-\|a\|^2$ for chosen signals, can one infer their full overlaps using only these data? Include degenerate, resonant and arbitrarily low frequencies. Compare to the boundary action of a real pulse. Identify what is hidden inside $W$ and what a purely scalar inequality misses.

## Prior results to keep separate

* [Abstract semiclassical analysis of the van Hove model, §2.2 Eq. 15 and Theorem 2.6](https://arxiv.org/pdf/2407.20603#page=21) gives the standard Hamiltonian on bosonic Fock space, coherent displacement and infrared thresholds, citing earlier theory. Lemma 2.4 and Remark 2.7 compare classical and quantum minima. [Later work, Corollary 2.5](https://arxiv.org/pdf/2505.19977#page=4) describes algebraic ground states beyond normality in the vacuum representation. The coherent ground of a linearly driven free field and the infrared problem are prior.
* Standard bosonic estimates and the annihilation distribution are already available, e.g. [Dam and Hinrichs §2, Appendix D](https://arxiv.org/pdf/1909.07661), and [Hiroshima, asymptotic annihilation operators](https://arxiv.org/abs/math-ph/0409055). Derive the elementary norm identity directly in the Fock example. The target is the inverse statement for a general $W$ with an **inequality**, without fixed commutators, particle spaces or a prescribed kernel.
* [34A](clock-proof.md) uses contraction plus mean calibration. [34F](ladder-proof.md) breaks inference from the scalar response alone. [34I](tones-proof.md) allows resonances to conceal links. These are direct controls. Literature scan included energy minimization at fixed fields, source Hamiltonians, pull-through formulas, positive generator representations, stochastic gradients, classical amplitudes and subsequent infrared work. Limited indexed sources and selected PDF passages. No priority claim.

## Comparison and failure tests

Require a statement for **two individual settings**, allowing a stronger hypothesis only if necessary. Identify the sharp domain for normalizable finite-action labels. Compare a known Fock source with its displaced-vacuum formula, the classical quadratic minimum, the repeated ladder with perfect static response, and a source whose force operators are too weak. Remove the positive-frequency or unique-vacuum condition and examine arbitrarily low-frequency error. Check whether one can infer the operator inequality from scalar work on every state, and whether demanding equality for every input simply recovers the original algebra on a subspace.

Use calibrated energy frequencies 1 and 2, and a real pulse spectrum on the positive line. Compare a cross term of the free smoothing evolution with a direct eigenbasis and the usual coherent answer. Hold out a complex phase and nonzero depth. Target $10^{-8}$ on converged finite computations. Refine frequency range and spacing separately. Use the previous repeated ladder at 0.5 to test the budget by a response or transition measurement, treating the previous proposed comparison as one experiment. For a new pulse test specify one observable and precision with explicit source uncertainty. Record which result could be independently tested and which is only consistency with a known field theory.

## Search ledger

~~~text
n7620  annihilation operator bound energy second quantization dGamma omega square root Fock estimate pull through Pauli Fierz Nelson coherent vectors ground states infrared
n7621  van Hove model static source linear coupling bosonic field coherent ground energy minimizer infrared condition complete square Dereziński
n7622  quantum field coherent states characterization mean energy equals classical energy field expectation variance positive frequency annihilation operator classical electromagnetic waves vacuum
n7623  minimum energy at fixed expectation field coherent states classical field quantum optics total energy variational characteristic coherent state electromagnetic Hamiltonian
n7624  Hilbert space quantum state fixed mean amplitude minimal energy coherent state unique vacuum bosonic field energy lower bound for specified expectation classical solution
n7625  energy decomposition derivations quantum dynamical semigroup symmetric Fock module annihilation map total energy number operator Hilbert space commutator rigidity coherent ground states
n7626  coherent state kernel reconstruction intertwining annihilation map semigroup second quantization exponential vector positive energy covariant strong operator sum coherent states
n7627  free field positive energy covariance coherent states uniqueness Wightman commutation relations Jost Schroer vacuum equality energy work extraction harmonic analysis
n7628  site:arxiv.org van Hove Hamiltonians linear quantum field diagonalization coherent states ground state infrared Derezinski linear external source theorem
n7629  site:arxiv.org bosonic Fock space annihilation operator energy identity integral annihilation squared dGamma directly Nelson model form bound pull through formula Reed Simon
n7630  site:arxiv.org minimum energy state given expectation value mean amplitude free oscillator field coherent states classical displacement energy lower bound expectation
n7631  site:arxiv.org positive frequency vacuum coherent states characterization energy minimization uniqueness molecular oscillator energy expectation "coherent states" classical field
n7632  site:arxiv.org annihilation operator "energy" "Fock space" representation coherent eigenvectors without CCR reconstruction operators Heisenberg group ground state positive energy
n7633  site:arxiv.org free boson van Hove model "infrared catastrophe" classical sources quantum fields limiting ground states external sources 2025
n7634  site:arxiv.org quantum stochastic calculus gradient Fock space exponential vectors adjoint annihilation number form dGamma derivation semigroup
n7635  site:arxiv.org coherent states general frame axiomatic uniqueness kernel annihilation eigenstates semigroup conditional positivity infinitely divisible Schoenberg quantum harmonic oscillator
n7636  site:arxiv.org bosonic Fock space gradient number operator energy norm identity creation annihilation distribution omega field energy estimate equality annihilation map dGamma
n7637  site:arxiv.org van Hove model algebraic Hamiltonian approach van Hove Miyatake coherent state ground infrared form factors
n7638  site:arxiv.org "annihilation map" Fock dGamma annihilation operator pull-through estimate photon field omega operator bounds norm squared
n7639  site:arxiv.org quantum field coherent states infinitely divisible states Araki Woods Fock factorization exponential kernel reconstruction additive energy covariance positive generator
n7640  site:arxiv.org "intrinsic characterization" Bose Fock space exponential vectors units product systems spatial Arveson CCR flow
n7641  site:arxiv.org quantum optics minimum energy at fixed classical field coherent states Klein Gordon fields uniqueness field energy coherent state prescribed expectation one point function
~~~
