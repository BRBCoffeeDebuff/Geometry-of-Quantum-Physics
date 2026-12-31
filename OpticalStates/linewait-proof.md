# 41J · A finite-delay obstruction and its asymptotic order on the open line

[Reader](linewait.md) · [Prior work](linewait-protocol.md) · [Checks](linewait-check.md)

## Precise question

Take the optimal [41A](onepole-proof.md) full transfer with center zero and width $\tau>0$. The positive particle and positive vacancy frequencies $l,r$ have joint amplitude $2\tau e^{-\tau(l+r)}$ in perpendicular channel directions $a,b$. A stationary lossless network $V(\omega)$ of span at most $D$ as defined in [41I](halftime-proof.md) changes the directions to $V(l)a$ and $V(-r)b$. Negative frequencies are occupied, so a vacancy uses the conjugate amplitude. The network preserves the filled reference, total excess energy and number of fermion replacements.

Test the exact normalized state consisting of one density quantum in stream 1 with amplitude
$$
 g_t(k)=2\tau\sqrt{k}\,e^{-\tau k}e^{itk},\qquad k>0,
$$
and everything else in the reference. Its norm is one by integration. Its fermionic kernel is $g_t(l+r)/\sqrt{l+r}$ by [41B §2](wavecount-proof.md). The probability is a product
$$
 P_t=\left|\int_0^\infty w(x)e^{-itx}V_{1a}(x)\,dx\right|^2
     \left|\int_0^\infty w(x)e^{-itx}\overline{V_{1b}(-x)}\,dx\right|^2,\qquad
 w(x)=2\tau e^{-2\tau x}.
$$
Here $V_{ia}$ means the $i$ component of $Va$. Both the smearing time and the delay span have units of time. No spectral chart index is a physical energy. Let $P^*(D)$ be the supremum over the networks and target arrival times. Then $P^*(D)<1$ at every finite $D$ and
$$
 1-P^*(D)=\Theta(\tau/D)\qquad (D/\tau\to\infty).
$$
The same order holds if success is broadened to the entire neutral single-wave subspace. We do not assert an optimal leading constant.

## 1. A quarter turn cannot be made at zero spacing

Define channel distributions $A_i=\int w(x)|V_{ia}(x)|^2 dx$ and $B_i=\int w(x)|V_{ib}(-x)|^2 dx$. The energies are independent in the input. All equal-channel pairs together have probability $\sum_i A_i B_i$. A different-channel pair has nonzero net charges in two streams, orthogonal to any state of neutral density waves on the reference. The equal-channel pairs need not all be one wave.

At $\pm x$ the angle argument of 41I gives
$$
 \tfrac12\big(|V_{ia}(x)|^2+|V_{ib}(-x)|^2\big)
 \le \tfrac12[1+\sin(\min(xD,\pi/2))].
$$
Set $\alpha=2\tau/D$ for $D>0$. Integration on the two sides of $xD=\pi/2$ yields
$$
 \tfrac12(A_i+B_i)\le \eta(D)
 =\tfrac12\left[1+\frac{\alpha+e^{-\pi\alpha/2}}{1+\alpha^2}\right]<1 .
$$
For $D=0$ take $\eta=1/2$. By Cauchy–Schwarz and the arithmetic-geometric mean,
$$
 P_t\le A_1 B_1\le\eta^2,\quad
 P_{\rm neutral\,one}\le\sum_i A_i B_i\le
 \sum_i[(A_i+B_i)/2]^2\le\eta^2+(1-\eta)^2 .
$$
The last step packs a probability vector into entries at most $\eta\ge1/2$. Both upper bounds have deficit $(\pi-2)\tau/D+O((\tau/D)^2)$ for large span. The requirement of quiet unobserved modes matters. These bounds do not apply to an arbitrary marginal count.

## 2. A simple attempt and its failure

For the two paths of 41I, at center time $D/2$ both brackets in the projection reduce to the weighted average of $\cos(xD/2-\pi/4)$. Writing $y=D/(4\tau)$ gives
$$
 P_{D/2}=\left[\frac{1+y}{\sqrt2(1+y^2)}\right]^4.
$$
It peaks at $y=\sqrt2-1$ with probability about .53079. Increasing that particular delay indefinitely sends this centered overlap to zero. This comparison keeps the two-path rotation and arrival rule fixed. It is not an optimum over all two-path networks.

## 3. A constructive upper bound on the error

Identify $a,b$ with the first two input streams. Work on an auxiliary angle $\theta=\delta\omega$. With normalized circle measure let $J_n$ be proportional to $|\sum_{j=0}^{n-1}e^{ij\theta}|^4$ with integral one. Its degree is $m=2(n-1)$. Convolve the periodic indicator of $(0,\pi)$ with $J_n$ to get $F$. Then $0<F<1$, $F(-\theta)=1-F(\theta)$ and $F$ is a real trigonometric polynomial of degree at most $m$.

A lossless row needs squared norm one. By [Fejér–Riesz factorization](https://arxiv.org/pdf/1011.3777#page=1) there is a polynomial of degree at most $2m$ with boundary squared modulus $2F(1-F)$. Multiply it by $e^{-im\theta}$ to obtain $q$, with exponents in $[-m,m]$. Put
$$
 A=F+i\Re q,\qquad B=1-F+i\Im q,\qquad
 V(\omega)=e^{im\theta}
 \begin{pmatrix}A&B\\ -\bar B&\bar A\end{pmatrix}.
$$
The row norm squared is $F^2+(1-F)^2+2F(1-F)=1$. The common factor makes all delays nonnegative with span at most $2m\delta$. This gives a passive causal channel on all real frequencies.

It can be built from delay projectors and constant frames. For any unitary matrix polynomial $V(z)=\sum_{j=0}^d V_j z^j$ let $P$ project on the range of $V_d$. Then $P V_0=0$ since $V_d^\dagger V_0=0$ by unitarity. Multiplication on the left by $I-P+z^{-1}P$ removes the highest term without introducing a negative one. Iterate and reverse, using a delay on the range of each projector.

At $t=m\delta$ both integrals have real part $\bar F=\int w(x)F(\delta x)dx$. Consequently $P_t\ge\bar F^4$. For an angle $T\in[-\pi,\pi]$ drawn with density $J_n$,
$$
 1-\bar F\le 2\tau\,\mathbb E|T|/\delta+
 e^{-\pi\tau/\delta}+\Pr(|T|\ge\pi/2).
$$
Indeed whenever $|T|<\delta x<\pi/2$ and $|T|<\pi/2$, the shifted angle $\delta x-T$ lies in the accepted interval. Use $1-e^{-u}\le u$ on the lower tail. The kernel normalization before division is $(2n^3+n)/3$ by summing squared triangular coefficients. Its numerator is bounded by $\min(n^4,\pi^4/|T|^4)$. Integrating $|T|$ times this bound on either side of $1/n$ gives $\mathbb E|T|=O(1/n)$.

Take $\delta=\tau/\sqrt n$. Then $D_n=4(n-1)\tau/\sqrt n$ and $1-P_t\le4(1-\bar F)=O(1/\sqrt n)=O(\tau/D_n)$. For intermediate budgets take the largest available $D_n\le D$ since the ratios of successive spans stay bounded. This matches the lower order of the deficit from §1. Multiplying by more delay is useful only with a redesigned network.

## 4. Physical limit of the result

A discontinuous ideal sorter that maps $a$ to stream 1 for positive frequencies and $b$ there for negative frequencies makes the desired state exactly. It cannot have a finite impulse span. The finite designs above have no such discontinuity and approach certainty with increasing resources. The weight near zero of this chosen pulse supplies the obstruction. Different preparations, conditioning and nonlinear receivers are separate questions.
