# 34F · Can one omit the driven gap?

29 December 2026 UTC · [Starting source b543ab8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b543ab8f51cded5ce6716170d2e654a7f48ac547)

**Smallest question.** Let $H_0$ have energy levels $n=0,1,\ldots$ in one clock unit with a unique zero. Couple a calibrated complex force $z$ linearly through one raising operator $B$ and its adjoint, with $B$ connecting only $n$ to $n+1$. Assume a unique ground and $e(z)=-|z|^2$ on an open disk. Does this fix the entire family of ground overlaps without comparing excited levels of the driven operator? Study one-dimensional levels first. Allow hidden multiplicity at positive levels and look for a failure. Require a common form domain, and start with links bounded in norm by $C\sqrt{n+1}$.

## Literature before solving

* The inverse method is established. [Damanik, Pushnitski and Simon, The analytic theory of matrix orthogonal polynomials, §2.3.2, Prop. 2.14](https://arxiv.org/pdf/0711.2703#page=27) credit Aptekarev and Nikishin for the stripped Weyl matrix recursion and give the Schur complement proof. They use full matrix data and a spectral variable in the upper half plane. Here one measured energy curve fixes scalar data and changes both the spectral point and the links. Handle singular blocks and unbounded spectra directly. See also [later use, p. 11](https://arxiv.org/pdf/1702.05245#page=11).
* [Man’ko et al., f-Oscillators and Nonlinear Coherent States, Eqs. 80–85](https://arxiv.org/pdf/quant-ph/9612006#page=16) obtain product coefficients by imposing a lowering eigenvector. [Ladder operators for isospectral oscillators, §3](https://arxiv.org/pdf/quant-ph/9905100#page=10) illustrates the distinction between spectra and ladder choices. Neither condition on an eigenvector is to be assumed. The ordinary oscillator and its ground state are prior. The [energy bound in 34E](force-proof.md) does not settle the necessity of the gap.
* Indexed papers, selected preprints and public web results covering susceptibility, weighted shifts, isospectral oscillators, inverse methods, spectral pencils and later citations. Theorems about fixed spectra and those about the ground energy as controls vary have different inputs. Search access is incomplete. No priority claim.

## Checks fixed in advance

A positive result must recover normalized overlap including its phase up to gauge. A negative example must have exact quadratic response on a nonzero disk, obey the same time advance and produce an observable mismatch. A change of basis or an uncoupled spectator is insufficient. Test finite changes, the vacuum probability, and time evolution. Compare with the ordinary oscillator $F_{xy}=\exp(-|x-y|^2)$, and the continuous classical spring with the same minimum energy. A finite truncation need not meet the exact energy premise. Keep its errors separate.

Use elimination, independent direct diagonalization and a control with an incorrect link. For a successful construction check positive and negative real controls at radius 0.5 if inside the disk, hold out 0.3 and a quarter turn. Refine dimension, target $10^{-8}$ at convergence and check the exact energy and free mean. Designate one vacuum-return comparison at 0.5, or at half a certified radius if necessary. Report required precision and independent trials at .01 one-sided error using a bias allowance of at most one fourth the predicted difference. If no counterexample is found, quantify how much response data a high link requires. No claim about recovering an entire infinite curve by finite trials.

## Search ledger

~~~text
n7536  inverse problem driven quantum oscillator characterization by quadratic ground state energy Stark shift harmonic oscillator linear field coherent state uniqueness
n7537  operator pencil lowest eigenvalue quadratic affine perturbation eigenstate coherent vacuum exact ground state harmonic oscillator Jacobi matrix weights inverse problem
n7538  displaced oscillator coherent states deformed oscillator annihilation weighted shift ground state of linear force generalized ladder algebra energy shift exact
n7539  ground state energy determines Hamiltonian affine external field rigidity theorem Hohenberg Kohn harmonic oscillator susceptibility hidden degrees of freedom
n7540  Jacobi matrices inverse problem continued fraction prescribed ground eigenvalue tridiagonal coupling strength weighted shift quantum mechanical ladder
n7541  generalized Heisenberg algebra quantum harmonic coherent states force Hamiltonian exact response Stark energy quadratic deformation degeneracy Kohn theorem
n7542  quantum optics inverse nonlinear oscillator displacement spectrum ground Fock coherent displaced states uniqueness susceptibility reconstruction weighted shifts
n7543  Hamiltonian response linear drive exact quadratic energy rigidity coherent states Ward identity linear coupling commutator characterizes oscillator
n7544  "coherent states" "ground state energy" harmonic oscillator linear drive spectral rigidity theorem quadratic function ground energy response
n7545  "inverse problem" Jacobi matrices coupling constant perturbation expansion eigenvalue analytic tridiagonal pencil recovering off diagonal entries eigenvalues perturbation series
n7546  "coherent states" harmonic oscillator response "static" susceptibility exactly linear force no anharmonic terms Kohn theorem rigidity ground state sum rules
n7547  site:arxiv.org inverse spectral theory block Jacobi matrices Weyl function recursive coefficients Schur complement Damanik Simon
n7548  site:arxiv.org spectral rigidity displaced harmonic oscillator quadratic response deformed oscillator displacement commutation relation ground energy vacuum degeneracy
n7549  site:arxiv.org exact ground states coherent states forced oscillator generalized ladder operators nonlinear deformed oscillator f coherent states displacement operators
n7550  site:arxiv.org operator pencil including parabola numerical range ground states quantum support energy affine coherent state uniqueness
n7551  site:arxiv.org Jacobi operator ground state energy variational characterization continued fraction lowest eigenvalue derivative analytic perturbation weighted shift harmonic
n7552  site:arxiv.org "The analytic theory of matrix orthogonal polynomials" 2.14 m-function Jacobi coefficients Damanik Pushnitski Simon stripped
n7553  site:arxiv.org "coefficient stripping" matrix Jacobi matrices Weyl function Damanik Pushnitski Simon recursion 2024
n7554  site:arxiv.org orthogonal polynomial ladder oscillator nonlinear coherent states recurrence Man'ko f-oscillators eigenstates
n7555  site:arxiv.org displaced harmonic oscillator "ground state" linear coupling completing square exactly solvable oscillator coherent states quantum optics energy -g
n7556  site:arxiv.org weighted shift operator numerical radius Berezin coherent states extremal states oscillator annihilation equality Robertson inequality
n7557  site:arxiv.org Block Jacobi harmonic oscillator non-commutative displaced oscillator degeneracy quadratic exact ground inverse eigenvalue parameter model
~~~
