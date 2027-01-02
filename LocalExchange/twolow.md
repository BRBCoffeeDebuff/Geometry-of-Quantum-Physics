# 84J · Which two frequencies almost tie?

[Index](README.md) · [Prior work and test design](twolow-protocol.md) · [Program](twolow.py) · [Data](twolow-data.csv) · [Ordered draws](twolow-ordered.csv) · [Triple counts](twolow-trials.csv) · [Replay](README.md#replay)

**Which pair almost ties?** Prepare three branches with nominal shares 60%, 30% and 10%. Among very close finishes, the last two branches should form the closest pair about **one time in nine**. Simply listing the first and second branches on every run gives this pair only about one time in thirteen.

The difference is visible even before we start moving the central oscillator. Choose two labels independently using 60/30/10, and repeat if they match. This simple recipe gives the limiting frequencies of close pairs. It describes which two *programmed frequencies* are closest at the bottom of the list. Whether the same pair of **meters** receives the signal needs a dynamical argument.

![Three pairs approach different limiting fractions from the usual first-two statistics. The chance of three close frequencies falls faster than that of two.](twolow.png)

## Exact geometry

Let $X$ be uniform on the simplex of $m\ge3$ shares. Use weights $r_i>0$, $W=\sum r_i$, scores $t_i=X_i/r_i$ and $d_i=t_i/(1+t_i)$. In [Note 12](../PhaseRouting/README.md) the weights are $p_i$ and $W=1$. The retained broken control uses $p_i^2$ **without** renormalizing. Write $i,j$ for first and second, $a=t_i$ and $v=t_j-a$. Almost surely the order is strict.

The joint density, including the two identities, is
$$
 (m-1)(m-2)r_i r_j
 [1-Wa-(W-r_i)v]^{m-3}\,da\,dv
$$
on $a,v\ge0$ with the bracket nonnegative, zero elsewhere. Indeed the first two coordinates are $r_i a,r_j(a+v)$ with Jacobian $r_i r_j$. Subtract $r_k(a+v)$ from each other share. The remaining simplex has exactly the total in brackets. Its conditional normalized shape is uniform. For $m=3$ the remaining share is fixed. This change of variables will also let us test the dynamics with a third close competitor.

Integrating out all spacings gives $r_i r_j/[W(W-r_i)]$, the familiar order of two draws without replacement. But for a frequency gap at most $\epsilon$, small enough that $\epsilon(1+1/W)<1$, we need
$$
 0\le v\le b(a)=\frac{\epsilon(1+a)^2}{1-\epsilon(1+a)} .
$$
Divide by $\epsilon$, rescale $v$ by $\epsilon$ and use bounded convergence. The **ordered** mass divided by $\epsilon$ tends to $r_i r_j K$, with
$$
 K=(m-1)(m-2)\int_0^{1/W}(1-Wa)^{m-3}(1+a)^2\,da
 =\frac{m-1}{W}\left(1+\frac{2}{(m-1)W}+\frac{2}{m(m-1)W^2}\right).
$$
The two orders now have equal leading weight. An unordered pair has conditional limiting probability
$$
 \frac{2r_i r_j}{W^2-\sum r_k^2}.
$$
The same cancellation holds for a bounded nonnegative continuous gap multiplier depending only on $a$, provided its weighted integral is positive. This matters since the frequency of the crossing can affect the speed of the transfer. The pair product also appears in the [zero-temperature categorical calculation, Eq. (60)](twolow-protocol.md).

For three close frequencies the probability is $O(\epsilon^2)$. For any fixed ordered triple the two independent linear score differences must lie in intervals of length $O(\epsilon)$ because the first score is bounded by $1/W$. They have rank two on the simplex tangent space. Indeed any linear combination equal to a constant vector has dot product zero with $r$ and hence that constant is zero. The projected density is bounded by compactness of the simplex and the fixed linear Jacobian, including the triangular simplex itself. This argument is for fixed weights and fixed $m$.

## A check without an oscillator

Use [the program](twolow.py) and [replay environment](README.md#replay), seed 8410. It compares a direct complex sphere sample of $2^{20}$ draws per set of gains with a separate one-dimensional integration. For a subset of remaining branches with weight sum $B$, the mass with first label $i$ avoiding that subset within the window is
$$
 r_i(m-1)\int_0^{1/W}[1-Wa-B b(a)]_+^{m-2}\,da .
$$
This follows by subtracting the required minimum shares. Subtract the zero-neighbor and exactly-one-neighbor masses to count at least two neighbors. The integration splits at the edge of support. Reported quadrature error estimates below $10^{-9}$ are numerical estimates.

At window 0.005, with 60/30/10, the exact-volume calculation gives 1.25716% with two or more close tones and 0.00432% with all three. The leading pair prediction is 1.26%. In the 0.0005 window the first two labels form 66.672% of close pairs, near $2/3$. Replacing $p_i$ by $p_i^2$ moves that limit to $36/41$. The extra phase operation of the wave has stayed the same.

The [ordered counts](twolow-ordered.csv) and [three-way tails](twolow-trials.csv), including 50/25/15/10, are within 2.73 marginal standard deviations of the integrated probabilities. The six-error check was a diagnostic. Counts across widths and controls are correlated, and small expected counts need exact binomial intervals for inference. No threshold in this note defines a click. A programmable apparatus can check these frequencies from input settings. A detector with unknown shares cannot do so. Next test the actual output pairs without access to the labels.
