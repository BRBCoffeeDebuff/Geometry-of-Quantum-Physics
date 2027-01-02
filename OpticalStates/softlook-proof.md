# 58W · Sharp phase-accuracy cutoff under reported-history calibration

[Reader](softlook.md) · [Checks](softlook-check.md) · [Literature and protocol](softlook-protocol.md)

### Statement

Use the balanced signal and $\lambda>0$ of [58V](freshnoise-proof.md). Fix the joint law of the $n$ signs to the endpoint model. Require $X_0=0$, $|X_i|\le1$, and

$$
E[S_i\mid S_{<i},X_i]=cX_i,\qquad c=\sqrt{1-e^{-2\lambda/n}}.
$$

Here $X_i$ is the imbalance, so the share is $(1+X_i)/2$. Require the same state at a random switch. Its average dark fraction against the ideal conditional positive-amplitude pair must be at most $\delta$. As in [58S](recordedge-proof.md), a traveling recorder with arbitrary finite tails writes exact bin means $HX_i/2$ of its field primitive. Allow the meter to share a preloaded random plan with the controller. With $v$ the variance of the last pre-report ideal share,

$$
\inf E\mathcal A/H^2=\frac v\pi\log\frac n{\max(1,n\delta)}+O_\lambda(1),
\quad 0\le\delta\le1.
$$

The construction even meets the leakage limit in conditional expectation at each given prefix. The bounded offset does not imply finite-resolution optimality. No bound is imposed on the recorder's energy or the controller's storage. The lower bound is immediate from the projector inequality of [58T](edgecheck-proof.md), giving squared share error at most the dark fraction, followed by [58U](softrecording-proof.md) with $\rho^2=\delta$ when $\delta\le1/4$. For larger $\delta$ the claimed lower bound with a bounded offset is trivial.

### Preloaded hints and the excluded sign

Draw $B=\pm1$ fairly and signs independently conditional on $B$ with means $cB$. Independently draw standard normals $G_j$, **one per sign**. This is a specification by initial random data. Write $u=\operatorname{atanh}c$ and $F_i=u\sum_{j<i} S_j$. For $0<a<1$ define

$$
r=\frac{a}{1-a},\quad A_j(a)=\tanh(r^2S_j+rG_j),\quad
l_j(a)=\operatorname{atanh}(c A_j(a)).
$$

Use $l_j(0)=0$ and $l_j(1)=u S_j$. At a given time the noisy clue $r S_j+G_j=y$ has likelihood given $B$ proportional to $1+cB\tanh(ry)$, by summing the two Gaussian densities. Its contribution to half the log odds of $B$ is exactly $l_j(a)$.

Choose an integer window $1\le m\le n$. With $a_{ij}=[1-(j-i)/m]_{[0,1]}$ denoting clipping, set

$$
T_i=\sum_j l_j(a_{ij}),\qquad L_i=T_i-uS_i,\qquad X_i=\tanh L_i\ \ (i\ge1).
$$

Override $L_0=X_0=0$. At each $i\ge1$, $X_i$ is exactly the conditional mean of $B$ given the prefix and the clues about strictly later signs at this time. $S_i$ is independent of these given $B$. Conditioning down proves the required calibration. Earlier $X$ values are excluded from that conditioning. The initial sign is fair.

### Accuracy

For every $a$, $|l_j(a)|\le u$ and $|E[l_j(a)\mid B]|\le cu$ by reflection symmetry and the binary mixture. Distinct hints at one time are independent given $B$. The angle of the positive amplitude pair for log odds $2L$ is $\arctan(e^L)$ with derivative at most $1/2$. Therefore conditional on any prefix the mean squared sine of the angle error is at most

$$
\tfrac14 E[(L_i-F_i)^2\mid S_{<i}]
\le (m-1)u^2[1+(m-1)c^2]/4.
$$

Taking $m=\min(n,1+\lfloor 4\delta/[u^2(1+nc^2)]\rfloor)$ suffices. For fixed $\lambda$, $m$ is comparable to $\max(1,n\delta)$ with constants depending only on $\lambda$. In particular at $\delta=0$ the exact posterior returns.

### Smoothness of the hints

Uniformly in $a$ and conditional on either sign, $\|\partial_a A_j(a)\|_2$ is bounded. The derivative is $(1+r)^2(2rS_j+G_j)\operatorname{sech}^2(r^2S_j+rG_j)$. For $r\ge1$ split at $|G_j|=r/2$. Inside, the squared hyperbolic secant decays at least as fast as $4e^{-r^2}$. Outside, the Gaussian tail controls every polynomial factor by Cauchy–Schwarz. For smaller $r$ use the finite second moment. This proves the bound, including extension to the endpoints in mean square.

Below all constants can depend on $\lambda$. The derivative of $l$ in mean square norm is at most $C c$ since $1-c^2$ is bounded away from zero for fixed $\lambda$. Its mean given $B$ has derivative bounded by $C c^2$ by reflection. From $i$ to $i+1$ at most $m$ clues change by a parameter step $1/m$. Using conditional independence across $j$,

$$
E(T_{i+1}-T_i)^2\le C(c^2/m+c^4)\le C/(nm).
$$

The omission of the current sign is kept separate from this smooth process.

### Exact writing and its leading action

Use bin units and $H=1$. Set $b_i=\tfrac12\tanh T_i$, repeat the last value at $n$, join the knots by straight lines and add linear tails from zero at $-n$ and back to zero at $2n$. Call this curve $g$. Add one zero-edge triangle of mean $d_i=X_i/2-(b_i+b_{i+1})/2$ per bin. This continuous $f$ has exactly the required averages. Since $|L_i-T_i|=u$ except at the initial override, $\sum_i E d_i^2=O(1)$. The triangular correction alone has bounded expected action by [58V](freshnoise-proof.md). Also $E\int |g'|^2=O(1/m)$.

To preserve the leading coefficient use the difference formula $\pi E\mathcal A=\int_0^\infty D_f(t)\,dt/t^2$ with $D_f(t)=E\int|f(s+t)-f(s)|^2\,ds$. For $t<m$, $D_g(t)\le t^2 E\int|g'|^2$ and the triangle contribution integrated over all lags is bounded. The squared triangle inequality with factor two thus costs only $O(1)$ on this short range.

For $m\le t\le n$ compare to a second curve $p$, constant at $\tfrac12\tanh F_i$ in bin $i$ and extended by linear tails of length $n$ from its two endpoint values. This discontinuous comparator is used only at positive separations. The accuracy estimate and bounded triangle correction give $E\|f-p\|_2^2=O(m)$, including tails since $E|b_0|^2=O(m/n)$ and the last endpoint differs by $O(u)$. In the interior, $D_p(t)$ contributes at most $tv$ by the martingale lag sum, interpolating the two neighboring integer lags. Over the tails and pairs crossing a boundary the additional contribution is $O(t^2/n)$. Indeed the tails have slope at most $1/n$, and the expected squared departure within $t$ of either endpoint is $O(t/n)$ by the step variance bound. Thus $D_p(t)=O(t)$ and

$$
D_f(t)\le tv+O(t^2/n+\sqrt{mt}+m).
$$

Integration gives $v\log(n/m)+O(1)$. The remaining $t>n$ integral is bounded by $4 E\|f\|_2^2/n=O(1)$. This proves the matching upper bound. The preamble may use the preloaded plan. The comparison prices a separate recording wave, leaving all other apparatus costs open.
