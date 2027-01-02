# One-sided localization without an assumed order lattice

[Reader](clockwindow.md) · [Checks](clockwindow-check.md) · [Literature and protocol](clockwindow-protocol.md)

Keep [52R](spinread-proof.md). In the independent common command $s$ use $e^{is(S-2)}$, the scalar subtraction being supplied by the reference arm of the control. Let $\mu(E)=\mathrm{tr}(\rho\Pi\,\mathbf1_E(S))$. This is a positive subprobability since $S$ commutes with the relative projector. The measured bright probability is
$$P_+=\tfrac12+\tfrac13\int F(\lambda-2)d\mu(\lambda),\qquad F(v)=\mathbb E\cos(sv).$$
The common order is dimensionless. If an independently established rate is $\omega$ radians per second, the maximum duration of this command is $L/\omega$. The clock does not measure a path length.

With $s\in[0,L]$, full centered contrast and $F(v)\le0$ for $|v|\ge d>0$, [Logan's Problem A](clockwindow-protocol.md) gives $Ld\ge\pi$. At equality take $s=Lu$ with density $(\pi/2)\sin(\pi u)$ on $0\le u\le1$. Direct integration using the product of sine and cosine gives
$$F(dx)=\frac{\cos^2(\pi x/2)}{1-x^2},\qquad F(\pm d)=0.$$
The zeros at the endpoints are removable. Thus for $w=\mu((2-d,2+d))$,
$$w\ge\max(0,3(P_+-1/2)).$$
Mixtures of the exact target and other spins saturate the positive bound. Negative contributions outside the window make the bound conservative. The actual bit probability is never negative. The conventional pair gives $5/6$ since $S=2$ and the relative overlap averages to $2/3$. A classical fundamental wave still has zero average score by the relative test.

## Independent proof of the required lower bound

Suppose $Ld<\pi$. Symmetrize $t=sd/\pi$ on the circle of length two to a probability $\sigma$ supported in $[-r,r]$, $r<1$. Define $f(x)=\int\cos(\pi xt)\,d\sigma(t)$. Then $f(x)\le0$ for $|x|\ge1$. In particular every odd Fourier coefficient is nonpositive.

For the Fejér kernel $K_M(t)=|\sum_{j=0}^{M-1}e^{i\pi jt}|^2/M$ the odd-frequency sum is
$$\sum_{\substack{|k|<M\\ k\ {\rm odd}}}(1-|k|/M)f(k)=\tfrac12\int(K_M(t)-K_M(t+1))d\sigma(t).$$
The first term is nonnegative. The second kernel is uniformly $O(1/M)$ on the support since the shift stays away from zero modulo two. Every fixed odd coefficient must therefore vanish. Uniqueness of the Fourier coefficients of a finite measure gives invariance of $\sigma$ under translation by one. As the support misses a neighborhood of one, it now also misses a neighborhood of zero.

At each odd integer $|k|\ge3$ we also have $f'(k)=0$, since these are interior maxima. Hence the signed measure $t\,d\sigma(t)$ minus its translate by one has Fourier coefficients supported only at $\pm1$ by symmetry and differentiation. Such a measure has a trigonometric polynomial density. It vanishes near zero and so vanishes identically. Invariance of both $\sigma$ and $t\,d\sigma$ is impossible, since translation changes the representative $t\in[-1,1)$ by one in absolute difference almost everywhere. This proves necessity. The published theorem also addresses uniqueness.

## Limits

For any finite $L$, $0\le1-F(v)\le L^2v^2/2$. An arbitrarily small common twist can remove every atom at the target while making the probability difference arbitrarily small. A smooth narrow distribution can do the same. This refutes stable certification of a point mass without a prior gap. A finite commensurate grid of turns repeats exactly, and any finite menu recurs arbitrarily closely. A continuous uniform law gives a sinc response with positive sidelobes. None of these failures contradicts the sine law.
