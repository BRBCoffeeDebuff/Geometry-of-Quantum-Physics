# 40E · Sharp weak limit for a simultaneous linear measurement

[Reader](paircost.md) · [Screen](paircost-protocol.md) · [Verification](paircost-check.md)

## 1. A reduction valid for every apparatus in the class

Use the source, units, independent apparatus, local weights, controlled displacement and energy conventions of [40D §1](faint-proof.md#1-two-different-limits-on-the-same-interaction). Denote by $e$ the normalized incident one-particle vector. Write $W(a)=D_-a$ for the field label of a real time weight and extend by complex linearity, $W(a+i b)=W(a)+iW(b)$. Conjugation here is on the **weights**. In general $W(a+i b)$ and $W(a-i b)$ have different norms. The field inner product is linear in the second argument.

For real $a,b\in H^1_0(0,1)$ put
$$
N(a,b)=\|[a'\ \ b']\|_*,
\quad Q(a,b)=\|W(a)+iW(b)\|^2,
\quad L(a,b)=\langle e,W(a)-iW(b)\rangle .
$$
Here the nuclear norm is the sum of the two singular values of a real map from $\mathbb R^2$ to $L^2$. Its square is $\|a'\|^2+\|b'\|^2+2\sqrt{\|a'\|^2\|b'\|^2-\langle a',b'\rangle^2}$. It is dimensionless in the chosen window units. It is unrelated to the tunable intermediary action in Note 12. Define
$$
B(\delta)=\max_{N\le1,\ Q\le\delta}|L|^2 .
$$
The maximum exists by weak compactness of the derivative ball, convexity and weak closure of both constraints and continuity of the linear functionals. The following applies to either the mean or the per-setting energy limit, with $E>0$ and $0\le d\le1$,
$$
\boxed{\displaystyle J_{\rm each}(d,E)\le J_{\rm av}(d,E)\le E B(d/E),\qquad
\lim_{E\downarrow0}\frac{J_{\rm each}(\delta E,E)}{E}
=\lim_{E\downarrow0}\frac{J_{\rm av}(\delta E,E)}{E}=B(\delta).}
$$
The limits hold for fixed finite $\delta$. The result through §2 only needs a normalized photon on this line. The parity simplification and numerical values below use the cubic pulse.

**Exact upper bound.** As in 40D, compress the yes records into a single row $M$ along their transition amplitudes. It has the form
$$
M=\int c(p)D(-iW(h_p))\,dp,\qquad
|c(p)|\le\|\psi(p)\|\|\chi(p)\| .
$$
The row satisfies $|\langle\Omega,M\Psi\rangle|^2=J$, $\|M\Omega\|^2\le d$. The squared norms of the input vector $\psi$ and output vector $\chi$ integrate to one and at most one. The real weight $h_p$ is the combination at momentum $p$, and $\int\|\psi(p)\|^2\|h_p'\|^2dp\le E$. This includes mixed equipment via purification and any known probe phase in $c$. Define
$$
a+i b=E^{-1/2}\int c(p)e^{-\|W(h_p)\|^2/2}h_p\,dp .
$$
A single real column pair $h_p'(\Re c,\Im c)$ has nuclear norm $\|h_p'\|\,|c|$. Thus the triangle inequality and Cauchy–Schwarz give $N\le1$ and existence of the integral in the derivative norm. The one-particle parts of $M\Omega$ and $M^\dagger\Omega$ are exactly $-i\sqrt E\,W(a+i b)$ and $i\sqrt E\,W(a-i b)$. Consequently $Q\le d/E$ and $J=E|L|^2$. There was no expansion in small momentum, which would fail to control a rare strong kick.

At $\delta=0$ a compact complex weight with zero image under $W$ must vanish. The one-particle representation retains one Fourier half-line with multiplier of magnitude proportional to $\sqrt{|\omega|}$. The compact weight has entire Fourier transform. Vanishing on that half-line forces it to vanish everywhere. This agrees with local vacuum separation. At zero energy $J=0$ separately.

## 2. Realize the bound with two probes

Take any feasible pair for $\delta>0$. Multiplying $a+i b$ by a constant phase preserves all three quantities and rotates its two columns. Choose the phase to make $a',b'$ orthogonal. Write $r=\|a'\|$, $s=\|b'\|$, $c_0=r+s\le1$, and $a=rA,\ b=sB_0$ with unit derivative norms on the active columns. Zero columns are omitted, and the all-zero case needs no drive. Put $R=r/c_0$ and $S=s/c_0$.

Take independent conserved momenta $y_j=\epsilon_j(1-\eta x_j)$ with fair signs, $0<\eta<1$ and density $30x^2(1-x)^2$ on $0<x<1$ for each $x_j$. Use the positive square root of this distribution as the joint wave function in momentum coordinates, including the change-of-variable Jacobian. In the selected bra multiply that wave function by $\sqrt R\,\epsilon_1+i\sqrt S\,\epsilon_2$. This multiplier has modulus one and mean zero. Both wave functions have finite derivative norm for every finite band width. Take the actual field weight
$$
h_y=\sqrt E\,c_0(\sqrt R\,y_1 A+\sqrt S\,y_2 B_0).
$$
Orthogonality gives $\|h_y'\|^2\le E$ at every setting. The monomial linear in $h_y$ after selection is $\sqrt E(1-\eta/2)(a+i b)$. Even orders cancel by simultaneous reversal of both momenta. Indeed $\|W(h_y)\|^2\le E/\pi$ and on vacuum the coherent-state series has uniformly bounded norm tail $O(E^{3/2})$ from level three onward. Expanding the real Gaussian multiplier at level one gives the same error. The adjoint expansion is obtained by conjugating the row and reversing the displacements. Hence
$$
d_{\rm act}/E=(1-\eta/2)^2 Q+O(E),\qquad
J/E=(1-\eta/2)^2 |L|^2+O(E).
$$
At each fixed $\eta>0$ the slack suffices for all small $E$. Take the lower limit first and then send $\eta$ to zero. This proves the claimed limit with ordinary continuous momenta. The construction prices only the line disturbance. Narrow momentum bands can require large position variance. No uniform bound on the probe resources is asserted.

## 3. An oriented boundary

By the [real current normalization](windows-proof.md#2-one-real-shape-in-each-gate),
$$
Q=V(a)+V(b)-2\mathcal A,\qquad
\mathcal A=\int_0^1 a b'\,dt,\qquad V(a)=\|W(a)\|^2 .
$$
The area $\mathcal A$ is signed, with multiplicity for self-crossing curves. Extend both histories by zero outside the gate. Let $u,v$ be their harmonic extensions to $(t,y)$ with $y>0$. The [minimum energy identity](windows-proof.md#2-one-real-shape-in-each-gate) gives $V(a)+V(b)=\int (|\nabla u|^2+|\nabla v|^2)$. Stokes' theorem gives $\int(u_t v_y-u_y v_t)=\int a b'$. Use smooth compact weights first, closing by a large semicircle where the Poisson extensions decay, then derivative-norm approximation. Consequently
$$
\boxed{\displaystyle Q=\int_{y>0}\left[(u_t-v_y)^2+(u_y+v_t)^2\right]\,dt\,dy .}
$$
In fact the same boundary area holds for every smooth decaying filling with this trace, so the harmonic filling also minimizes the displayed integral. This is a standard conformal energy identity. Vanishing would require a holomorphic filling and is excluded by §1 except at zero. Changing the orientation flips the sign of the area. A loop constrained to the unit circle would give an integer degree in an appropriately normalized area. This loop starts at zero, and its area scales continuously with the square of the weights.

**A simpler impossibility result.** With only one real weight, or any set of mutually commuting field quadratures, the area vanishes and $|L|^2\le Q$. More generally, if each selected Kraus operator $K_j$ is normal, then
$$
J=\sum_j|\langle K_j^\dagger\Omega,\Psi\rangle|^2
\le\sum_j\|K_j^\dagger\Omega\|^2
=\sum_j\|K_j\Omega\|^2=d_{\rm act}.
$$
Every row in a commutative algebra is normal. This statement holds at **all** drive strengths, independently of the energy or interval limit. A channel unital after summing over all outcomes need not have this property on the selected branch. Commuting probe momenta are compatible with noncommuting field quadratures.

## 4. Why the two weights have opposite parity

For the cubic photon take $e=W(g)$ with $g(t)=\sqrt{288\pi}\,t^2(1-t)^2/2$ on the interval, as in [39W](twoaxis-proof.md). Rotate the pair so $L$ is real and nonnegative. The involution $(a(t),b(t))\mapsto(a(1-t),-b(1-t))$ preserves both costs and conjugates $L$ since reflection preserves the covariance, reverses the area form and fixes $g$. Average with that involution. Convexity preserves feasibility with the same $L$. Thus $a$ can be even and $b$ odd around the midpoint.

Write $x=a'$ odd, $z=b'$ even, both with zero integral. Then $N=\|x\|+\|z\|$. Write $H x(t)=\int_0^t x$ and let $K$ have kernel $-\log|t-s|/\pi$. The [logarithmic form](effort-bounds.md#2-enclosing-the-optimum-at-a-prescribed-energy) gives
$$
L=\langle Kg',x\rangle+\langle g,z\rangle,\qquad
Q=\langle x,Kx\rangle+\langle z,Kz\rangle-2\langle Hx,z\rangle .
$$
The maximum is now a real linear functional under two convex constraints. The [separate bound](paircost-check.md) checks a finite polynomial pair against **all** weights in these spaces. The count of two concerns independent field shapes sufficient in the weak limit. It does not reduce the time history to two scalar parameters or prove that an optimum at nonzero energy has only two inputs.
