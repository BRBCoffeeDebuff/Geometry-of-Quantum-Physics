# 38R · Sharp price of concentrating the directed transfer

[Example](fold.md) · [Model and costs](fold-proof.md) · [Sine-Gordon precedent](fold-protocol.md) · [Numerics](fold-ode.csv)

Fix $n\ge1$. Start with the uniform ready wave and a periodic real $H^1$ imprint $f$. Use $K=n^2\langle (f')^2\rangle$ in kinetic units and $p=|\langle e^{in(f-\theta)}\rangle|^2$ for the probability of $+n$. All averages are uniform over the circle. For any such profile
$$
\left(K/n^2+1\right)(1-\sqrt p)\ \ge\ \frac8{\pi^2}.
\tag{1}
$$
Among profiles that **also** test emptiness perfectly for every positive integer the limiting coefficient is sharp:
$$
\lim_{\eta\downarrow0}\ \eta\inf_{p\ge1-\eta}\frac{K}{n^2}=\frac{16}{\pi^2}.
\tag{2}
$$
The infimum in (2) is under that additional constraint. The high-probability target $n$ is fixed before optimizing. This is no guarantee of simultaneous concentration at every $n$.

## The lower bound is the usual winding cost

Choose a constant phase $\alpha$ so that $\langle e^{ih}\rangle=\sqrt p$ for $h=n(f-\theta)-\alpha$. On going around the ring, $h$ changes by $-2\pi n$. Then
$$
\langle h'^2\rangle=K+n^2,\quad
\langle1-\cos h\rangle=1-\sqrt p,\quad
\langle h'\sqrt{1-\cos h}\rangle=-\frac{2\sqrt2}{\pi}n.
$$
For the last identity integrate a primitive of the periodic factor and use its full-period integral $4\sqrt2$. Cauchy–Schwarz gives (1). This is the classical [kink bound](fold-protocol.md) applied to the difference from the desired momentum wave. It uses no condition on the blank. For the loss $\ell=1-p$, it gives
$$
(K/n^2)\ell\ \ge\ \frac8{\pi^2}(1+\sqrt p)-\ell .
$$

## Achieve the coefficient with the exact clock constraint

The challenge is to maintain a uniform distribution of the imprinted phase. Split each small **phase interval** $dx$ between an outward branch and a return branch. Allocate lengths $(1-w(x))dx$ and $w(x)dx$ respectively, where $0<w<1$. Set
$$
W(x)=\int_0^x w(y)dy,\qquad
\theta_+(x)=x-W(x),\qquad
\theta_-(x)=2\pi-W(x),\qquad 0\le x\le2\pi .
$$
Define $f$ by inversion on the two branches, $f(\theta_\pm(x))=x$. The branches meet at $x=2\pi$ and agree at the seam at $x=0$. The change of variables shows that every $f$ so built covers $[0,2\pi]$ uniformly. In particular all give exactly the same clock overlap for every real input. The normalized kinetic cost and the amplitude at $+n$ are, with averages now over $x$,
$$
K/n^2=\left\langle\frac1{1-w}+\frac1w\right\rangle,\qquad
c_n=\left\langle e^{inW(x)}(1-w+w e^{inx})\right\rangle.
$$

Take $s(x)=|\sin(nx/2)|$ and $w_\epsilon(x)=\epsilon/(s(x)+2\epsilon)$. For fixed positive $\epsilon$ both inverse slopes are bounded. Since $\langle s\rangle=2/\pi$ and $w_\epsilon\le1/2$,
$$
K/n^2=2/(\pi\epsilon)+O(1).
$$
The return fraction $d=\langle w_\epsilon\rangle$ is $O(\epsilon\log(1/\epsilon))$ by linear growth of $s$ away from each of its finitely many zeros. In particular $\|W\|_\infty\le2\pi d$. Expanding $e^{inW}$ uniformly gives $c_n=1+in\langle W\rangle+\langle w(e^{inx}-1)\rangle+O_n(d^2)$. The first correction is imaginary. Consequently
$$
1-|c_n|^2=4\langle w_\epsilon s^2\rangle+O_n(d^2)
=8\epsilon/\pi+o_n(\epsilon).
$$
Indeed $s^2/(s+2\epsilon)$ differs from $s$ by at most $2\epsilon$. The product tends to $16/\pi^2$. For target loss at most $\eta$, choose $\epsilon=(1-\delta)\pi\eta/8$ for any fixed $0<\delta<1$. Take $\eta$ to zero and then $\delta$ to zero. This proves the matching upper limit in (2).

Constant $w=d$ gives the [linear fold](fold-proof.md) with limiting product 2. Spending more of the return arc near phases that almost agree lowers the asymptotic cost. The proof does not assert a finite-loss optimizer. Numerically at $n=1$, $\epsilon=10^{-6}$ gives product 1.621142 compared with the limit 1.621139. The miss probability is small because a tiny part of the pointer carries a large opposite change. The mean momentum remains zero.
