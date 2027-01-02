# A finite-window bound for positive delay transport

[Reader](delaypolygon.md) · [Checks](delaypolygon-check.md) · [Literature and protocol](delaypolygon-protocol.md)

Let $t=\omega\tau$ be delay expressed in radians, with $\omega>0$ fixed independently. Set $L=2\pi n$ for integer $n\ge1$. For $d$ labels take a row distribution $\mu$, a real column $b$ with $|b_j|\le1$, and continuous stochastic matrices $P_0=I,\ P_{t+s}=P_t P_s$. Thus $P_t=e^{tG}$ with nonnegative off-diagonal entries and $G\mathbf1=0$. For example, multiply $P_h-I$ by $\int_0^a P_s ds$, invertible for small $a>0$. The product is $\int_a^{a+h}P_s ds-\int_0^hP_s ds$. Divide by $h$ and pass to zero to obtain $G$, then differentiate the composition law. Rates per second are $\omega G$.

**Claim.** For $y(t)=\mu P_t b$,

$$
\left|\frac1L\int_0^L e^{-it}y(t)\,dt\right|
\le B(d,n)=\min\left\{\frac2\pi,\frac2L
\min\left(4+\frac d\pi,\ 5+\frac{2d}{\pi^2}\right)\right\}.
$$

The bound holds for the whole transient, including defective and reducible generators. No reversibility, steady state or bound on individual rates is required. The numerical constants need not be best.

## Finite polygon proof

Define $v=\int_0^L e^{-it}P_t b\,dt$. Integration by parts gives $Gv=iv+c$ with $c=P_L b-b$ real and $|c_j|\le a=2$. This real endpoint mismatch is important. Replacing $v$ by an eigenvector would lose it.

Project the dots $v_j$ on a rotating axis and take the maximum

$$
h(\theta)=\max_j\Re(e^{-i\theta}v_j),\quad M=\max h=\max_j|v_j|,\quad m=\min h.
$$

For an active dot on an open arc, $h'=\Im(e^{-i\theta}v_j)$ and $h''=-h$. A Markov generator at a maximum has nonpositive derivative, since it is a sum of nonnegative rates times neighbor minus current value. Thus

$$
0\ge\Re(e^{-i\theta}(Gv)_j)=-h'+c_j\cos\theta,\qquad h'\ge-a|\cos\theta|.
$$

Integrating around from a maximum to a minimum gives $M-m\le4a$. If $m\le0$ this suffices. Otherwise the origin is inside the polygon. Each extreme vertex wins on one connected arc of outward normals, since its normal cone is convex. Merge identical dots. There are $k\le d$ arcs with lengths $\ell_i$ adding to $2\pi$.

On each arc $h''\le-m$. Integrate backwards from the left derivative at its right end $r$ to get $h'(\theta)\ge-a+m(r-\theta)$. Since $h$ is continuous and periodic, $0=\int h'\ge-2\pi a + m\sum_i\ell_i^2/2$. Cauchy's inequality gives $m\le ad/\pi$.

For the second bound put $g=h'+a|\cos\theta|$. Then $g\ge0$, $\int g=4a$, and within each arc $g'\le -m+a$ almost everywhere. Integrate backwards again using $g(r^-)\ge0$. Now $4a\ge(m-a)\sum_i\ell_i^2/2$, hence $m\le a(1+2d/\pi^2)$, immediate also when $m\le a$. No continuity of the derivative across corners was assumed. Combine with the variation bound, $|\mu v|\le M$ and the elementary bound obtained by projecting the integral on its own direction and averaging $|\cos|$.

## How close is the scaling?

For $d\ge3$, jump one step forward on a ring at rate $1/\sin(2\pi/d)$ per radian. The first spatial harmonic has generator eigenvalue $-\tan(\pi/d)+i$. Starting at zero, read $b_j=\cos(2\pi j/d)$. Thus $y=e^{-at}\cos t$ with $a=\tan(\pi/d)$ and its complex score is

$$
\frac{1-e^{-aL}}{2L}\left(\frac1a+\frac1{a+2i}\right).
$$

For $d\to\infty$ at $n/d$ fixed this tends to $(1-e^{-u})/(2u)$, $u=2\pi^2 n/d$. Thus order $n$ states suffice for any fixed target below $1/2$, and order $n$ are necessary for any fixed positive score. At $n\gg d\gg1$ the ring score scales as $d/(4\pi^2 n)$. This is an order result only.

## Assumptions that carry the conclusion

An exact continuous angle $\theta\mapsto\theta+t$ with fixed readout $\cos\theta$ escapes, using one real angle and infinitely many distinguishable underlying values. So do two signed quadratures. A two-label swap at discrete steps reproduces all half-period samples, but has negative determinant and cannot equal $e^{\pi G}$. An external clock choosing a fresh preparation or detector rule at each delay defeats the comparison. Storing an age in a nonexponential holding time adds memory. Large or unknown continuous state spaces remain possible. Conditioning on successful detection changes the statistic.
