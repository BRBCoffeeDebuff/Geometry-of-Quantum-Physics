# 38O · How much linear interaction is needed?

[Reader](pulses.md) · [Prior work and scope](pulses-protocol.md) · [Test](pulses-test.md) · [Numerics](pulses-check.md)

## Model and results

Use dimensionless time and quadrature, with $\hbar=1$. A stored mode supplies a single conserved quadrature $X$ with vacuum variance one. On each fiber $x$ the controller evolves with integrable, finite-dimensional Hermitian $H_0(t)+xB(t)$. Allow instantaneous fixed unitaries and a fixed final effect $0\le E\le I$. No control updates from observing $x$. Set
$$
W=\int(\lambda_{\max}(B(t))-\lambda_{\min}(B(t)))\,dt.
$$
This counts phase spread per unit quadrature. In physical units divide the integrated Hamiltonian width by $\hbar$ and specify the quadrature unit. It is neither stored action nor a bound on switch energy. A full oscillator translation uses an unbounded generator.

Write $b(x)$ for the probability of the blank effect and $b_v(m)$ for its average on $X\sim N(m,v)$, with $v=0$ denoting ideal point values. Tracing the field gives this average even for pure input waves. The Gaussian target is
$$
g_v(m)=\frac{\exp(-m^2/(2(1+v)))}{\sqrt{1+v}} .
$$

* No finite $W$ realizes this function on any open interval, for any fixed $v\ge0$. At fixed $W$ the uniform error on any such interval has a strictly positive infimum.
* For the pointwise target $v=0$ define $\epsilon(W,M)$ as the infimum of the uniform error on $[-M,M]$ for a ready qubit with return test and width at most $W$. As $W\to\infty$ with $M/W\to\infty$,
$$
\log\epsilon(W,M)=-W^2/2+o(W^2).
$$
This is a growing-interval statement with no bound on the number of switches. It does not give an optimal error exponent on a fixed small interval or after input averaging.

## 1. Why a bound on strength restricts frequency

Subtract the midpoint of the spectrum from $B(t)$. This changes the real evolution only by a scalar phase at each $x$, immaterial for the specified detector probabilities. The integral of the new operator norm is $W/2$. The Dyson series for $U(z)$ converges on compact complex sets, giving an entire matrix. The Hermitian part of the differential generator $-i(H_0+zB)$ is $(\operatorname{Im}z)B$. Differentiating the squared norm and integrating gives $\|U(z)\|\le e^{W|\operatorname{Im}z|/2}$, including fixed unitary pulses.

For a pure initial vector $e$ the entire continuation of the probability is
$$
b(z)=e^\dagger U(\bar z)^\dagger E U(z)e,\qquad
|b(z)|\le e^{W|\operatorname{Im}z|}.
$$
Mixtures obey the same bound. Integrating over real Gaussian shifts preserves both analyticity and the bound. At $z=iy$ the target grows like $e^{y^2/(2(1+v))}$. Equality on an open interval would give equality everywhere by the identity theorem, a contradiction. For a sequence at fixed $W$ with errors tending to zero the common bound gives a compactly convergent subsequence by Montel's theorem. Its limit would have that same impossible equality.

Equivalently, the real response has angular frequencies only in $[-W,W]$. For piecewise constant controls in the interaction picture, each factor contributes frequencies between its extreme integrated eigenvalues. Amplitudes add frequencies and probabilities take differences. Finite products thus have the claimed support. Approximate the centered interaction-picture $B$ by its interval averages. Their integrated norms do not increase. Duhamel convergence at each real $x$, bounded probabilities and dominated convergence extend all the integrable test identities below to arbitrary integrable controls. This also avoids needing a Fourier density for a nondecaying response. See the [metrology bandwidth argument](pulses-protocol.md).

## 2. A lower bound with finite preparation range

Choose $a>0$, integer $j\ge1$ and $p(x)=c\,\operatorname{sinc}^{2j}(ax)$ normalized on the line, where $\operatorname{sinc}(u)=\sin(u)/u$. The power is the characteristic function of $U$, a sum of $2j$ independent uniforms on $[-a,a]$. Thus $p$ has spectral support in $[-2ja,2ja]$. For $\omega>W+2ja$,
$$
\int_{\mathbb R}p(m)\cos(\omega m)b_v(m)\,dm=0,
\quad
D=\int_{\mathbb R}p(m)\cos(\omega m)g_v(m)\,dm
=c\sqrt{2\pi}\,\mathbb E e^{-(1+v)(\omega+U)^2/2}>0.
$$
The first identity follows term by term for finite products and then by the limit in §1. The second follows by the Gaussian Fourier integral and symmetry. With $\eta=\int_{|m|>M}p(m)dm$ the mismatch on the interval is at least $(D-\eta)/(1-\eta)$ when positive, since the two probabilities differ by at most one on the omitted region. The [experiment](pulses-test.md) instead bounds each model separately.

For the asymptotic lower bound work on the smaller interval $M'=\min(M,W^2)$, take $j=\lceil W^2\rceil$, $a=2/M'$ and $\omega=W+(2j+1)a=W+o(W)$. The normalization obeys $a/\pi\le c\le a\sqrt j$. The lower bound uses $\int\operatorname{sinc}^2u\,du=\pi$ over the line. For the upper bound integrate just $|u|\le1/\sqrt j$, where $\operatorname{sinc}^{2j}u\ge(1-1/(6j))^{2j}\ge2/3$. Then
$$
\eta\le\frac{2\sqrt j\,2^{1-2j}}{2j-1},\qquad
D\ge\frac{a}{\sqrt{2\pi}}\exp(-(1+v)\omega^2/2)
$$
on that smaller interval, using $|\operatorname{sinc}(u)|\le1/|u|$ in the tail and $U\le0$ on half the draws. For $v=0$ the omitted mass is exponentially smaller than $D$, and $\log a=O(\log W)$. This gives the required lower exponent. No actual point eigenstate of a field is needed in the finite test.

## 3. Achievability with a two-state probe

Use equally spaced frequencies $kh$ and period $P=2\pi/h$. By Poisson summation,
$$
G(x)=\sum_{\ell\in\mathbb Z}e^{-(x-\ell P)^2/2}
=\sum_{k\in\mathbb Z}w_ke^{ikhx},\qquad
w_k=\frac h{\sqrt{2\pi}} e^{-(kh)^2/2}.
$$
For $n\ge1$ put $T=\operatorname{erfc}(nh/\sqrt2)$, $C(x)=T+\sum_{|k|\le n}w_ke^{ikhx}$. The Gaussian integral test gives $\sum_{|k|>n}w_k\le T$. Thus $0\le C-G\le2T$. All coefficients of $C$ are positive and $C$ is real, so $p_n=C/C(0)$ lies between zero and one, and $p_n(0)=1$. When $P>M$, on $[-M,M]$,
$$
|p_n(x)-e^{-x^2/2}|\le 2T+
\frac{2 e^{-(P-M)^2/2}}{1-e^{-P^2/2}} .
$$
Indeed successive omitted images on each side are smaller by at least the indicated geometric factor. Both $C(x)-g_0(x)$ and $C(0)-1$ lie between zero and the displayed bound, and division by $C(0)\ge1$ yields the claim.

To realize this **probability**, Fejér–Riesz factorization gives ordinary polynomials $A,D$ of degree at most $n$ with $|A|^2=p_n$, $|D|^2=1-p_n$ on the unit circle $z=e^{ihx}$. For the column $u(z)=(A(z),D(z))^t$ of unit norm the top and constant coefficients are orthogonal by the highest Fourier coefficient. If $F$ projects onto the top coefficient, multiplication by $I-F+z^{-1}F$ lowers the degree without introducing a pole. Repeat until constant. Reverse the steps to synthesize the column from a constant unit vector by factors $I-F+zF=e^{ihxF}$. These are linear controls of width $h$ each, or ordinary spin rotations up to scalar phase. Because $p_n(0)=1$, the starting vector is the ready ray. See [the product theorems](pulses-protocol.md) for prior constructions.

Finally choose $h=\pi/M$ and $n=\lfloor W/h\rfloor$. Then $nh\le W$, $nh=W-o(1)$, and the nearest unwanted image is at least $M$ away. The bound has logarithm at most $-W^2/2+o(W^2)$, matching §2. This construction spends order $MW$ pulses. Large $M$ is not free. Exact equal-step designs recur at $P$, and this construction makes no promise of a global fit. Even a finite product with incommensurate steps has simultaneous approximate returns by recurrence on a finite torus. That recurrence argument need not extend to general continuous control, which is why §1 uses a strength bound.
