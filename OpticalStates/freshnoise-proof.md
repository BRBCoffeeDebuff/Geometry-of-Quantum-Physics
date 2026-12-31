# 58V · A two-score bound from many separations

[Reader](freshnoise.md) · [Checks](freshnoise-check.md) · [Literature and protocol](freshnoise-protocol.md)

### Setting and observations

Use $n$ probes and $n$ exact writing bins as in [58S](recordedge-proof.md). Put $X_i=2Z_i-1$ for actual share $Z_i$ and use signs $S_i=\pm1$ of contrast $c>0$. The freshness hypothesis is

$$
E[S_i\mid S_{<i},X_{\le i}]=cX_i .
$$

This includes earlier physical amounts. The weaker condition only given earlier signs and $X_i$ will be tested below. An interrupted run has the same state up to an independent switch. Its signed phase response $Y_i$ satisfies $Y_i^2\le1-X_i^2$. With a real two-arm field this is the in-phase component of the normalized fringe.

Draw $0\le k\le i<j<n$ with probability $1/[W(j-k+1)^2]$, where $W=\sum_{r=1}^{n-1}r(n-r)/(r+1)^2$. On complete launches estimate $R=E S_iS_j$ averaged over this drawing. On separate launches choose $i$ or $j$ fairly from the same scheme and estimate mean signed contrast $V$. All expectations include the random indices. Let the primitive of a separate recording field have bin means $HX_i/2$.

### Bound

The innovations $\eta_i=S_i-cX_i$ are orthogonal across time, have second moments at most one and are orthogonal to $X_k$ for $k\le i$. For each triple,

$$
E[\eta_i(X_j-X_k)]=E[S_iS_j]/c-c E[X_iX_j].
$$

Here the fresh response at $j$ gives the first term. The triple average of $E X_iX_j$ is at most the mean of the two second moments and hence at most $1-V^2$. Sum the identity over $i$ first. The second moment of $\sum_{k\le i<j}\eta_i$ is at most $j-k$. Apply Cauchy–Schwarz to the remaining weighted sum over $k,j$ and launches,

$$
W[R/c-c(1-V^2)]_+\le
\sqrt W\left(\sum_{k<j}\frac{E(X_j-X_k)^2}{(j-k+1)^2}\right)^{1/2}.
$$

The bin rectangle argument gives the optical bound

$$
\boxed{E\mathcal A/H^2\ge\frac{W}{4\pi c^2}[R-c^2(1-V^2)]_+^2.}
$$

It uses no specified posterior or full record law. The reference diagonal probes and a fixed unknown binary occupation both give $R=c^2$. The positive square-root quantum instrument gives phase response $\gamma^i$ at index $i$, $\gamma=e^{-\lambda/n}$, $c^2=1-\gamma^2$. Since $W=n\log n+O(n)$, any contrast bounded below by a positive constant at the reference correlations forces at least logarithmic growth. The conclusion persists when $R/c^2$ falls below 1 by less than $V^2$ with a fixed margin. Absolute correlation accuracy has to improve with resolution. No optimal coefficient is asserted.

### Exact law with memory

First draw a fair sign $B$ and, independently given it, all $S_i$ with means $cB$. Set $X_0=0$ and for $i\ge1$ put

$$
X_i=E[B\mid S_{\ne i}]=\tanh\left(u\sum_{j\ne i}S_j\right),
\qquad u=\operatorname{atanh}c.
$$

Conditional on every other sign $E S_i=cX_i$, so conditioning only on the earlier signs and $X_i$ works. At the initial time the sign is fair. Earlier amounts can depend on $S_i$. In particular the innovations need not be orthogonal to those amounts. With aligned phases $E Y_i=\gamma^{n-1}$ for $i>0$ by the likelihood product. This remains positive.

One explicit writing wave uses $X_*=\tanh(u\sum S_j)$ as an initial hidden parameter. In bin units and at $H=1$ write a plateau of height $X_*/2$ throughout the record with linear ramps of length $n$ before and after. This preamble is allowed for the auxiliary field. It does not prescribe the initial monitored share. Correct each bin with a triangle of mean $d_i=(X_i-X_*)/2$, zero at both edges and twice the mean at its midpoint. Then $\sum d_i^2\le(1+nu^2)/4$. The Fourier Cauchy inequality $\mathcal A\le\|f\|_2\|f'\|_2$ bounds the plateau with ramps by $\sqrt{10/3}/4$ and all corrections together by $8\sum d_i^2/\sqrt3$. The cost of the sum is at most twice the sum of the two costs. Since $nu^2$ stays bounded for fixed $\lambda$, the action is bounded on every launch. The auxiliary energy can grow.

This classical example satisfies all reported probabilities and retains a fixed positive fringe while violating the stronger freshness assumption. The argument extrapolates neither to other quantum instruments nor to arbitrary changes of what is written.
