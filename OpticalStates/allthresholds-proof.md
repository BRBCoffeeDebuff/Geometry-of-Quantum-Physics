# Optimal feedback for two prescribed histograms with terminal Gaussian noise

[Reader](allthresholds.md) · [Checks](allthresholds-check.md) · [Literature and protocol](allthresholds-protocol.md)

## Experiment and theorem

Use the [56X model](lastnoise-proof.md) with a standard Brownian blank, a pulse written by adapted drift up to $\tau=1-\epsilon$, $0<\epsilon<1$, and a fixed randomized reader of the final vector. The writer can use any finite dimension and consumes $C=\frac12E\int_0^\tau\|v_s\|^2 ds$. Costs refer to the pulse. There is no side channel, earlier snapshot at the reader, or common random seed connecting reader and writer. A weak realization in law suffices.

Prescribe two strictly positive distributions $p_i,q_i$ on $i=0,\ldots,K$ and order the bins by nondecreasing $q_i/p_i$. For Poisson means $0<b<\lambda$ capped at $K$, this is count order. Define the tails $x_j=\sum_{i\ge j}p_i$, $y_j=\sum_{i\ge j}q_i$, $1\le j\le K$. Write $\gamma$ for standard normal law and $\Phi$ for its cumulative distribution. Put

$$
 g_j(r)=\Phi\left(\frac{\sqrt\tau\,r+\Phi^{-1}(x_j)}{\sqrt\epsilon}\right).
$$

**The sharp cost** is
$$
 C_K=\max_{\theta_j\ge0}\left\{\sum_{j=1}^K\theta_j y_j-
 \log\int \exp\big(\textstyle\sum_j\theta_j g_j(r)\big)\,d\gamma(r)\right\}.
$$

One dimension suffices with a reader chosen for that pair. The lower bound for any particular nonnegative weights holds even when the events have not been sorted by likelihood. Only the attainment proof uses the sorting. This is an application of the [listed entropy, Gaussian comparison and statistical experiment theorems](allthresholds-protocol.md).

## Why a line is enough

Standardize the stopping position by dividing by $\sqrt\tau$. Under blank it is a standard normal vector $V$. Each component has correlation $\sqrt\tau$ with the corresponding component of the terminal observation $U$. Under pulse the stopping law has density $f$ relative to blank and its entropy is at most $C$ by the drift bound. Conditional on $V$, the terminal transition is unchanged.

Let $A_j$ be the terminal event that the report is at least $j$. Absorb private randomness into a further independent normal coordinate of $U$ with a dummy correlated coordinate at stopping. Then

$$
 y_j=E_0[f(V)1_{A_j}(U)]
     =\int_0^\infty \Pr_0(f(V)>t,\ U\in A_j)\,dt .
$$

At every level $t$, Borell's two-set inequality bounds this joint probability by that for parallel upper half-spaces with the two blank measures. Use the same axis for every $t,j$. Taking $f^\uparrow$ to be the increasing rearrangement of $f$ on a normal line (apply its quantile function to $\Phi(r)$) yields simultaneously
$$
 y_j\le \int f^\uparrow g_j\,d\gamma,\qquad
 \int f^\uparrow\log f^\uparrow\,d\gamma\le C .
$$
Comparing this density to the exponential tilt in the theorem by nonnegativity of relative entropy proves the lower bound. Arbitrary sets, reader randomization and dimensions cannot beat it.

## Equality and a common reader

The maximum exists. A far enough right normal interval has positive measure and all $g_j$ exceed $y_j$ there by a common positive margin. Restricting the integral to that interval forces the objective to minus infinity as $\|\theta\|_1$ increases. At a maximizer let $f_*=\exp(\theta\cdot g)/\int\exp(\theta\cdot g)d\gamma$. First-order conditions give
$$
 w_j=\int f_*g_j\,d\gamma\ge y_j,\qquad
 \theta_j(w_j-y_j)=0 .
$$
Consequently $\int f_*\log f_*d\gamma=C_K$. Realize the tilted stopping distribution by the adapted drift of [56X](lastnoise-proof.md), then allow the independent final increment. Threshold the scalar terminal value at $-\Phi^{-1}(x_j)$. The resulting interval index has blank masses $p_i$ and pulse tails $w_j$.

These thresholds supply all requested tests **at least** at their target powers. To see that one reader can deliver exactly the whole histogram, consider the best achievable pulse probability at each blank probability. Randomizing between neighboring interval thresholds gives at least the polygon through $(x_j,w_j)$ with endpoints $(0,0),(1,1)$. The target testing curve is the polygon through $(x_j,y_j)$ by likelihood-ratio ordering. By Blackwell comparison one stochastic matrix converts both interval distributions to their targets. It acts without knowing which input was sent. When all constraints bind the identity matrix works. When some are slack, requiring equality before this last step can overprice the problem.

## Countably many outcomes

For Poisson counts, or positive masses with likelihood ratios already in ascending natural order, the exact cost of an unlimited display is $\sup_K C_K$. Necessity follows by saturation. If the supremum is finite, the optimal stopping laws on the common real line are tight by their uniformly bounded entropy relative to $\gamma$ (apply the binary entropy bound to the complement of a large interval). Pass to a weakly convergent subsequence. Relative entropy is lower semicontinuous, and each fixed $g_j$ is bounded and continuous. Thus the limit law has cost at most the supremum and meets every tail inequality. The same scalar drift realization and binary experiment comparison on the countable interval partition apply. If the supremum is infinite no finite-cost solution exists.

For the Poisson pair finiteness also follows from [56W](manymarks-proof.md). To simulate any fixed cap, push the selected coordinate at constant rate $d_i/\tau$ until $\tau$, multiplying its old cost by $1/\tau$. Alternatively keep the infinite-display selection law but only write flags below the cap and aggregate the upper flags. For this last step, condition on the chosen index. If it is at least $K$, the original upper block succeeds with probability $1-(1-x_K)e^{b-\lambda}$ where $x_K=\Pr_b(N\ge K)$. A single flag of baseline probability $x_K$ achieves this by the same quantile shift. Its shift is no greater than that for any replaced flag. Indeed $d(z)=z-\Phi^{-1}(e^{b-\lambda}\Phi(z))$ is increasing in $z$ since $\phi/\Phi$ is strictly decreasing. The merged threshold is no higher than any original threshold there. This gives a common finite cost bound independent of cap.

## Limits of the statement

Zero late noise gives the relative entropy of the two histograms by terminal partition tilting. At full late noise distinct laws cannot be produced. At equal laws the cost vanishes. An impossible blank event cannot have positive pulse probability at finite cost. Retaining an earlier observation evades this particular penalty. Optimizing separately for two different pulse intensities need not give the same interval randomization. There is no conclusion here about one optimal detector for a continuum of intensities.
