# 29A · From an oriented area to an energy calibration

[Physical question](loop.md) · [Prior work](loop-protocol.md) · [Simulation](loop.py)

A loop compares the results of pushing in different orders. A clock compares two orientations of the same wave. An energy meter is a third instrument. The question is what connects the three.

## What the phase means

Use calibrated real controls $u=(u_1,u_2)$, with $u\wedge v=u_1v_2-u_2v_1$. A bypass reference makes the loop phase observable. Two quadratures of its interference give a complex fringe. Subtract all calibrated arm phases. Write $\kappa$ for the local signed phase per unit control area. Work in a frame rotating with a clock of angular frequency $\omega>0$. One unit of laboratory time need not be one unit of phase.

**Stronger quantum premise.** Assume strongly continuous unitaries on a complex Hilbert space for the full control plane with the Weyl law

$$
D(u)D(v)=e^{-i\kappa u\wedge v/2}D(u+v),\qquad \kappa\ne0.
$$

Thus pushing in chronological order $u,v,-u,-v$ gives $D(-v)D(-u)D(v)D(u)=e^{i\kappa u\wedge v}I$. Swapping u and v conjugates the phase. The bypass is needed since an isolated global phase is invisible. A fringe is an expectation on the actual input. Even a unit-modulus fringe on a pure input fixes only how the product acts on that ray. No unverified inference from that datum to the full displayed law is made.

Choose any real invertible map M from controls to normalized wave components such that $\det M=\kappa$. Put $\alpha(u)=((Mu)_1+i(Mu)_2)/\sqrt2$. Let the clock act on controls by $C_t=M^{-1}R_{-\omega t}M$, where $R$ is the counterclockwise rotation. Assume $U(t)D(u)U(t)^\dagger=D(C_t u)$. The orientation relative to the commutator matters. The opposite sense gives an oscillator generator unbounded below in the convention $U(t)=\exp(-itK)$. If axes are reversed in calibration, reverse the measured signed area too.

## Established representation result and the spectator

In the regular finite-dimensional Weyl theorem, “finite-dimensional” refers to the real plane of controls. The Hilbert space is infinite-dimensional. [Dereziński, Theorem 4](loop-protocol.md) yields in suitable coordinates

$$
D(u)=\exp(\alpha a^\dagger-\bar\alpha a)\otimes I,\qquad
U(t)=e^{-i\omega t N}\otimes V(t),\qquad N=a^\dagger a.
$$

Indeed the first oscillator factor implements the rotation, so the residual unitary commutes with every Weyl operator and acts on the multiplicity space alone. The one-parameter group property and strong continuity pass to $V$. Hence the frequency generator is $\omega N\otimes I+I\otimes L$. A general spectator L can add arbitrary offsets, including a continuum, to its spectrum. For instance the direct sum of the scalar zero and multiplication by frequency on $L^2([0,\omega])$ has a ground eigenvector and a continuous part. Starting in the ground vector, pushes never populate the latter. Statements about the accessible oscillator transitions do not determine all other spectroscopic lines.

Assume a pure **clock ground state** exists and is prepared. Boundedness below forces $L$ to be bounded below. Ground vectors have the form $|0\rangle\otimes|\chi\rangle$ with $\chi$ a bottom eigenvector of L. The displaced span closes to oscillator space times that fixed vector. This follows either by coherent-state completeness or by differentiating the convergent series of the overlap with a putative orthogonal vector. Denote this subspace by $\mathcal P$. On it the normalized time eigenvectors have nondegenerate frequencies $\ell_0+\omega n$. For a single push the weights are the familiar coherent-state probabilities

$$
p_n=e^{-\mu}\frac{\mu^n}{n!},\qquad
\mu=|\alpha|^2=\tfrac12 u^{\mathsf T}M^{\mathsf T}M u .
$$

These follow by normal ordering the displacement on vacuum and applying the Born rule. The vacuum, Hilbert geometry and probability postulate are inputs. See also [Neeb and Russo, Theorems 4.2 and 4.4](loop-protocol.md). A mere stationary reference can be excited. For example a displaced number state has mean number increase $\mu$ but return probability $e^{-\mu}L_n(\mu)^2$ with Laguerre polynomial $L_n$. The four-push phase is unchanged.

## Conditional calibration theorem

Assume the vacuum-subtracted energy reading is nonnegative and **sharp on $\mathcal P$**. Its spectral projections must preserve $\mathcal P$ and commute there with time evolution. This is weaker than irreducibility of the whole apparatus and stronger than a stationary measurement. Nondegeneracy then makes each occupied clock eigenstate return a definite value $E_n$. We have not identified the energy with K. Suppose further that on a neighborhood of zero the mean open-push reading satisfies

$$
\bar E(u)=\tfrac12 u^{\mathsf T}G u,\quad G=G^{\mathsf T}>0.
$$

Rotational invariance in wave coordinates implies $M^{-\mathsf T}G M^{-1}=\epsilon I$. Indeed the mean is unchanged along each clock orbit, so the real symmetric form must commute with every rotation. A neighborhood of zero suffices by considering small circles. Thus

$$
\boxed{\epsilon=\sqrt{\det G}/|\kappa|},\qquad
\bar E=\epsilon\mu,\qquad a_*=\epsilon/\omega .
$$

Here $\epsilon$ is an energy and $a_*$ has units of action. This is the one-plane symplectic eigenvalue calculation, a case of [Williamson's theorem](loop-protocol.md). It can be made in classical mechanics too. The additional spectral conclusion follows from

$$
\sum_{n\ge0} E_n\mu^n/n!=\epsilon\mu e^\mu .
$$

Nonnegative coefficients and a finite mean at a positive intensity justify comparison of convergent power series near zero. Consequently $E_n=\epsilon n$ for every n, including the vacuum. The step follows from **mean calibration plus sharpness**. For a stationary positive operator valued measure the same argument fixes only the conditional means $\mathbb E[E\mid n]$. Alternatively, restricting a sharp meter to a subspace that its projections fail to preserve can give an unsharp measure there.

Under reparametrization $u=Bv$ the matrix becomes $B^{\mathsf T}GB$ and the phase slope $\kappa\det B$. The ratio is invariant under shears and reflections. The formula fails for rank loss. The common input scale of energy has not disappeared. Multiplying all energy readings by a positive scalar rescales the inferred action by that scalar without altering any loop or time measurement. Standard quantum mechanics identifies $\epsilon=\hbar\omega$ for a calibrated free oscillator. Our conditional theorem requires a separate consistency test of $a_*$ across clocks.

## Ways to give the wrong answer

**Classical phase carrier.** Use a continuous point $z=Mu$ after an open push from zero, rotating by $-\omega t$ between pushes. During each straight push transport a reference angle by $d\phi=(z_1\,dz_2-z_2\,dz_1)/2$ in rotating coordinates. A closed parallelogram gives $\det(M)u\wedge v$ by the shoelace formula for any starting point. The phase can modulate a classical interference signal. A classical harmonic energy $\epsilon |z|^2/2$ gives the same mean for all pushes and a continuous reading on each. This explicitly supplies a phase connection and a reference. It mimics the specified loop and energy means, with no claim to implement the full controlled quantum device. For the Hamiltonian motion with this clockwise rotation use symplectic form $(\epsilon/\omega) dz_1\wedge dz_2$ and the convention of [21](../TemporalPaths/action.md).

**A sharp meter on a larger space.** Take an unobserved two-state system with $V(t)=I$, prepared in the equal superposition of its basis vectors. Set $E=2\epsilon N\otimes|1\rangle\langle1|$. It commutes with time and is an honest spectral observable on the whole system. On $n>0$ it reports 0 or $2\epsilon n$ with equal probability. Every mean, clock observation and push-loop phase above survives. Even immediate repetition of the spectral measurement repeats its result. Its projections fail the preservation premise on $\mathcal P$. This counterexample concerns the identification of a meter with physical energy. An independent conservation law identifying the full Hamiltonian as the generator in measured units would exclude it and introduce a separate premise.

**Only finitely many calibration pulses.** At distinct positive intensities $\mu_i$ define $P(x)=x\prod_i(x-\mu_i)=\sum c_n x^n$. The stationary sharp readings $E_n/\epsilon=n+\delta n! c_n$ equal the original values beyond the degree of P. Choose nonzero $\delta$ small enough for positivity and strict increase. The change in mean in these units is $\delta e^{-\mu}P(\mu)$, exactly zero at every calibration. At the three [tested intensities](loop-finite.csv) $\delta=.01$ changes the first few levels to .994951, 2.044734, 2.828850 and 4.24. A finite set of matching means never establishes the whole law with unrestricted levels.

**One wrapped loop.** On a unit grid $\kappa$ and $\kappa+2\pi$ agree. Rescale M by $\sqrt{(\kappa+2\pi)/\kappa}$ and the spacing by the inverse squared factor for $\kappa>0$. This preserves G and $C_t$ and changes the inferred step. A half-area reverses the two fringes. Higher aliases remain possible on that enlarged rational grid. An independent range bound or a locally unwrapped scan is needed. Zero coupling or one available direction supplies no phase-area calibration.

## Numerical boundary

The commutator of truncated creation and annihilation matrices differs from identity by a top-level projector multiplied by the dimension. An exact finite matrix commutator cannot have nonzero trace. The [program](loop.py) multiplies exponentials of these matrices on low-lying inputs and separately integrates the classical transport. It does not replace the four operations with their Weyl product. A deliberate nonclosure leaves residual displacement w and vacuum visibility $\exp(-|w|^2/4)$, and different initial levels now differ. At six levels the unit-loop and open-energy checks give a largest error .0321. At 72 and 112 levels the largest discrepancy for all three [cutoff tests](loop-cutoff.csv) is below $8\times10^{-15}$. This checks selected states only. No operator-norm convergence of the Weyl law in finite dimension is inferred.
