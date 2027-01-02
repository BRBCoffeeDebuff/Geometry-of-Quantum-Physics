# 92S · When accidental marks can restore agreement

[Index](README.md) · [Prior work and test design](totaldark-protocol.md) · [Program](totaldark.py) · [Data](totaldark-data.csv) · [Parents](totaldark-parents.csv) · [Power](totaldark-power.csv) · [Replay](README.md#replay)

**Can accidental flashes actually make two explanations agree?** Suppose half the stations are active. Each incoming photon has a .75 chance of reaching a live gate. The source supplies vacuum or two photons equally often. A fixed list of yes answers fails in the large array without background. Allow the list to explain every mark including noise. Once the mean number of independent background events per launch in the optical forecast reaches **.6 across the active array**, a list can reproduce the observed counts exactly at every size with half active.

Now require the same independent background to be added **after** the list supplies the signal answers. Then no finite background of this kind restores agreement in the large-array limit. The observed separation can still shrink beyond experimental reach. Measuring the dark rate when no pulse arrives does not by itself settle which assumption to make.

![Two different restrictions on the reader yield different limits. Correcting the score can help only with independently established background.](totaldark.png)

## One change to the sampling criterion

Let $b$ be the mean total number of background events, independent of the original photon number $N$. Generate a Poisson number of such events, each sent uniformly into the chosen $k$ gates. Each gate therefore has independent dark probability $1-e^{-b/k}$. Keep the [92R setting constraint and notation](activeshare.md). Write $G$ for the generating function of $N$. Optical efficiency is $\eta$ and $k/M\to a>0$.

If the local list may explain the entire raw record, simply replace the pre-collision count in 92R by
$$
 B'=T_\eta N+\operatorname{Poisson}(b)
$$
with independent terms. Conditional on the number, all the placements are independent and uniform. Thus the count tables can be approximated with vanishing total variation error exactly when $B'=T_aR$ for a probability law on the nonnegative integers. The same assignment construction gives exact finite tables at fractions at least $a$ when this holds.

For a finite-support source, the only possible generating function of $R$ is
$$
 H(z)=e^{x(z-1)}P(z),\qquad
 x=b/a,\quad P(z)=G(1-\eta/a+(\eta/a)z).
$$
Substitution into the thinning equation proves this on an interval and hence throughout the open unit disk. The expression is entire and normalized at one. It works precisely when all coefficients are nonnegative. Direct signed inversion without the positivity test can give fictitious instructions.

## Exactly which finite-support sources can be hidden by some finite background?

**Criterion.** Some finite $b$ works if and only if $P(y)>0$ at every real $y>0$. A zero at the origin is allowed. Necessity follows because a nonzero power series with nonnegative coefficients is strictly positive on the positive real axis wherever it converges.

For sufficiency remove the maximal factor $z^m$ from $P$, which just shifts the resulting integer. Call the remaining polynomial $Q=\sum_{j=0}^d q_jz^j$. It has positive constant and leading terms. Therefore $Q(y)/(1+y)^d$ has a strictly positive lower bound on the closed half-line, including its limit at infinity. For $x\ge1$, divide the coefficient of $z^n$ in $e^{x(z-1)}Q(z)$ by $e^{-x}x^n/n!$. The result is
$$
 \sum_{j=0}^d q_j\frac{(n)_j}{x^j}
   =Q(n/x)+E,\qquad
 |E|\le \frac{C_Q}{x}(1+n/x)^d.
$$
Here $(n)_j$ denotes the falling factorial. To verify the inequality, expand each falling factorial as its leading power plus lower powers. Each lower monomial of degree $l<j$ contributes a constant times $(n/x)^l/x^{j-l}$. Sum the absolute coefficients. This bound is uniform in $n$. A sufficiently large finite $x$ makes every coefficient positive after removing the shift. More background then only convolves with another probability law. This proof is related to [known polynomial positivity and Poisson expansions](totaldark-protocol.md). It does not rely on examining a finite tail.

**Worked boundary.** With the opening parameters,
$$
 P(z)=5/8-(3/4)z+(9/8)z^2,\quad x=2b .
$$
The coefficient at one is $e^{-x}(5x/8-3/4)$, requiring $x\ge6/5$. At equality the coefficients divided by Poisson probabilities are $5/8-3n/(4x)+9n(n-1)/(8x^2)$. This is positive at zero, zero at one and increasing from one onwards by first differences. Thus $b=.6$ suffices and is minimal in the limit. Finite arrays can allow less. With twelve active of twenty-four, linear programming already finds compatibility at .59. In contrast, a pure two-photon source gives $P(z)=(-.5+1.5z)^2$. It has positive constant coefficient but vanishes at $1/3$, ruling out every finite $b$. A pure single also has this zero.

## Requiring an independent dark process on both sides

For a finite group let $D_{ij}$ be the probability of $i$ final marks given $j$ distinct signal marks. It is the probability of $i-j$ successes among $k-j$ empty gates at the dark probability. This triangular matrix has strictly positive diagonal at finite $b$. Therefore exact equality after the channel requires equality before it.

For approximation, the local sampled signal counts must be tight because they never exceed the final counts. The [92R subsequence argument](activeshare.md) gives a limiting count $T_aR$. An independent Poisson background with fixed mean survives in the limit without collisions, by conditioning on finite counts and truncating their tails. Its generating function never vanishes. Cancel this factor from both limiting generating functions to recover the original condition $T_a R=T_\eta N$ in law. Conversely adding the same noise cannot increase total variation. This proves the second assertion without assuming uniformly stable numerical inversion.

## Experiment and checks

If $Y$ is [92Q's normalized score](threeslips.md), solve $D^T Z=Y$ and divide $Z$ by its range. The adjusted score has zero local ceiling under independent background. At $b=.2$ the original mean is .00330 and the adjusted mean is .01253. Only the latter clears the earlier .00564 sensitivity threshold in expectation. But without the independent-channel premise the adjusted local ceiling can be .01623. Treating it as zero would invite a false rejection.

Check the response using randomized blanks and a separately controlled random injection of extra marks after the signal gates, monitoring cross talk, recovery, gate overlap, count dependence and every reset. A known injection can validate the correction for that component only. It cannot establish that intrinsic background is independent of light and memory. Include uncertainty about $D$ in the score budget and count missing values at the minimum. Do not fit the background to the apparent violation.

Run **python3 -B LocalExchange/totaldark.py**, seed 92019, in the [pinned environment](README.md#replay). [360 direct comparisons](totaldark-data.csv) use coefficient convolution, factorial polynomials, occupancy and two independent finite compatibility questions. Tiny numerical residuals within $10^{-8}$ count as agreement. The finite coefficient minima are checks, never proofs of tail positivity. [100 further parent checks](totaldark-parents.csv) vary the vacuum weight. [6000 simulations per setting](totaldark-power.csv) compare both scores at 200,000 launches with the earlier allowance. This is a sensitivity study only. No new experimental significance is assigned.

**Decision.** The fixed total background can either change which count laws are possible or leave that classification intact. The difference lies in a physical statement about how a signal and a dark event combine. No new action scale or departure from quantum physics follows.
