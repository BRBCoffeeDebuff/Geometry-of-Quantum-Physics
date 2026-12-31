# 58S · Least mean action for a sequence of bin averages

[Reader](recordedge.md) · [Checks](recordedge-check.md) · [Literature and protocol](recordedge-protocol.md)

### 1. When the recorded amount is forced

Use the balanced experiment in [58R](weakcurrent-proof.md). There are $n$ equal time bins of length $h=D/n$. Before the next probe in bin $i=0,\ldots,n-1$ let $P_i$ denote the binary posterior from the first $i$ signs. Assume the **full** reference report law, calibrated affine response conditional on history and amount $Z_i$, and the same state at the independent phase switch. Since the next sign has nonzero slope,

$$
E[Z_i\mid\text{prefix}]=P_i.
$$

For $\phi(z)=2\sqrt{z(1-z)}$, the highest possible average signed fringe is $V_*=\sum_i E\phi(P_i)/n=\sum_i\gamma^i/n$. Indeed $\phi''\le-4$ in the interior, so the measured $V$ satisfies

$$
\frac2n\sum_i E(Z_i-P_i)^2\le V_*-V.
$$

At endpoint conditional means the share is already fixed. Ideal contrast forces $Z_i=P_i$ on the continued histories, including at each individual bin. The two scores of 58R alone do not give this identification.

### 2. The additional physical premise

Take another traveling recording channel with field $v=f'$ normalized to power $v^2$. Require the **bin averages** of its primitive $f$ to be $H(Z_i-1/2)$ for a fixed nonzero $H$ with units of square root of action. The field may be signed and the primitive may overshoot. Outside the bins it is free, subject to finite energy and action. For ideal records set $v_i=\operatorname{Var}(P_i)$. Then

$$
\inf E\mathcal A(f)/H^2=\frac{v_{n-1}}{\pi}\log n+O_\lambda(1),\qquad
\frac nD v_{n-1}\le\inf E\int |f'|^2/H^2\le\frac{5n+1}{D}v_{n-1}.
$$

The two infima may use different fields. The upper example allows an erasure tail outside the measurement interval. These are wave costs, distinct from signed mechanical action and from a stochastic likelihood.

### 3. Lower bounds for any trace

Write lengths in bins. The [boundary identity](../ActionScale/boundary-proof.md) is $\mathcal A=(2\pi)^{-1}\iint |f(t)-f(s)|^2/(t-s)^2\,dt\,ds$. Separate pairs of bins $r$ apart. Their distance is at most $r+1$. Jensen's inequality on each rectangle and martingale orthogonality give

$$
E\mathcal A/H^2\ge L_1,\qquad
L_b=\frac1\pi\sum_{r=b}^{n-1}\frac{\sum_{i=0}^{n-r-1}(v_{i+r}-v_i)}{(r+1)^2}.
$$

The numerator is the last $r$ variances summed minus the first $r$. With $c=\sqrt{1-e^{-2\lambda/n}}$, binary updating changes the posterior by at most $c/[2(1-c)]$ for $c<1$. Thus $0\le v_{i+1}-v_i\le C_\lambda/n$. The numerator differs from $r v_{n-1}$ by $O_\lambda(r^2/n)$, uniformly. Summation yields $L_1=v_{n-1}\log(n)/\pi+O_\lambda(1)$.

The coefficient stays positive. From the fair-walk formula in 58R,

$$
v_{n-1}\to [1-e^{-\lambda}E\operatorname{sech}(\sqrt{2\lambda}\,G)]/4>0
$$

for standard normal $G$ and $\lambda>0$. For energy, express each adjacent bin difference as an average of length-$h$ changes. Jensen and Cauchy–Schwarz give the sum of squared differences at most $h\int |f'|^2$, since the shifted intervals are disjoint for each common offset. The expected sum equals $H^2 v_{n-1}$.

### 4. One causal trace achieving the leading term

In bin units let $g$ start at zero, rise linearly to $3/2$ at $1/2$, reach 1 at time 1, hold until $n$, and fall linearly to zero at $2n$. Its first bin mean is 1. Write

$$
f(t)=H\sum_{j=1}^{n-1}(P_j-P_{j-1})\,g(t/h-j).
$$

Its bin averages telescope. The changes have zero pairwise inner products in expectation by the martingale property. No independence is needed. Both expected quadratic costs therefore equal $H^2v_{n-1}$ times the corresponding cost of a single pulse. The energy of the rescaled pulse is $(5+1/n)/h$.

For the action use $\mathcal A(g)=-\pi^{-1}\iint g'(x)g'(y)\log|x-y|\,dx\,dy$, from Fourier inversion with the constant removed by zero total derivative, or two integrations by parts of the difference formula. The initial derivative has integral 1 on a fixed interval. The final slope integrates to $-1$ on $[n,2n]$. Its self term inside the integral is $\log n+O(1)$, the two mixed terms total $-2\log n+O(1)$ and the initial term is fixed. This proves the matching leading term. The calculation uses no extra spatial propagation coordinate.

### 5. Error and counterexamples

If $V_*-V\le\epsilon$ with exact label law and calibration, replace $L_1$ by the maximum over $1\le b<n$ of

$$
\left[\sqrt{L_b}-\sqrt{2n\epsilon/(\pi b)}\right]_+^2.
$$

In the weighted pair norm the squared differences of $Z-P$ sum at each lag to at most $4\sum_i E|Z_i-P_i|^2$. Sum the tail using $\sum_{r\ge b}(r+1)^{-2}\le1/b$ and apply the reverse triangle inequality. A further root mean square writing error $\rho$ in normalized bin units adds $2\rho\sqrt{n/(\pi b)}$ to the subtracted term. A fixed positive tolerance need not certify a divergence. If $\epsilon$ tends to zero and writing is exact, choosing $b=\max(1,\lceil n\epsilon\rceil)$ still proves growth.

For point values alone, put disjoint half disks of radius $R$ around the sampled boundary points. In each use a constant height $a$ inside radius $\eta$, then $a\log(R/r)/\log(R/\eta)$ out to $R$, zero beyond. Its Dirichlet integral is $\pi a^2/\log(R/\eta)$. Add the finitely many trial fillings and take $\eta$ to zero. The harmonic minimum is no higher. Edge derivatives can become arbitrarily large. Finally $H=0$ encodes nothing, and shrinking $H$ with resolution removes the fixed-scale action obstruction. The ordinary quantum record carries no automatic physical height calibration.
