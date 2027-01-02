# 62L · When the energy of a mark traps the wave

[Index](README.md) · [Prior work and test design](step-protocol.md) · [Program](step.py) · [Data](step-data.csv) · [Time series](step-series.csv) · [Refinement](step-steps.csv) · [Replay](README.md#replay)

A passing wave can leave a bit in a higher energy state. There is a catch. Lifting the bit makes the earlier part of the line act like a well. If that well is deep enough, part of the wave stays trapped. Moving the same bit farther from the start makes the well wider, so even a small lift can matter.

Let $J$ be the hopping energy and $D$ the cost of changing zero to one. The largest $D/J$ allowing the bit to read one with probability tending to unity is **1 on the first link, 0.19806 on the third and 0.05812 on the sixth**. These are properties of a particular line, gate and ready state. The apparatus designer supplies both energy scales.

![The threshold decreases as the memory moves farther away, and the critical gap delays decay of the miss probability](step.png)

## Exact criterion

Keep [62K](marker.md) with the flip $X$ on bond $m\ge1$ and add $D I\otimes|1\rangle\langle1|$, $D\ge0$. Start at site 0 with the memory ready. From each site there is just one allowed bit value in the reachable subspace, zero at $0\le n<m$ and one at $n\ge m$. Both hopping directions preserve this rule. The resulting scalar chain has potential 0 on the first $m$ sites and $D$ thereafter. A failure to read one has probability $\sum_{n<m}|a_n(t)|^2$ in that chain. Total energy is conserved by construction. After subtracting a common energy origin the outgoing band is $[D-2J,D+2J]$.

With $d=D/J$ and time in units $\hbar/J$, the result is
$$
\boxed{\Pr(\text{one at }t)\longrightarrow 1
\quad\Longleftrightarrow\quad d\le 2-2\cos\frac{\pi}{2m+1}.}
$$
The scaled distance law for large $m$ is $\pi^2/(2m+1)^2$.

### Why the finite well decides the infinite problem

Stagger the signs at alternate sites so hopping is negative. Subtract the lower band edge and divide by $J$. The quadratic form, initially on finite sequences with $x_{-1}=0$, is
$$
Q(x)=\sum_{n=0}^\infty |x_n-x_{n-1}|^2-d\sum_{n=0}^{m-1}|x_n|^2.
$$
For fixed first $m$ coordinates the unused tail costs an infimum of zero. Continue the last value by a linear ramp down to zero over $L$ steps, costing $|x_{m-1}|^2/L$. Hence the negative index equals that of the finite form obtained by stopping the first sum at $m-1$. Restriction is injective on any negative subspace and yields the upper bound. A common sufficiently long ramp on a finite negative subspace gives the lower bound.

The free finite matrix has diagonal $2,\ldots,2,1$ and neighboring entries $-1$, including the scalar case $[1]$. Sine vectors $x_n=\sin((n+1)k)$ have $x_{-1}=0$ and satisfy the free right end $x_m=x_{m-1}$ at $k=(2j-1)\pi/(2m+1)$, $1\le j\le m$. Its eigenvalues are $2-2\cos k$. **Count only values strictly below $d$.** At equality the constant continuation of the corresponding eigenvector is bounded but fails to be square summable. The upper edge cannot be exceeded because the potential is at most $D$ and hopping norm is $2J$.

### Why the spectral criterion gives the reading

Here are details that also apply to any finite beginning with the same constant tail and nonzero hopping. The essential spectrum is the tail band by finite-rank perturbation. In scaled units the diagonal tail resolvent $r(z)$ for $(z-H/J)^{-1}$ solves $r=1/(z-d-r)$ with $r\sim1/z$ at infinity. Add each earlier site of potential $v$ in hopping units by $r\mapsto1/(z-v-r)$. On the open band the boundary value from above has strictly negative imaginary part and continues analytically through every interior point on its sheet. The recurrence preserves these properties. Stieltjes inversion gives an absolutely continuous density there. Outside, the algebraic expression has only isolated real poles. At either endpoint a solution on the free tail is constant or linear up to alternating signs, so there is no square-summable edge state. A nonatomic singular measure cannot be supported on the two endpoints. Site zero is cyclic by the second-order recurrence, which also shows every eigenstate has nonzero first coordinate and each eigenvalue is simple.

By the Riemann–Lebesgue lemma the continuous part vanishes in every fixed coordinate. With normalized bound states $b_j$ the long-time **mean** failure is
$$
\sum_j |b_j(0)|^2\sum_{n<m}|b_j(n)|^2 .
$$
Distinct frequencies remove cross terms on averaging. One bound state already gives a positive obstruction. Several can cause persistent oscillations. With no bound states the failure itself goes to zero. This proves both directions, including the first threshold.

## Two wrong shortcuts

* **A band on both sides of the source mean is insufficient.** On bond 1 with $d>1$, direct substitution gives a normalized bound mode proportional to $(-1/d)^n$, eigenenergy $-J/d$, weight $1-d^{-2}$ at the start. The asymptotic miss probability is $(1-d^{-2})^2$. At $d=1.5$ this is $25/81$, even though the outgoing band straddles zero. The [one-site spectral criterion is known](step-protocol.md). Squaring the weight is essential here.
* **A long tail at threshold need not mean trapping.** At $m=d=1$ the staggered eigenfunctions are $\sqrt{2/\pi}\cos((n+1/2)k)$ with energy $1-2\cos k$ in hopping units. The cosine transform gives amplitude $e^{-it}(J_0(2t)+iJ_1(2t))$ at site zero. Thus the failure is $J_0^2+J_1^2\sim1/(\pi t)$, which still vanishes. The subscripts denote Bessel functions.

If a separate static potential drops by $D$ across the same link, it supplies the energy and cancels the well exactly on this subspace. Even a large gap can then work. This changes a physical term. There is no universal bound on all conceivable meters.

## Finite test and scope

Run **python3 -B step.py** here. At time 60 the predicted failure probabilities for $(m,d)$ equal to $(1,1)$ and $(1,1.5)$ are 0.00530 and 0.31102. Half and twice the critical cost at bond 3 give 0.000070 and 0.05383. The full flip Hamiltonian and a scalar tridiagonal diagonalization differ by less than $2\times10^{-13}$ on the final grid. [Shorter tails](step-steps.csv) and the [time series](step-series.csv) expose size and duration errors. The below-band count in the code uses a $10^{-10}$ separation on these fixed examples. The theorem decides equality.

Use fresh launches and read the bit once. Calibrate the two energies, sign and strength of the hop, idle potential, flight time, loss and any wave reflected from the far end. At the [specified four settings](step-protocol.md) the simultaneous sampling bound is $8e^{-12.5}$ at 0.025 for 10,000 binary trials each. Reject the finite implementation for an absolute error above 0.030 only if all biases together are below 0.005 per setting. The single probe at bond 3 has limited resolution close to threshold. These controls test a deliberately engineered energy step. Standard quantum mechanics and an ordinary wave equation on the corresponding line predict all the same populations. A positive gap is an energy, with no derivation of a universal unit of action.
