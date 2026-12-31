# 58U · A uniform cutoff for the action of a causal recording

[Reader](softrecording.md) · [Checks](softrecording-check.md) · [Literature and protocol](softrecording-protocol.md)

Fix $\lambda>0$, total observation time $D$, height scale $H\ne0$ and the experiment of [58S](recordedge-proof.md). $P_i$ is the initial-half posterior before sign $i=0,\ldots,n-1$. The sign contrast is $c=\sqrt{1-e^{-2\lambda/n}}$. The bin averages of the field primitive $f$ are $H(M_i-1/2)$. Impose

$$
\frac1n\sum_i E(M_i-P_i)^2\le\rho^2,\qquad 0\le\rho\le1/2.
$$

Let $v_i=\operatorname{Var}P_i$ and $v=v_{n-1}$. For $n\ge2$, allowing arbitrary finite energy extensions outside the interval,

$$
\boxed{\inf E\mathcal A(f)/H^2=
\frac{v}{\pi}\log\frac{n}{\max(1,n\rho^2)}+O_\lambda(1).}
$$

The bounded error is uniform in $n,\rho$. The same statement holds with or without access to future signs. The upper bound includes an erasure tail. The infimum is over recordings, with the physical state and the report law fixed.

### Each time separation gives its own inequality

Let $D_r=\sum_{i<n-r}E(P_{i+r}-P_i)^2=\sum_{i<n-r}(v_{i+r}-v_i)$. The second equality follows from the martingale property. Use the [rectangle bound](recordedge-proof.md) and apply the reverse triangle inequality at each lag **before** summation,

$$
E\mathcal A/H^2\ \ge\ \frac1\pi\sum_{r=1}^{n-1}
\frac{[\sqrt{D_r}-2\sqrt n\,\rho]_+^2}{(r+1)^2}.
$$

Indeed each end of the pair has root summed squared error at most $\sqrt n\,\rho$. From the bounded step variance in 58S, $D_r=rv+O_\lambda(r^2/n)$ and $D_r\le rv$. For $b=\max(1,\lceil n\rho^2\rceil)$ keep $r\ge b$. Relative to the error-free sum over these lags the loss is at most $4\sqrt n\,\rho\sum_{r\ge b}\sqrt{rv}/[\pi(r+1)^2]=O(1)$. Summing the main term gives the quoted logarithm. A single triangle inequality for the whole sum would lose the bounded remainder.

### A recorder using only earlier reports

For now set $H=1$ and measure time in bins. If $\sum_i v_i/n\le\rho^2$, zero trace works. Otherwise put $m=\min(n,\lfloor3n\rho^2/v\rfloor)$. For $m=0$ use [58S's exact pulse](recordedge-proof.md). For $m\ge1$ a unit pulse $g$ rises linearly from 0 to 1 over $m$ bins, holds until time $n$, then falls linearly to zero at $2n$. Starting at each $j=1,\ldots,n-1$, superpose the pulse multiplied by $P_j-P_{j-1}$. The first bin requires no signal. Orthogonality of distinct changes in expectation gives the exact mean square error

$$
\frac1n\sum_{k=0}^{m-1}\left(1-\frac{k+1/2}{m}\right)^2 v_{n-1-k}
\le\frac{v}{n}\left(\frac m3-\frac1{12m}\right)\le\rho^2.
$$

The sum of all quadratic costs in expectation is $v$ times the single-pulse cost. The two slopes have integrals $+1,-1$. In the logarithmic kernel of 58S their self terms inside the integral are $\log m+O(1)$ and $\log n+O(1)$, and their two mixed terms give $-2\log n+O(1)$. After scaling by $n$, the mixed average of $\log|x-y|$ over $[0,m/n]\times[1,2]$ stays bounded even at contact, by integrability at the corner. Thus $E\mathcal A/H^2=(v/\pi)\log(n/m)+O(1)$. Since $v$ stays bounded away from zero for fixed positive $\lambda$ (58S), this gives the upper bound, including the integer rounding and exact fallback. A zero trace when feasible also satisfies the upper bound.

In physical units mean energy for this ramp construction is $H^2 v(n/m+1)/D$. For fixed positive $\rho$ it stays bounded, including the finitely many exact fallbacks. When $\lambda=0$ no signal is needed. If $\rho$ tends to zero as $n$ grows, the action infimum diverges. Setting $\rho$ proportional to $n^{-\alpha}$ retains a fraction $\min(2\alpha,1)$ of the leading logarithm for $\alpha>0$.

### Scope of the result

An upper bound on the **observed leakage** in [58T](edgecheck-proof.md) can be converted into an error allowance for a lower bound. Smoothing the recording does not construct an alternative hidden physical share history obeying the same calibrated probe law. That stronger problem remains separate.
