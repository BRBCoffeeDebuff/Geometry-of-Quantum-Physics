# 89M · Where a wave starts matters

[Index](README.md) · [Prior work and test design](laterow-protocol.md) · [Program](laterow.py) · [Data](laterow-data.csv) · [Windows](laterow-paths.csv) · [Finite search](laterow-search.csv) · [Checks](laterow-trials.csv) · [Budget](laterow-budget.csv) · [Replay](README.md#replay)

Start a wave at one end of a chain. Now repeat from the middle. Read its position at a randomly chosen time between zero and the maximum wait. Does doubling the maximum wait guarantee the same accuracy rule on longer chains, wherever the wave starts?

**The endpoint has a stronger guarantee.** Each long-wavelength mode barely moves at the end of the chain. The middle feels those modes strongly. At some very late times their errors can add together. A bound with one constant times chain length divided by wait works at the end. Applied to all starting sites it needs a factor growing as the logarithm of the chain length in the worst case.

![Scaled cosine supremum at the center increases logarithmically. Ordinary observation windows show shrinking errors at both starts.](laterow.png)

The left plot is a mathematical supremum. It does not predict that the worst times are easy to reach. The right plot shows actual time windows. The [finite-time energy test](walksplit.md) remains valid. It requires a fixed amount of sensitivity, and has a separate proof. The [earlier clock application](laterow-protocol.md) uses the endpoint where the stronger guarantee holds.

## What is being corrected

Use a path with $n=m-1$ sites, adjacency generator in link units and start $c$. Let $P_W(c,\cdot)$ average its position probabilities over a uniform wait from zero to $W>0$. Define
$D_c(W)=\sum_b|P_W(c,b)-P_\infty(c,b)|$, twice the total variation distance. Reversing the sign of real adjacency leaves the probabilities unchanged.

The [two public versions of Lemma 1, Eq. A8](laterow-protocol.md) state a bound of order $n/W$ for a position basis start. A bound with a constant independent of $n,c,W$ is false. A constant allowed to depend arbitrarily on the path is a different claim. Here are explicit replacements, writing $H_m=\sum_{h=1}^m 1/h$.

* At either endpoint $D_c(W)\le 2(1+\sqrt2)m/W$.
* At any site $D_c(W)\le 2\sqrt2\, H_m m/W$. One can also take the minimum with 2 and, for $W\ge m$, the [bound depending on $W/m$ only](walksplit.md).
* For $m=2^a\ge8$ at the center, $\limsup_{W\to\infty}(W/m)D_{m/2}(W)\ge H_{m/4-1}/(2\pi^2)$. Thus the logarithm in the worst uniform coefficient has the right order. The actual probability error still tends to zero at any fixed length.

## A bounded reading that exposes slow errors

Measure one number for the output site $b$, namely $f(b)=\cos(2\pi b/m)$. Its mean error $F(W)$ from the infinite average satisfies $|F(W)|\le D_c(W)$. The eigenvectors and angular rates are

$$
v_k(b)=\sqrt{2/m}\sin(k\pi b/m),\qquad
\lambda_k=2\cos(k\pi/m),\qquad 1\le k<m.
$$

Multiplication by $f$ takes $v_k$ to $(v_{k-2}+v_{k+2})/2$, with the sine continued to the boundary. The reflected terms at $k=1,m-1$ are diagonal and drop out when subtracting the limiting average. Terms with index 0 or $m$ vanish. For $c=m/2$ only odd indices enter, and neighboring odd indices have product $-2/m$ at the start. Combining both orders of each pair gives

$$
F(W)=-\frac2m\sum_{k=1,3,\ldots,m-3}
\frac{\sin(W\Delta_k)}{W\Delta_k},
\qquad
\Delta_k=\lambda_k-\lambda_{k+2}
=4\sin(\pi/m)\sin((k+1)\pi/m).
$$

Can the sine terms come arbitrarily close to one **simultaneously**? For the powers of two above they can. Set the target angle of mode $k$ to $(m/2-k)\pi/4$. It is zero at the zero eigenvalue and opposite for indices $k$ and $m-k$. The positive eigenvalues are rationally independent by the [known path transfer argument](laterow-protocol.md). For completeness, with $\zeta=e^{i\pi/m}$, its minimal polynomial is $z^m+1$ for these $m$. Since $\lambda_k=\zeta^k-\zeta^{m-k}$ for $1\le k<m/2$, a nonzero rational linear relation would give a nonzero polynomial of degree below $m$ vanishing at $\zeta$. Kronecker's continuous flow theorem now gives arbitrarily late waits approaching all the specified phases modulo $2\pi$. Successive odd targets differ by $\pi/2$.

Thus the triangle bound on the scaled cosine error is exact as a supremum and a late-time limit superior,

$$
\limsup_{W\to\infty}\frac{W}{m}|F(W)|
=\frac{1}{2m^2\sin(\pi/m)}
\sum_{r=1}^{m/2-1}\frac{1}{\sin(2\pi r/m)}
=\frac{\log m}{2\pi^2}+O(1).
$$

Reflect the sum at its midpoint. On $0<u\le\pi/2$, $1/\sin u\ge1/u$ and the difference from $1/u$ is bounded. This gives the stated harmonic lower bound and leading coefficient. It disproves a uniform inverse-time estimate with a size-independent prefactor for arbitrary starts. It gives no efficient recurrence time. The arithmetic ingredient is classical. The test here uses it to add errors of an averaged position reading.

**A failed extension.** At $m=12$, $\lambda_1-\lambda_5=\lambda_3$. The ramp violates that relation modulo $2\pi$. Even an alternative alignment of all the sines to $+1$ would require angles of modes $5,3,1$ congruent modulo $\pi$ to $\pi/4,3\pi/4,5\pi/4$ respectively by mirror symmetry and the successive differences. This violates the same relation. Negating the angles also rules out all $-1$. A sum of absolute values alone would overpredict sensitivity here.

## Upper bounds and the endpoint repair

As in [89L](walksplit.md), expand the row discrepancy as $m^{-1}\sum_{j=1}^m b_j\cos(\pi jb/m)$ at site $b$. Cosine orthogonality and Cauchy–Schwarz give $D_c(W)\le\|b_\cdot\|_2$. The two cosine indices for a pair $k\ne l$ are $p=|k-l|$, $q=\min(k+l,2m-k-l)$ with $p<q$. Each unordered index pair $p,q$ has at most four ordered preimages. Each contributes to those coefficients with magnitude at most

$$
\frac{|v_k(c)v_l(c)|}{W|\lambda_k-\lambda_l|}.
$$

Using $|v_k(c)v_l(c)|\le2/m$ and $|\lambda_k-\lambda_l|\ge4pq/m^2$ gives $|b_j|\le2m H_m/(Wj)$. Summing squares and using $\sum j^{-2}<2$ proves the general upper estimate.

For $c=1$ or $m-1$, the product of the two site sines is bounded by $\sin^2(\pi q/(2m))$ using the difference of two squares formula. One factor cancels the small sine in the gap. In detail,

$$
\frac{|v_k(c)v_l(c)|}{|\lambda_k-\lambda_l|}
\le\frac{\sin(\pi q/(2m))}{2m\sin(\pi p/(2m))}
\le\frac1{2p}.
$$

Summing separately over partners smaller and larger than $j$ gives
$|b_j|\le(2/W)(H_{j-1}+(m-j)/j)$ with $H_0=0$. Since $H_{j-1}^2\le2(j-1)$, the first sequence has norm at most $m$. The second has norm at most $\sqrt2 m$. This proves the endpoint result at **all** positive durations. In particular no change to the endpoint clock's linear-time scaling is needed.

## Reproduction and a small experiment

Run **python3 -B LocalExchange/laterow.py** in the [pinned environment](README.md#replay). No random seed is used. Full numerical eigensystems and the reduced cosine sum agree within $10^{-10}$ on four window ratios and seven sizes. Direct matrix exponentials integrated with 256 quadrature nodes agree within $10^{-9}$ for $m=8,12,16$. Order 16 failed by up to 0.0883. Deliberately breaking the opposite-phase constraint or using the ramp at $m=12$ fails the compatibility checks. The [size table](laterow-data.csv) evaluates the exact supremum through $m=262144$, where its scaled value is 0.60332. No physical wait was inferred from that table.

For an explicit finite search the script fixes the central gap's sine at one and scans its first 65,536 cycles, also retaining the best results from prefixes of 64 and 4,096. It verifies the selected times with 46-digit arithmetic and the full measured row. For $m=8,16,32,64$ the best scaled errors found reach about 100%, 99.93%, 92.95% and 78.24% of the corresponding supremum. The last two miss 99%. The $m=12$ control reaches 83.97% of the formal absolute sum. These are deterministic searches with a restricted choice of times. They do not sample a probability of recurrence.

A modest analogue uses seven coupled modes, launch at site 4, and a uniform wait up to $W=42.07305827$. Read the normalized output powers or each resolved site, including lost-trial accounting, then form the cosine average. Its predicted difference from the computed long-time reference is $-0.0148603$. For a single independent confirmation with bounded scores in $[-1,1]$, 133,639 launches give a two-sided Hoeffding half-width of 0.007431 at 95% confidence. Require a separate absolute 0.001 allowance for link variation, loss, timing error and baseline uncertainty. Reject this calibrated prediction if the observed difference misses it by more than 0.008431. Select the window before collecting data. Searching the measured results would require a new test or multiplicity correction. Chasing a better scaled maximum at $W=48559.49$ shrinks the physical signal to about 0.0000129 and raises the half-signal count to roughly 178 billion before systematic errors.

**Decision.** The uniform version fails. The endpoint version survives with an explicit constant. A few ordinary waits would never establish the all-time bound. This resolves the timing issue needed for the exchange test. Ordinary coherent wave theory gives the same kernel and conventional quantum mechanics uses the same position probabilities. There is no evidence here for a different propagation law.
