# 39M · A constrained optical minimum and an enclosure between grid points

[Reader](afford.md) · [Screen](afford-protocol.md) · [Comparison and code](afford-check.md)

## 1. Why changing only the order is enough

Use [39L](ending-proof.md) in unit time and input power. Set $v=1$ on $[-1,0]$, $v=w$ on $[0,1]$, zero elsewhere. Require $\int_0^1 w=-1$ and $1+\|w\|_2^2\le B$. The action is
$$
A(v)=\langle v,Kv\rangle,\qquad
(Kv)(x)=-\frac1\pi\int_{-1}^1\log|x-t|\,v(t)\,dt .
$$
On the total-zero subspace this quadratic form is strictly positive away from zero by its Fourier representation. The integral operator is bounded and compact on the support interval since the squared logarithm is integrable.

Reversing the return in its window leaves the past and future self-energies in $A$ unchanged. The only change is the cross term $2\int_0^1 g(x)w(x)\,dx$, where $g$ is the potential of the positive past. On $x>0$,
$$
g'(x)=-\frac{1}{\pi}\log\frac{x+1}{x}<0 .
$$
Putting the more negative part nearer zero therefore strictly lowers $A$ for the proposed two levels. The exact difference is twice the level difference times the difference of the integrals of $g$ over the early and late quarters. This comparison survives any nonnegative, nonzero past of finite duration by the same derivative sign. A signed past can invalidate the ordering. Take $h=-1$ on ages $[0,1]$ and $h=2$ on ages $[4,5]$. The total area is still one. For $0<x<1$ the potential derivative times $\pi$ is at least $\log 2-2/4>0$. No general monotone ordering of the full optimum has been inferred.

## 2. Existence, uniqueness and a scalar search

Write $w=-1+z$, $\int z=0$. The ball is $\|z\|^2\le B-2$. For $B<2$ no completion exists. At $B=2$ the flat return is forced. For $B>2$ the weakly compact ball admits a minimizer by weak lower semicontinuity, and strict convexity on differences gives uniqueness. The unconstrained finite-energy problem has no minimizer for this positive past by [39L](ending-proof.md). Hence the ball is active. Energy is a bound on an integral, with no pointwise cap.

Let $P$ subtract the mean on $[0,1]$ and extend return variations by zero outside their support. On the mean-zero space define $H z=P((K\tilde z)|_{[0,1]})$ with $\tilde z$ the extension, and $g_0=P((Kv_{\rm flat})|_{[0,1]})$. Optimality of a differentiable convex function on the ball gives
$$
 (H+\lambda I)z=-g_0,\qquad \lambda>0,\qquad \|z\|^2=B-2.
$$
This is the standard quadratic optimization in a ball credited in the [screen](afford-protocol.md). The norm of $(H+\lambda I)^{-1}g_0$ decreases strictly to zero as $\lambda$ increases, by the spectral theorem. It must diverge as $\lambda\downarrow0$, since a bounded sequence would have a weak limit solving the impossible unconstrained stationarity equation. Thus a single positive multiplier suffices. On a finite grid the unconstrained optimum can exist inside the ball and $\lambda=0$ is then allowed.

## 3. A bound that also controls unresolved structure

Take **any** feasible step return $w$ and any $\lambda>0$. Let $E=1+\|w\|^2$, $F=(Kv)|_{[0,1]}$ and $r=P(F+\lambda w)$. For any other feasible return $w+\delta$,
$$
A(v+\tilde\delta)-A(v)\ \ge\
 2\langle r,\delta\rangle+\lambda\|\delta\|^2-\lambda(B-E)
\ \ge\ -\|r\|^2/\lambda-\lambda(B-E).
$$
This drops the nonnegative action of the difference and uses $\int\delta=0$ and $\|w+\delta\|^2\le B-1$. Complete the square for the last inequality.

Let $Q$ replace a function by its average on each return cell of maximum width $h$. The between-cell and within-cell parts are orthogonal. Since $w=Qw$,
$$
\|r\|^2=\|Qr\|^2+\|(1-Q)F\|^2
\le \|Qr\|^2+h^2 E/\pi^2.
$$
Indeed the mean-zero Poincaré bound on each interval follows by a cosine expansion. The full-line derivative of the log potential is the negative Hilbert transform of the zero-extended waveform in distributions. Its $L^2$ norm equals $\sqrt E$ by the unit-modulus Fourier multiplier away from zero. Restricting to the return cannot increase that norm. The finite cell averages therefore suffice for a rigorous lower bound. No smoothness is required of the unknown optimal waveform.

## 4. Recheckable enclosure at $B=9/4$

Use the [128 rational levels](afford-pulse.csv), each numerator divided by $10^9$, and $\lambda=113586775/10^9$. The sum and total energy are checked in rational arithmetic. The latter is about 2.249999500025. Neither the candidate nor the multiplier has to be exactly optimal for §3 to apply.

In [certify](afford.py) each integral of the kernel on two cells is the alternating corner sum of
$$
f(d)=d^2(\tfrac12\log |d|-\tfrac34)/\pi,\qquad f(0)=0.
$$
All absolute distances are exact decimal multiples of $1/128$ up to two. The decimal logarithm is correctly rounded to 55 significant digits. The value of $\pi$ used is checked to $10^{-48}$ by the alternating bounds on $16\arctan(1/5)-4\arctan(1/239)$, using 50 terms and the next term. With $|\log d|<5$ on the nonzero arguments and $d^2\le4$, every intermediate rounding error before scaling is below $10^{-50}$ in absolute value, and even allowing $10^{-45}$ total error from these operations and the denominator is sufficient. Truncation to units of $10^{-21}$ leaves less than $10^{-18}$ absolute error per corner.

Write $M$ for the sum of absolute cell amplitudes including the past cell, and $\epsilon=4\times10^{-18}$ for the cell matrix entry error. The total action error is at most $\epsilon M^2$. Since a return cell average divides by $h=1/128$, its error after removing the overall mean is at most $2\epsilon M/h$. Use the resulting maximum absolute cell residual to bound $\|Qr\|$ on the unit interval and use $9<\pi^2$ in §3. The remaining operations are rational until rounding the endpoints outwards to $10^{-9}$. The [resulting limits](afford-proof.csv) are
$$
\boxed{0.787323750\le A_{\min}(2.25)\le0.787458143}.
$$
The width is 0.000134393. This argument depends on the explicit feasible record and inequalities. It does not extrapolate a convergence rate from neighboring grids.
