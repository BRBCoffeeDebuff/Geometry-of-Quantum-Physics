# 34J · A covariant lowering map and two saturated preparations

[Reader explanation and proposed measurement](budget.md) · [Precedents](budget-protocol.md) · [Reproduction](budget.py)

## 1. Statement and the cost of the assumptions

Take a complex Hilbert space $\mathcal H$ of source states with nonnegative free generator $H$ and a single vacuum ray $\Omega$. Let $K$ be a complex signal space with nonnegative generator $A$ of trivial kernel. Frequencies need not be eigenvalues. Inner products are linear in their second argument. A fixed unit of action divides physical energies, so $H,A$ have units of angular frequency. Let $W:\operatorname{Dom}\sqrt H\to K\otimes\mathcal H$ be linear and assume
$$
\|Wv\|^2\le\|\sqrt H v\|^2,\qquad
W e^{-itH}v=(e^{-itA}\otimes e^{-itH})Wv . \tag{1}
$$
The first condition is an operator inequality on **all** states. The second says the frequency taken out and the remaining frequency add to the initial one. In a discrete basis $Wv=(\sqrt{\omega_j}B_j^\dagger v)_j$, (1) requires that each component lower energy by $\omega_j$ and $\sum_j\omega_j\|B_j^\dagger v\|^2\le\langle H\rangle_v$. No independence of the lowering links is specified.

For a classical control $a\in K$ with units of the square root of angular frequency, use the form
$$
h_a(v)=\|\sqrt H v\|^2 - 2\operatorname{Re}\langle a\otimes v,Wv\rangle . \tag{2}
$$
This is an affine drive. The perturbation has infinitesimal relative form bound by (1) and Young's inequality. The real scalar expectation defines a closed lower-bounded Hermitian form by polarization. Write $x=A^{-1/2}a$ when it exists in $K$ and use $y=A^{-1/2}b$ similarly. Then $\sqrt A x=a$, $\sqrt A y=b$.

**Claim.** If normalized vectors $\psi_a,\psi_b$ attain $h_a=-\|a\|^2$ and $h_b=-\|b\|^2$ at these two controls of finite action, the minimizing rays are unique. In the gauge positive against $\Omega$,
$$
\boxed{\displaystyle
\langle\psi_a,e^{-uH}\psi_b\rangle
=\exp[-(\|x\|^2+\|y\|^2)/2+\langle x,e^{-uA}y\rangle],\qquad u\ge0 .
} \tag{3}
$$
In particular the match probability at $u=0$ is $\exp(-\|x-y\|^2)$. We assume neither a neighborhood of saturating controls nor a known excitation gap. For these conclusions one can also take as input any states saturating the minimum. The details of how to prepare them are additional physics.

## 2. Proof in three operations

**Complete a square.** For any $v$,
$$
h_a(v)+\|a\|^2\|v\|^2
=\underbrace{\|\sqrt H v\|^2-\|Wv\|^2}_{L(v,v)}
+\|Wv-a\otimes v\|^2 . \tag{4}
$$
The form $L$ is positive. For a saturating vector both terms vanish, so $W\psi_a=a\otimes\psi_a$, its free mean is $\|a\|^2$, and $L(\psi_a,w)=0$ for all form-domain $w$ by Cauchy–Schwarz. This last, **off-diagonal** identity uses the operator bound. A nonnegative number measured only at the two preparations would not suffice.

**Smooth by the free clock.** The bounded operator $W(1+H)^{-1/2}$ intertwines the two unitary groups by (1). By spectral calculus it intertwines their positive contraction semigroups as well. Consequently $We^{-uH}=(e^{-uA}\otimes e^{-uH})W$ on the form domain. Put $M(u)=\langle\psi_a,e^{-uH}\psi_b\rangle$. For $u>0$,
$$
\begin{aligned}
-M'(u)
&=\langle\sqrt H\psi_a,\sqrt H e^{-uH}\psi_b\rangle\\
&=\langle W\psi_a,W e^{-uH}\psi_b\rangle\\
&=\langle a,e^{-uA}b\rangle M(u).
\end{aligned}
$$
The integrand has absolute integral bounded by $\|x\|\|y\|$, using Cauchy–Schwarz on $e^{-uA/2}a,e^{-uA/2}b$ and the spectral theorem. The solution continuous to zero is
$$
M(u)=M(0)\exp\{-\langle x,(1-e^{-uA})y\rangle\}. \tag{5}
$$
No division by the possibly unknown $M(0)$ was needed.

**Use the vacuum as the far boundary.** As $u\to\infty$, $e^{-uH}$ tends strongly to $|\Omega\rangle\langle\Omega|$, and $e^{-uA}$ to zero. First take identical preparations in (5). Their vacuum probabilities must be $e^{-\|x\|^2}$ and $e^{-\|y\|^2}$. Thus the positive gauge exists. Taking the cross limit now fixes $M(0)$ and gives (3). Two choices at the same finite-action setting have unit overlap, proving uniqueness.

For a single saturator with $a\notin\operatorname{Dom} A^{-1/2}$, the diagonal ODE still holds on each compact interval. Its integral diverges as $u\to\infty$, by monotone convergence. Any such state must have **zero** vacuum overlap. This does not settle whether it exists in a different sector. In the ordinary vacuum representation the regularity thresholds are familiar from [the van Hove Hamiltonian](budget-protocol.md). Finite free energy alone does not imply normality in that representation.

## 3. How much oscillator physics did we put in?

For ordinary symmetric Fock space $\mathcal F_s(K)$ and $H=d\Gamma(A)$, take the map from the $n$-particle sector to $K\otimes\mathcal H_{n-1}$ given by $\sqrt n(\sqrt A\otimes I)$ on the symmetric tensor, with the first coordinate singled out. Send vacuum to zero. Symmetry gives $\|Wv_n\|^2=n\langle v_n,A_1v_n\rangle=\langle v_n,\sum_{i=1}^n A_i v_n\rangle$. Different output sectors are orthogonal, yielding equality in (1). The shift rule follows by adding generators. The normalized exponential vector with components $e^{-\|x\|^2/2} x^{\otimes n}/\sqrt{n!}$ saturates (4). This is the standard answer, also obtained by displacement. A pair of classical complex fields with cost $\|b\|^2-2\operatorname{Re}\langle a,b\rangle$ has the same minimum at $b=a$, with no quantum projection statistic.

Conversely if all $x$ in a ball in $\operatorname{Dom}\sqrt A$ saturate with $a=\sqrt A x$, the Gram matrix (3) at depth zero identifies their closed span with ordinary Fock space. Indeed coherent vectors for a dense linear space in any ball are total by power-series differentiation along finitely many directions and polarization of symmetric powers. Covariance and uniqueness identify the clock there with second quantization for an invariant ball. $W$ agrees on the generating states with the weighted annihilation map under that identification. This conclusion on prepared vectors does not prescribe arbitrary hidden sectors. At just two settings (3) gives an overlap and a spectral matrix element. It does not determine a whole algebra. Exact attainment on a rich family is a strong physical premise.

**Counterexamples and controls.**

* The [34F chain](ladder-proof.md) has $h_z(v)\ge-|z|^2\|v\|^2$ for **all** classical $z$ and vectors $v$, with equality available at every $z$. A scalar force bound controls $|\langle v,Wv\rangle|^2$ at unit norm. It misses the orthogonal fluctuations. At force .5 the budget defect is $-.030278$ and the residual in (4) is $+.030278$. Even the basis vector $c$ at level 2 has $\|B^\dagger c\|^2=3>2$. In contrast $W=.8\,a_{\rm osc}$ with the ordinary $H=N$ obeys (1) but achieves only $-.64|z|^2$. See [controls](budget-controls.csv). Thus neither ordinary work positivity nor (1) alone entails the conclusion.
* If the clock is misassigned, $H=2N$, $W=\sqrt2 a_{\rm osc}$ and nominal label frequency 1 still give the budget and ideal minima. The actual squared input distance in the exponent is half the nominal one. With a degenerate free vacuum, an uncoupled zero-energy two-level factor allows arbitrary internal vectors multiplying the overlap. A strictly zero frequency in $A$ is invisible in $a=\sqrt A x$ and must be factored out before inferring distances.
* [Soft modes](budget-soft.csv) show the absence of an absolute error guarantee uniform down to zero. Take $H=\omega N$, $W=\sqrt\omega a_{\rm osc}$, $a=\sqrt\omega$. The unswitched vacuum misses the optimum by $\omega$ while its vacuum report differs from the saturated state's by $1-e^{-1}$. This is a near-minimizer. For an exact ground of a weaker drive take $W=0$ instead. It obeys (1) and misses the specified cost by the same amount. If $A$ and the source include a fixed sequence $\omega_j\downarrow0$, test a single mode in that sequence. A gapless system does not justify extrapolating the [34H error bound](counts.md) without further frequency information.

## 4. Bring the answer back to the boundary

Take the signed, power-normalized real field $v(t)$, calibrated action unit $J_*$ and $\widehat v(\xi)=\int v(t)e^{-i\xi t}dt$. In $K=L^2(\mathbb R_+,d\omega)$ put
$$
A=\omega,\qquad a(\omega)=\widehat v(-\omega)/\sqrt{\pi J_*},\qquad
x(\omega)=a(\omega)/\sqrt\omega.
$$
The label differs from the causal half-integral convention by a fixed unit phase on the chosen half-axis, which cancels in every inner product. Parseval gives $\|a\|^2=\int |v|^2dt/J_*$. By the [harmonic boundary identity](../ActionScale/boundary-proof.md), $\|x-y\|^2$ equals the minimum Dirichlet energy of the primitive of the difference divided by $J_*$. The sheet is reconstructed from time data. Its depth has units of time. For the complex phase we also need the chosen positive-frequency orientation. Reversing that convention conjugates the kernel. A scalar distance alone does not encode an oriented cyclic phase.

Choose units with $J_*=1$ and pulse width one. The worked pulse and its spectrum are
$$
v(t)=\frac2{\sqrt\pi}\frac{1-t^2}{(1+t^2)^2},
\qquad a(\omega)=2\omega e^{-\omega},\qquad x(\omega)=2\sqrt\omega e^{-\omega}.
$$
The inverse transform follows from $\int_0^\infty\omega e^{-(1+it)\omega}d\omega=(1+it)^{-2}$. Its primitive is $2t/[\sqrt\pi(1+t^2)]$ and its harmonic extension replaces $1+t^2$ by $(1+u)^2+t^2$. Both $\|a\|^2$ and $\|x\|^2$ equal one. Advancing by $t$ multiplies labels by $e^{-i\omega t}$. Then
$$
\langle a,e^{-uA}e^{-itA}a\rangle=\frac8{(2+u+it)^3},\qquad
M(u)=\exp\left[-1+\frac4{(2+u+it)^2}\right].
$$
For $t=1,u=0$ the complex exponent is $-.52-.64i$. Thus the real field correlation 0.128, action distance squared 1.04 and match probability 0.353455 are distinct. The action depends on the entire field history at a fixed boundary. No speed or path law for propagation has been inferred.

## 5. Reproduction and error separation

[Time integration](budget-data.csv) checks zero signed area, unit energy and the real cross correlation by independent quadrature. [Frequency integration](budget-band.csv) refines the upper cutoff and midpoint spacing separately. [Depth integration](budget-depth.csv) starts the ODE from $M(U)=e^{-1}$ at finite $U$ and evolves back with DOP853 at relative and absolute tolerances $2\cdot10^{-12},2\cdot10^{-14}$. The finite boundary condition causes a separate error visible as $U$ grows. The final frequency and depth checks agree with the formula within $10^{-8}$. A [two-mode eigensolver](budget-modes.csv) on the 1 to 2 resonance independently checks the cross derivative, the $W$ identity and complex overlaps at other inputs. Numerical grids contribute no physical trials.

For the [one test](budget-test.csv), Hoeffding gives two-sided error at most $2\exp[-2n(.020-.005)^2]$. See [instrument conditions](budget.md). It tests the source, input and projection together. The projection remains a quantum readout assumption. No observation in this study supports a departure from quantum mechanics.
