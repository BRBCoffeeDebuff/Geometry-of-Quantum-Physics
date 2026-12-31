# A finite-precision lower bound for arbitrary classical records

[Reader](twomoments.md) · [Checks](twomoments-check.md) · [Literature and protocol](twomoments-protocol.md)

### Inputs, random settings and scores

Use the causal record model of [44L](bias-proof.md) with $x$ uniform on the unit sphere of pure qubit preparations, all shared information counted in $M$, and arbitrary stochastic readers of the entire analyzer. Choose the arm and the analyzer independently of $x,M$ with a uniform rotation. Fix a **design** value $0<\gamma<1$. Use $a=2\gamma$, $H(z)=\sqrt{b^2+a^2z^2}$, $E H=1$, $f(z)=H(z)+az$, $d=\sqrt{a^2+b^2}$, $r=a/d$, with $z$ uniform on $[-1,1]$. See [44N](contrastcost-proof.md) for the unique positive $b$. For the binary setting $y$, use outcome $Y\in\{0,1\}$ and the score

$$
 B=E[K(x\cdot y)(Y-1/2)],\qquad
 K(t)=2[rt/(1-r^2t^2)+\operatorname{artanh}(rt)].
$$

For the rotated equatorial trine of unit marks $n_i$ let $P$ project onto their plane. Put $t_i=x\cdot n_i$, $\rho^2=x^TPx$, $h=E[H(z)(3z^2-1)/2]>0$ by strict positive covariance of $H$ and $z^2$. For observed label $i$, define

$$
 T=E[S_i(x)],\qquad
 S_i(x)=c\,t_i-w(t_i^2-\rho^2/2),\qquad c=3/a,\quad w=k/h .
$$

Here $T$ denotes only a score for this note. It is unrelated to the duration of a sweep. Use $k=(1-4^{-2/3})^{-1/2}$ below. All scores are dimensionless. The target binary probability $(1+\gamma x\cdot y)/2$ gives $B_\gamma=I_\gamma-\ln b$ with $I_\gamma=E f\ln f$ in nats. The trine rates $(1+\gamma t_i)/3$ give $T_\gamma=1/2$, since $E t_i^2=1/3$, the quadratic penalties sum to zero and all cubic averages vanish. When the two visibilities differ the trine target becomes $v/(2\gamma)$.

### Stability without an exact binary table

Let $p$ be the posterior density given a record, $p^*$ its north-pole rearrangement, $A=\int x p\,d\sigma$, $m=\int z p^*\,d\sigma$ and $u=A/\|A\|$ for $A\ne0$ with a fixed pole otherwise. Here $\sigma$ is uniform sphere probability. Infinite mutual information makes the result automatic. By [44L §2](bias-proof.md) and [44N](contrastcost-proof.md), the loss $\epsilon=I(X;M)-B-\ln b$ is nonnegative. In fact

$$
 \epsilon\ge E_M[D_{\rm KL}(p^*\Vert f)+r(m-\|A\|)].
$$

The kernel minus $4rt$ is odd and increasing, so its rearrangement loss is nonnegative separately. The original linear term contains the response moment $\int y s_M(y)d\sigma(y)$ of norm at most $1/4$, giving the stated inequality even with randomized answers. Centering the binary score does not change its mean because $K$ is odd.

Write $f_u(x)=f(u\cdot x)$. Since $\ln f(z)=\ln b+\operatorname{arsinh}(az/b)$ has derivative at most $a/b$, the function $(a/b)z-\ln f(z)$ is increasing. Ordering the posterior against it maximizes the integral at $p^*$. Rearrangement preserves entropy, whence

$$
 D_{\rm KL}(p\Vert f_u)\le D_{\rm KL}(p^*\Vert f)+(a/b)(m-\|A\|).
$$

Consequently $E_M\,{\rm TV}(p,f_u)\le\sqrt{d\epsilon/(2b)}$ by Pinsker and Jensen. There is no requirement that the poles $u$ have a uniform marginal. The estimate is for any binary table. It deteriorates at perfect contrast.

### An exact maximization over the reader

Under $f_u$, the first moment of $x$ is $au/3$ and the second moment matrix is $(1-h)I/3+h uu^T$. The latter follows by axial symmetry, unit trace and projection onto $u$. Therefore the expected score at fixed label is
$$
 l_i-k(l_i^2-R^2/2),\qquad l_i=u\cdot n_i,\quad R^2=u^TPu .
$$
A reader can do no better than its pointwise maximum. Uniform orientation makes the resulting average $U(k)$ independent of $u$.

Write the three projections in decreasing order $H_1\ge H_2\ge L$. At $k=0$ the maximum always chooses $H_1$. For the score using that same label at general $k$, the mean equals $3\sqrt3/8-k\sqrt3/(4\pi)$. Indeed $H_1=R\cos\theta$ with $\theta$ uniform in $[-\pi/3,\pi/3]$ independent of $R$, $E R=\pi/4$, $E R^2=2/3$. The middle label always beats or ties the lowest for $k\ge0$, since their difference is $(H_2-L)(1+kH_1)$. Switching from the largest to the middle adds $(H_1-H_2)(-1-kL)_+$.

For $1<k\le2$, any projection below $-1/k$ is necessarily the unique lowest except on null sets, because two projections cannot both be below $-1/2$. A specified projection has uniform density $1/2$ and, given its value $-s$, the other two differ in absolute value by $\sqrt3\sqrt{1-s^2}|\cos\phi|$ with uniform azimuth $\phi$. Thus
$$
 U(k)=\frac{3\sqrt3}{8}-k\frac{\sqrt3}{4\pi}
 +\frac{3\sqrt3}{\pi}\int_{1/k}^1(ks-1)\sqrt{1-s^2}\,ds .
$$
Omit the correction for $0\le k\le1$. In the displayed interval the derivative is $\sqrt3[(1-k^{-2})^{3/2}-1/4]/\pi$. Its zero is the declared $k$. This is a global minimum by convexity of the maximum of affine functions, even outside this interval. The integral equals $k(1-l^2)^{3/2}/3-(\arccos l-l\sqrt{1-l^2})/2$ for $l=1/k$. It gives $U=0.4905230231\ldots$. Strict separation can also be checked at $k=5/4$, giving $3\sqrt3/8+(\sqrt3/\pi)(271/400-3\arctan(3/4)/2)<1/2$ using $\arctan(3/4)>.64$ from the alternating series through the negative degree 11 term. The linear-only ceiling $0.649519\ldots$ fails. A canonical record with its maximizing reader attains $U$.

### Observable bound

The score lies in $[-c-w/2,w/2+c^2/(4w)]$ by $t_i^2\le\rho^2\le1$ and completing the square. Let $W=c+w+c^2/(4w)$. For each record the reader and orientation define a bounded function of $x$ with range at most $W$. Changing the posterior can increase its integral by at most $W$ times the total variation. Thus $T\le U+W\sqrt{d\epsilon/(2b)}$ and

$$
 \boxed{ I(X;M)\ge B+\ln b+\frac{2b}{d}\left(\frac{[T-U]_+}{W}\right)^2 . }
$$

The inequality uses only two averages for the stated random setting law. It allows arbitrary departures from the target rates. For each invalid launch one can use the lowest possible score on that arm. Any unobserved assignment of a valid answer could only increase the two averages, so the bound with this convention remains conservative. The theorem says nothing about what information budget a real surface has, and does not apply if it receives the later question in advance.
