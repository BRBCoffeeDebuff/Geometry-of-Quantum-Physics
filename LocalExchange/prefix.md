# 62N · What an endless row can remember

[Index](README.md) · [Prior work and test design](prefix-protocol.md) · [Program](prefix.py) · [Data](prefix-data.csv) · [Thresholds](prefix-limit.csv) · [Shooting](prefix-steps.csv) · [Checks](prefix-checks.csv) · [Replay](README.md#replay)

Imagine an endless row of bits. Each one costs a little less to flip than the previous one. Can every group we choose in advance eventually report the passage, with finite energy available? **Yes.** Can the whole infinite row finish at any finite time? **No.**

One example has total cost one quarter of a hopping energy. The first bit costs three quarters of that budget. After $n$ bits, the remaining cost is just the original budget divided by $(n+1)^2$. No bit is free. The example requires an infinite ready array, unbounded waiting time for ever larger groups and bits with arbitrarily small gaps. These are serious physical assumptions.

![Thresholds of devices cut off at finite lengths decrease slowly toward a quarter, while time-60 readings of only eight bits can miss the distinction](prefix.png)

## From separate finite devices to one infinite device

Let $d_j\ge0$ be the gap in hopping units on bond $j\ge1$ and let $\sum_j d_j=S<\infty$. Each bond flips its own bit in either direction. Use the Hilbert space spanned by finite subsets of set bits, completed in square norm, and tensor with the half-line position. The ready state is the empty subset. The bit energy is a bounded diagonal operator of norm at most $S$ in these units. Forward hopping with the appropriate unitary on each bond is an isometry, so the full Hamiltonian is bounded self-adjoint with norm at most $2+S$.

As in [62M](stairs.md) the reachable states have exactly the first $n$ marks set at position $n$. At $i=n+1$, subtract $S$ from the diagonal to obtain potential $-w_i$, where $w_i=\sum_{j\ge i}d_j$. The hopping is one. Consider three statements.

1. In the infinite device, every fixed finite group reads all ones with probability tending to one.
2. For every finitely supported complex sequence with $x_0=0$,
$$
\sum_{i\ge1}|x_i-x_{i-1}|^2\ge\sum_{i\ge1}w_i|x_i|^2 .
$$
3. For every $M$, the device charging only the first $M$ bits with all later costs zero passes [62M](stairs.md).

**They are equivalent.** Statement 2 is exactly absence of spectrum below $-2$ by staggering signs and shifting by 2. The top cannot exceed 2 since the potential is nonpositive. By [Damanik and Killip, Theorem 1](prefix-protocol.md) the resulting half-line spectral measure is purely absolutely continuous. The Fourier transform of each fixed coordinate tends to zero, giving 1. Conversely a failed inequality gives spectrum below the band. Since $w_i\to0$, the diagonal perturbation is compact, so there is an isolated eigenvalue with nonzero weight at the first site by the recurrence. The [random delay bound](trapped.md) prevents that site from emptying permanently. Even bit one fails. For 2 versus 3, truncate the sum defining $w_i$ at $M$. The resulting weights increase to $w_i$ and the form inequalities pass both ways on every finite test vector. In particular **a failure has a finite witness**, though it need not occur in the first few devices.

## A sharp example from a known inequality

Set $w_i=c/i^2$, so $d_j=c(j^{-2}-(j+1)^{-2})$ and $S=c$. The discrete Hardy constant gives
$$
\boxed{\text{every fixed group succeeds in the limit}\quad\Longleftrightarrow\quad 0\le c\le1/4.}
$$
For a short proof take $u_i=\sqrt i$. Expanding squares gives the form of the first differences minus $\sum_i h_i|x_i|^2$ as
$$
\sum_{i\ge1}u_i u_{i+1}|x_i/u_i-x_{i+1}/u_{i+1}|^2,\qquad
h_i=2-\sqrt{1-1/i}-\sqrt{1+1/i}.
$$
The binomial series gives $h_i\ge1/(4i^2)$, including $i=1$ by continuity. For sharpness take $x_i=\sqrt i$ up to $L$, then decrease linearly to zero over another $L$ steps. The difference energy is $\tfrac14\log L+O(1)$ and the inverse-square weighted norm squared is at least $\log L+O(1)$. This disproves every larger coefficient. The [prior spectral theorem](prefix-protocol.md) gives even infinitely many trapped levels above criticality. Finite total energy alone is insufficient.

**Order of limits.** Write $F_M(t)$ for the probability of seeing the first $M$ bits all set in the infinite device. In the successful regime
$$
\lim_{M\to\infty}\lim_{t\to\infty} F_M(t)=1,\qquad
\lim_{t\to\infty}\lim_{M\to\infty} F_M(t)=0.
$$
The second equality uses the square-summable position tail at every finite time. No vector in this ready sector represents an all-ones configuration. The expected stored energy still tends to $S$ by summability and the fixed-bit limits. There is no convergence to an all-set vector in norm.

## Finite checks and their limits

Run **python3 -B prefix.py** here. The finite critical coefficient still exceeds 0.2939 at length 65,536. For $c=0.5,1,2$ the first failing lengths are respectively 19, 2 and 1. [Tridiagonal eigenvalues](prefix-steps.csv) agree with zero-energy shooting. Starting at $x_0=0,x_1=1$, the next slope equals the previous slope minus the current weight times $x_i$. A first negative slope makes the corresponding free-end prefix form negative on this vector by summation by parts, and constant continuation preserves the failure. If all slopes are nonnegative the positive solution gives a nonnegative square expansion with the final slope as boundary term. The two adjacent pass/fail checks use exact rational arithmetic. [Critical values](prefix-limit.csv) are numerical bisections.

At time 60 the chance of a missing mark among the first eight for $c=0.25,0.5,1,2$ is respectively 0.000500, 0.004273, 0.208702, 0.654100. [Cutoffs](prefix-checks.csv) compare changing the reflecting wall with changing the number of active gaps. A 384-site scalar chain agrees with a direct sparse exponential within $10^{-8}$ and a free-chain control agrees with Bessel propagation. No simulated sample noise is involved.

The [proposed finite test](prefix-protocol.md) uses 10,000 trials per setting and a joint read of the first eight on fresh preparations. Reject any discrepancy above 0.030 if the combined timing, readout, heating, loss and potential calibration biases are bounded by 0.005. The joint sampling risk is at most $8e^{-12.5}$. This cannot resolve the first two predictions from each other. A deliberately flattened far potential or a finite wave array is a test of the corresponding finite comparator. No finite experiment establishes an infinite limit.

At any fixed positive temperature, an independent bit initialized from its Gibbs state has excitation probability approaching one half as its gap goes to zero. The ready array and isolation from thermal errors therefore carry a resource omitted from the finite energy sum. A fixed nonzero spacing is already excluded by summability. The model uses built-in two-state systems and the standard probability rule throughout.
