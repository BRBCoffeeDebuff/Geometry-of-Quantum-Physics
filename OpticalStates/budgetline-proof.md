# 40A · Optimal local vacuum transition at small blank probability

[Reader](budgetline.md) · [Prior results](budgetline-protocol.md) · [Physical frequency](budgetline-cost.md) · [Test](budgetline-check.md)

## 1. A bound on every local operation

Take the [39Z](retune-proof.md) free chiral line and unit interval. The two inputs are the global vacuum $\Omega$ and a normalized single photon $\Psi$ created by a real current smearing proportional to $t^2(1-t)^2$. Keep all outgoing modes on the same line. Let $J(d)$ be the supremum of the probability of a yes flag **and** vacuum on the photon input, for instruments with blank yes probability at most $d$. Yes Kraus operators are bounded and in the interval Weyl algebra closed in the weak operator topology. Private ancillas start independently of the field. This compares to a complete-mode instrument which could attain 1 at $d=0$ by using the whole line.

Use $s=\log[t/(1-t)]$, $k$ its Fourier variable with the sign convention of 39Z, $x=2\pi k$, $q=e^{-x}$. The one-particle density of this photon with respect to signed $dx$ is
$$
w(x)=\frac{x^3(1+x^2/(4\pi^2))^2}{2\pi^2}
\frac{e^{-x}}{(1-e^{-x})^3},\quad
w(-x)=e^{-x} w(x),\quad \int_{\mathbb R}w=1 .
$$
This follows from $72 W(k)|H_k|^2\,dk$ in [39Z §3](retune-proof.md#3-retune-both-weights-with-no-change-in-photon). The value at zero uses continuity. All integrals without bounds below run over the real line. No negative physical energies are involved.

As in [39Y §2](alarms-proof.md#2-reduce-the-blank-cost-to-an-inverse-norm), take the coherent combination of yes Kraus operators along the vector of vacuum transition amplitudes. This gives a contraction $M$ in the same algebra, with $\|M\Omega\|^2\le d$ and $|\langle\Omega,M\Psi\rangle|^2$ equal to the joint probability. Conversely such a contraction can be completed with $\sqrt{1-M^\dagger M}$. Let $\phi$ be the one-particle component of $M^\dagger\Omega$ in the signed representation. Then
$$
\int|\phi|^2\le1,\qquad \int q|\phi|^2\le d .
$$

**Why the second weight holds.** A real local Weyl displacement $\exp(iJ(g))$ has one-particle vacuum component proportional to $i\sqrt{W(k)}G(k)$ times a real Gaussian factor. $G(-k)=\overline{G(k)}$. Taking the adjoint changes the sign of $i$. Hence on the one-particle components the adjoint operation is reflection with conjugation and the factor $\sqrt{W(k)/W(-k)}$, up to the fixed representation phase. Its squared norm after changing variables back is $\int q|\phi|^2$. This extends antilinearly to finite Weyl sums, including products by the Weyl relations. The unit ball of the generated algebra can be approximated strongly together with adjoints on vacuum by bounded Weyl sums, by strong-star Kaplansky density and norm approximation. Projection onto the one-particle sector preserves convergence. The weighted norm is lower semicontinuous by truncating its weight. This gives the inequality for $M$ and is a direct case of the [known modular identity](budgetline-protocol.md).

Cauchy–Schwarz for any $\lambda>0$ now gives the finite envelope
$$
\boxed{\displaystyle J(d)\le U(d,\lambda)=(1+\lambda d)\int\frac{w(x)}{1+\lambda q(x)}\,dx .}
$$
The vector relaxation saturates the bound when the filter $f=1/(1+\lambda q)$ has $\int qw f^2=d\int w f^2$. Its normalized vector is $f\sqrt w/\sqrt{\int wf^2}$. The ratio decreases continuously and strictly from 1 to 0 as $\lambda$ grows, since increasing $\lambda$ weights smaller $q$ preferentially and the asymptotics below apply. The minimized envelope is an upper bound for the actual physical problem. A vector satisfying two norm bounds need not come from a contraction with this action.

## 2. A sharp law for the whole interval

Let $c=1/(32\pi^6)$, $\ell=\log(1/d)$. Then
$$
\boxed{\displaystyle J(d)\sim\frac{d\,\ell^8}{256\pi^6},\qquad d\downarrow0 .}
$$
For the upper bound put $L=\log\lambda$. Since $w(x)\sim c x^7 e^{-x}$ at positive infinity,
$$
\int\frac{w(x)}{1+e^{L-x}}\,dx
\sim (c/8)e^{-L}L^8 .
$$
Indeed, multiply by $e^L$ and look on $0<x<L$. The factor $e^x w(x)$ grows as $c x^7$ and the residual factor tends to one at every fixed $x/L\in(0,1)$. The upper tail contributes $O(L^7)$ and the negative half $O(1)$. Choose $L=\ell+\log\ell$ in the bound. Then $1+\lambda d=1+\ell$, giving the stated upper coefficient. The eighth power comes from integrating a seventh power in this **particular spectrum**.

For the lower bound fix $0<a<1$ and put
$$
f_a(y)=(1+e^{-ay})^{-1/a},\qquad f(x)=f_a(x-L).
$$
Use the waveform with stretched transform $H_k f(2\pi k)$. The [frequency proof](budgetline-cost.md) verifies locality, finite derivative energy and the price of this choice. Before balancing let
$$
I=\int w f,\qquad A_0=\int w f^2,\qquad B_0=\int q w f^2.
$$
The limits, also valid algebraically at $a=1$, are
$$
I\sim(c/8)L^8 e^{-L},\qquad
A_0\sim c C_a L^7 e^{-L},\qquad
B_0\sim(c/8)L^8 e^{-2L},\qquad
C_a=\int e^{-y} f_a(y)^2\,dy=\frac1a B(1/a,1/a).
$$
For $I$ and $B_0$ use the previous split and $e^{-y} f_a(y)\to1$ as $y\to-\infty$, bounded by one. The negative part uses integrability of $e^x w(x)$ there. For $A_0$ center at $x=L+y$. After dividing by $cL^7 e^{-L}$ the integrand is bounded for $L\ge1$ by a constant times $(1+|y|^7)e^{-y} f_a(y)^2$ since $e^x w(x)\le C(1+|x|^7)$. The beta integral follows by $u=e^{-ay}$.

## 3. Turn the filter into an allowed yes operator

Choose $L$ so $B_0/A_0=d$ by continuity and the same strict monotonicity as for $a=1$ (the logarithmic derivative with respect to $L$ is more negative at larger $q$). Thus $d\sim L e^{-L}/(8 C_a)$ and $L/\ell\to1$.

Let $g(x)=f(-x)$ and $S=\int w f g$. The balanced pair is $P=f-zg$, $Q=g-zf$ multiplied by $H_k$, with
$$
z=\frac{2S}{A_0+B_0+\sqrt{(A_0+B_0)^2-4S^2}}.
$$
Write $A=\int wP^2$, $B=\int wQ^2$. As in [39Z](retune-proof.md), $A=(1-z^2)(A_0-zS)$, $B=(1-z^2)(B_0-zS)$. Thus $\rho=B/A\le d$ exactly. Also $S\le e^{-2L}$ by $f(x)\le e^{x-L}$. Consequently $z=O_a(e^{-L}L^{-7})$, $A\sim A_0$, $B\sim B_0$, $\rho\sim d$ and $\int wP\sim I$ (use $\int wg\le e^{-L}$). The normalized squared overlap with the raising direction is $u=(\int wP)^2/A$.

On this balanced local oscillator perform the bounded operation $|0\rangle\langle1|$ with its complementary no branch. The blank probability is $\rho(1-\rho)\le d$. The exact joint rate from the two-mode expansion in 39Z is
$$
(1-\rho)^3 u\sim I^2/A_0\sim (c/8)d\,L^8 .
$$
This matches the all-instrument envelope. The residual joint probability of yes with nonvacuum is $O(d)$ by the same expansion. Hence $F\to1$, though the actual success probability goes to zero. The asymptotic equivalence does not make either error exactly zero. For example at $d=10^{-4}$ the leading expression is only 0.02104. The finite envelope is about 0.21475. The two numbers are too different to substitute one for the other in a test.
