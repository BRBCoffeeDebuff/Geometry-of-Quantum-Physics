# 59S · A bound from silent action and early reports

[Reader](silentbudget.md) · [Checks](silentbudget-check.md) · [Literature and protocol](silentbudget-protocol.md)

### What must be measured

Use the finite autonomous [59Q instrument](selftimer-proof.md) with exact path marks. Rescale time to $[0,1]$ and multiply $H_i,D_i$ by the original duration. Let $Q(t)=\int_0^t\bar g$ count all early declarations per launch and let $q=Q(1)$. Define
$$
\mathcal E=\frac1m\sum_i\int_0^1\langle y_i(t),H_i y_i(t)\rangle dt,\qquad
B=1+\mathcal E+q/2 .
$$
Here $\mathcal E$ is time-integrated excitation in angular units, an action divided by $\hbar$ in the usual convention. It includes survival probability. If the Hamiltonian depends on path use the corresponding block diagonal energy measurement. The additive 1 simplifies the small-window estimate. There is no upper bound on the starting energy or starting rate.

For $t_j=2^{-j}$ and any finite $J\ge1$, put $\eta=\int_0^1 e_U(t)\,dt$. Then
$$
V\le Q(2^{-J})+\sum_{j=1}^J
\min\left\{Q(2t_j)-Q(t_j),\
6\sqrt2\,[B Q(2t_j)]^{1/3}(\eta/t_j)^{1/6}\right\}. \tag{1}
$$
The first term covers the entire earliest interval. All other terms need only endpoint counts, energy and the check on recombination. One can multiply each bare interval mass including the first by $1-1/m$ by the pointwise simplex bound. The numerical table keeps the simpler version (1).

### Restart the contraction

Fix $t=t_j$, $P=Q(2t)$. On some $r\in[t/4,t/2]$ the mean of $M_i(r)=\langle y_i(r),(H_i+D_i/2)y_i(r)\rangle$ is at most $4B/t$. Indeed its integral over the whole run is $\mathcal E+q/2$. No state preparation at $r$ is required. For $0\le u\le h\le t/2$ compare jump amplitudes at $v$ and $v-u$ over $t\le v\le 2t$. They are outputs of the same contraction for durations $v-u-r$, with inputs $S_i(u)y_i(r)$ and $y_i(r)$. By the [59Q displacement bound](selftimer-proof.md) and contraction to all jump amplitudes, the path-averaged integrated squared difference is at most $18Bu/t$.

Each amplitude has integrated squared norm on its interval at most the corresponding path's event mass up to $2t$, of mean $P$. Cauchy–Schwarz on paths and times bounds the mean integrated absolute density difference by $2\sqrt{18PBu/t}$. This dominates the half-summed difference after subtracting the path average. Average over $u$ to get $4\sqrt{2PBh/t}$.

As in [59M](timeblur-proof.md), the signed densities smoothed over past shifts are differences of cumulative errors divided by $h$. Both cumulative integrals needed here are within $[t/2,2t]$. The [59L](firstlabel-proof.md) projection estimate and Cauchy–Schwarz bound their contribution by $2\sqrt{2t\eta}/h$. Hence the interval cost is at most
$$
2\sqrt{2t\eta}/h+4\sqrt{2PBh/t}.
$$
Take $h=t^{2/3}(\eta/(BP))^{1/3}$ when $0<h\le t/2$. This yields (1). When larger, $\eta> BPt/8$, so the proposed power bound exceeds $6\sqrt{BP}\ge P$. Use the interval mass. Zero mass and zero error follow directly or by taking a limit. Sum the disjoint intervals.

### Consequences and sharp example

If $\mathcal E$ is uniformly bounded and the early probability can be made uniformly small along a sequence, first take $\eta\to0$ at fixed $J$, then increase $J$. Thus $V\to0$. It suffices that $\lim_{t\downarrow0}\limsup Q(t)=0$ along the sequence. If $Q(t)\le Ct^\beta$ with $\beta>1/2$, the power terms sum as a geometric series with ratio $2^{-(2\beta-1)/6}$, giving $V=O(\eta^{1/6})$ at bounded $C,B$. No necessity claim for that threshold.

For [59Q](selftimer-proof.md) with $\gamma=1$, $a=n^{-1/2}$, $\omega=2\pi n$ and $J_0=1-e^{-1}$, substitution of the two silent vectors gives
$$
Q(t)=1-e^{-t}\big[1+2(\nu a/\omega)^2(1-\cos\omega t)\big]\le t,\qquad
\mathcal E=J_0\left[\nu/2+\omega a^2+
\frac{\nu^2a^2(\nu+\omega)}{1+\omega^2}\right].
$$
The cross term comes from the imaginary off-diagonal in $H_s$. In particular a uniform integrated budget holds and the sixth root is sharp even at $\beta=1$. At fixed $a=1/2$ the early envelope still holds, but the budget diverges. The scalar rates $k,2k$ have zero energy and violate uniform early tightness. [59R](hiddenstart-proof.md) passes early tightness in the sequence sense but its silent energy diverges.

To see the gain over the launch test, take an orthogonal direct sum with the scalar fast clocks of weight $1/n$ and rates $n^4,2n^4$. Both arms start with the same weights. The initial mean rate diverges as $3n^3/2$ while $Q(t)\le t+1/n$. Orthogonality adds the energy and miss contributions with their weights. Timing discrepancy changes by at most $1/n$ by convexity and the triangle inequality. The finite-window argument still works.
