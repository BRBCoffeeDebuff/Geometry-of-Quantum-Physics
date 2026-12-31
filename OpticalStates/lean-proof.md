# 44M · Equality and stability of the classical-record minimum

[Explanation](lean.md) · [Prior work](lean-protocol.md) · [Checks](lean-check.md)

## Claim

Use [44L](bias-proof.md), including its measurability and independence assumptions. Assume the specified table $(1+x\cdot y)/2$ almost everywhere for independent uniform directions on $S^{d-1}$, $d=2,3$. Let $\epsilon$ be the excess of $I(X;M)$ over the minimum **in nats**. Assume it is finite. For a record $m$, write $f_m$ for its posterior density of the input and $r_m(y)$ for the original probability of answering yes. Put $c=\pi,4$ respectively and $\alpha=c/(2d)$.

There is a measurable direction $v=v(m)$ for each record, up to null sets, such that
$$
 E_M\,{\rm TV}(f_m\,d\sigma,\ c(v\cdot x)_+\,d\sigma)
 \le (\sqrt c+1/\sqrt8)\sqrt\epsilon ,
$$
$$
 E_M\int |r_m(y)-1_{\{v\cdot y>0\}}|d\sigma(y)
 \le 2\sqrt{2\epsilon/(c\alpha^2)} .
$$
One may cap both bounds at one. At zero excess $v$ is uniform, $M$ gives no further information about $X$ once $v$ is specified, and the answer is the hemisphere decision almost everywhere. The direction is recovered from the original response. No premise of rotational covariance is used.

## 1. Two positive losses

Let $f^*$ be the north-pole rearrangement of $f=f_m$, $z=x_d$, $g=c z_+$ and
$$
 a=\int z f^*(x)d\sigma,\quad A=\int x f(x)d\sigma,\quad
 B=\int y r_m(y)d\sigma .
$$
Use $v=B/|B|$ when nonzero and a fixed direction otherwise. By maximizing a linear function on the sphere, $|B|\le1/c$ and $|A|\le a$ by ordering equal masses of $f$ from largest to smallest along the direction of $A$. Write $b=c|B|\in[0,1]$. Define
$$
 L=a-c A\cdot B=a-b A\cdot v,\qquad D=D_{\rm KL}(f^*\Vert g).
$$
Then
$$
 E_M[D+L]\le\epsilon . \tag{1}
$$
To verify this, use the finite kernels of 44L. Their first term is $c u$, the rest are nonnegative multiples of odd powers. Each term separately incurs a nonnegative rearrangement loss after the independent randomization in 44L. The initial term has potential $z$. Its loss after averaging over the random seed for each original record is exactly $a-c A\cdot B$, since complement symmetrization leaves $B$ unchanged. The posterior is unaffected. Thus the gap in (1) of 44L dominates $E_M[L+D_{\rm KL}(f^*\Vert g_{K_N})]$. The gap tends to $\epsilon$ and $g_{K_N}\to g$ in $L^1$ by the bounded shifted exponent calculation there. Lower semicontinuity of relative entropy and Fatou give (1). In particular $f^*$ is supported in the closed northern hemisphere almost surely, even without exact-match data on the diagonal.

## 2. Recover the actual posterior orientation

Write $z_v=x\cdot v$ and $g_v=c(z_v)_+$. First
$$
 0\le a-A\cdot v\le2L .
$$
If $A\cdot v\ge0$ the factor 1 suffices. Otherwise $a-A\cdot v\le2a\le2L$. Clip $f$ at $c$ to obtain $F$. Its rearrangement is $F^*=\min(f^*,c)$. Ordering values gives
$$
 0\le \int z_+ F^*\,d\sigma-\int (z_v)_+F\,d\sigma
 \le a-A\cdot v.
$$
Indeed decompose $f=F+(f-c)_+$, and $z=z_++\min(z,0)$. Each of the four products has nonnegative rearrangement loss because both factors are increasing functions of the respective variables. A constant shift handles the negative term. Hence
$$
 \|F-g_v\|_2^2\le\|F^*-g\|_2^2+4c L\le 4c(D+L).
$$
For the last step, clipping can only decrease the distance of square roots to $\sqrt g$. The sum of clipped roots is bounded by $2\sqrt c$. Also $\int(\sqrt{f^*}-\sqrt g)^2\le D$ by the Hellinger affinity bound. Finally $\int(f-F)\le\int(f^*-g)_+\le\sqrt{D/2}$ by Pinsker. Take half the $L^1$ distance, bound the clipped part by its $L^2$ norm and average using (1) and Jensen. This gives the first claimed inequality without a bound on $f$.

## 3. Recover the original decision

The average of $z$ under $g$ is $\alpha$. Both $g$ and $f^*$ live where $0\le z\le1$, so $|a-\alpha|\le\sqrt{D/2}$. If $a<\alpha/2$ then $1-b\le1\le2D/\alpha^2$. Otherwise $L\ge(1-b)a$ gives $1-b\le 2L/\alpha$. Therefore $E(1-b)\le2\epsilon/\alpha^2$. But
$$
 \int |v\cdot y|\, |r_m(y)-1_{\{v\cdot y>0\}}|\,d\sigma(y)
 = 1/c-|B|.
$$
The belt $|v\cdot y|\le t$ has mass $t$ on the sphere and $2\arcsin(t)/\pi\le t$ on the circle. Off the belt divide the last identity's upper bound by $t$. Optimizing $t+2\epsilon/(c\alpha^2t)$ for $0<t\le1$, with the trivial bound one when necessary, proves the second inequality. It refers to the unsymmetrized, possibly probabilistic response.

## 4. Equality determines the normal distribution

At equality the two inequalities give the claimed posterior and decision almost surely. In particular $X$ is conditionally independent of $M$ given $v$. To identify the distribution of $v$ itself, fix almost any input $x$ and let $\lambda_x$ be its conditional law of $v$. Then for almost every $y$,
$$
 \int \operatorname{sgn}(v\cdot y)\,d\lambda_x(v)=x\cdot y .
$$
The sign convention at zero is immaterial by Fubini. The sign transform determines the odd part of a finite measure. On the circle this is the nonvanishing of all odd Fourier coefficients of $\operatorname{sgn}\cos t$. On the two-sphere the nonzero eigenvalues are given in [32F](../Receivers/hemisphere-proof.md) by integrating odd Legendre polynomials over $[0,1]$. This inversion applies to measures by testing against harmonics and density of finite harmonic sums.

The cosine law $c(x\cdot v)_+d\sigma(v)$ solves the same equation. Its odd part is $(c/2)(x\cdot v)d\sigma(v)$ and has total variation **norm** one. The even part of any positive measure dominates the variation measure of its odd part. Here both masses are one. Thus the even part is fixed as well. It follows that $\lambda_x$ is the cosine law, and averaging over uniform $x$ yields uniform $v$.

## 5. Limits and a sharp order

Refine an optimal record with a binary flag $b=\pm1$. Given $v$, choose a measurable transverse unit direction $e(v)$ and put $w=\operatorname{sgn}(x\cdot e(v))$. Send $b$ with probability $(1+b\delta w)/2$ and ignore it when answering. The table is unchanged. The two posteriors are $g_v(1\pm\delta w)$, each at total variation $\delta/2$ from $g_v$, with excess
$$
 [(1+\delta)\ln(1+\delta)+(1-\delta)\ln(1-\delta)]/2
 =\delta^2/2+O(\delta^4).
$$
Thus a square-root order is necessary for the posterior at the axis fixed by the original answer rule. An independent flag costs no information. Opening a fully informative flag on a vanishing fraction of runs keeps a few very different posteriors while the mean excess tends to zero. No uniform estimate over individual records follows. Nor do these bounds assert total variation closeness of the **marginal** distribution of poles at positive excess.
