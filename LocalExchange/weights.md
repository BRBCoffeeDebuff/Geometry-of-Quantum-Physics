# 60R · How much can one harmonic hide?

[Index](README.md) · [Prior work and test design](weights-protocol.md) · [Program](weights.py) · [Data](weights-data.csv) · [Checks](weights-tests.csv) · [Replay](README.md#replay)

A phase scan can hide entanglement by cancellation. Here is a different use for it. If the two sources always supply matching occupations to the two laboratories, then a measured wiggle sets a minimum amount of entanglement. A faster wiggle is harder to produce. Its strongest response occurs when the photon number on each side is the **square** of the number of wiggles per turn.

![The largest response as photon totals change and the scaled weights at higher orders](weights.png)

For instance a twice-per-turn coefficient of 0.02 in joint silence needs negativity at least 0.32 under the matching assumption. This number is dimensionless. It does not count clicks.

## Bound and failure of inversion

Average out local common phases as in [60Q](fading.md). Assume the state has support only on matched labels $|i,n-i\rangle_A|i,n-i\rangle_B$, denoted $|i;i\rangle_n$. Within each total $n$ allow an arbitrary positive matrix $R^n$ of trace equal to that sector's probability. Keep balanced mixers, one on/off counter per lab, efficiencies independent of phase, independent dark events with joint survival $g>0$. Scan one relative angle with the other held fixed.

Let $f_k$ be the complex Fourier coefficient, normalized by one turn, of joint silence. Define

$$
w_k=\left[2^{-k^2}\binom{k^2}{(k^2-k)/2}\right]^2,\qquad k=1,2,\ldots
$$

Then for any finite set of positive orders, or the whole series in the extended sense,

$$
\mathcal N\ \ge\ \frac1g\sum_k\frac{|f_k|}{w_k}.
$$

The weights are individually sharp over all efficiencies including unity. The same inequality holds for equally spaced $M$-point coefficients restricted to $1\le k<M/2$. Include $k=M/2$ for even $M$ with half weight in the sum. One can safely set $g=1$ for a weaker bound if dark events are independent and constant.

**Failure of exact inversion.** In sector $n=2$ take an equal mixture of the normalized plus superposition of labels 0 and 1 and minus superposition of 1 and 2. Its two off-diagonals are $1/4,-1/4$. Ideal balanced analyzers give equal weights to both, so the entire fringe is flat. The marginals depend only on the populations. Removing both off-diagonals therefore gives the very same four cells at every setting and lowers negativity from $1/2$ to zero. Even independent scans of both phases at fixed balance cannot repair this.

## Proof

In an ideal measurement, silence requires all $n$ photons in the unobserved mode. The effect is the rank-one projector on that state. Its coefficients have squared moduli $B_n(i)=2^{-n}\binom ni$. Taking one Fourier coefficient selects matrix elements with $j-i=k$ up to the phase convention. With two ideal effects their product in modulus is $B_n(i)B_n(i+k)$. A new assumption about emission frequencies would add nothing here.

1. The binomial ratios decrease with $i$. The product is symmetric about $(n-k)/2$ and peaks at the nearest integers. Equivalently let $p_n(k)$ be the probability a fair walk of $n$ unit steps ends at $k$. For equal parities of $n,k$ the peak is $p_n(k)^2$. For opposite parities the peak is $p_n(k-1)p_n(k+1)\le p_{n+1}(k)^2$ by arithmetic and geometric means.
2. Along the allowed parity, $p_{n+2}(k)/p_n(k)=(n+2)(n+1)/[(n+2)^2-k^2]$. It reaches or exceeds one precisely for $n+2\le k^2$. Hence the maximum is at $n=k^2$, also $k^2-2$ when feasible. Stirling's formula at displacement one standard deviation gives $w_k\sim 2/(\pi e k^2)$. The weights decrease since at the same $n$ the product for a shorter separation can be increased by moving the more distant endpoint toward the center.
3. A scalar inefficiency on the measured port can be duplicated on the unobserved output and moved before the mixer. Losing the same mode counts from both endpoints of a local matrix element preserves their separation. Each surviving ideal effect entry is at most $\sqrt{w_k}$ in modulus. Its loss coefficients are the geometric means of the two binomial loss probabilities for that loss pattern. Their sum is at most one by Cauchy–Schwarz. Thus each lossy local entry obeys the same bound.
4. Hence $|f_k|\le g w_k\sum_{n,i}|R^n_{i,i+k}|$. Sum over orders and apply the [correlated-state negativity formula](fading-protocol.md). Equality for a given order is attained by an equal pure superposition of the two maximizing matched labels with perfect efficiency.
5. On a finite grid, each positive true order contributes to one folded order (or to zero). Its weight is at most that of the folded order, and at the Nyquist frequency both signs contribute. This proves the grid version. Sector by sector the folding argument is finite. Passing to the limit is immediate for finite negativity by absolute summability, and the inequality is trivial for infinite negativity.

## Independent checks and example experiment

[Checks](weights-tests.csv) compare direct rotation exponentials to separate binomial loss sums, enumerate peaks through order 10 and total 140, attain equality also at order 12, test odd and even grids on random density matrices with seed 311206 and verify the cancellation above. Tolerance $10^{-9}$. The plotted teeth are a parity effect.

As one proposed controlled run prepare the equal plus superposition of matched labels 0 and 2 with two photons per side. With ideal counters its second coefficient is $1/32$. Pick one of five equally spaced settings uniformly each trial. Record $\cos(2\theta)$ times the joint-silence indicator on 100,000 independent pumps including all nulls. Reject the matched separable null above 0.012 for prebounded score bias 0.002, giving Hoeffding error below 0.007. The aligned ideal prediction has ample margin. Characterize the two mixers with calibrated light, check dark events separately and bound drift and record loss. Imperfect efficiency weakens power. **Exact support is a premise**, inaccessible to finite calibration alone. An uncontrolled product of two local superpositions could produce a fringe. This is why the next comparison must admit mismatches.

The ordinary Fock derivation uses the same coefficients. The geometric simplification is that all photon totals reduce to one extremum of a fair walk. The apparatus still needs quantum number states, matched preparation and the counting rule.
