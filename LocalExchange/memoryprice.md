# 83C · A variance sets the price of a qubit

[Index](README.md) · [Prior work and test design](memoryprice-protocol.md) · [Program](memoryprice.py) · [Data](memoryprice-data.csv) · [Dual checks](memoryprice-slacks.csv) · [Quadratic form](memoryprice-checks.csv) · [Perturbations](memoryprice-stress.csv) · [Replay](README.md#replay)

**The price of forgetting is a variance.** A receiver can know how many photons have already arrived and still be unsure how many are coming. If it saves a qubit plus ordinary data, there is a best compromise among those possible endings. We can calculate the leading cost of that compromise, even allowing arbitrarily many flags, asymmetric apparatus settings and occasional errors when a joint receiver could be perfect.

For a half-photon signal divided equally, when the boundary falls halfway between two counts, the best target is about 25.36 photons short of that boundary. The leading relative penalty for this choice is $1.09515/R$, where $R$ is the mean number of reference photons. Protecting the boundary itself gives $3.28375/R$. Allowing the early device to know the actual ending would reduce the leading cost to zero.

![As we include more possible endings the lower bound rises to the achieved coefficient. The best single target minimizes a weighted sum of squared errors.](memoryprice.png)

This argument requires that the receiver **record the total arriving early**. It also applies when the source has already randomized the common phase separately in each portion, making that count readable without changing the state. It leaves open a shared phase and a memory that retains coherence between different early counts.

## Statement

Use the [83B setup and notation](shiftedtarget.md). The source chooses three equally probable coherent phases, with mean signal count $\mu>2\log(2)/3$ fixed and a coherent reference of mean $R$. Both are divided at fixed $0<f<1$. There is no other reference, no prior entanglement and no extra link. After the early total is resolved the only coherent system sent onward has dimension at most two. Optimize over **every** such instrument, ordinary flags and final measurements. Write $Q_{\min}$ for the infimum of the unconditional wrong-exclusion probability and $J$ for the joint optimum. A missing answer cannot help.

As $R\to\infty$,
$$
 \boxed{\displaystyle
 R\left(\frac{Q_{\min}}{J}-1\right)
 = 3\mu K_f\,\frac{S_3-S_2^2/S_1}{S_2}+o(1).}
 \tag{1}
$$

Here $\nu$ is the real-valued threshold, $L=\lceil\nu\rceil-1$, $\alpha=\nu-L$, $h=2\log(2)/(3\mu)$ and $S_j=\sum_{k\ge0} h^k(k+\alpha)^j$. $K_f$ is the smallest coefficient in [83A](thresholdcurve.md) at the limiting early overlap $e_*=2^{-f}\exp(if\log(2)/\sqrt3)$ and final overlap $g_*=\tfrac12\exp(i\log(2)/\sqrt3)$. The right side tracks the lattice position $\alpha$ and need not have a single limit. The [shifted design](shiftedtarget.md) proves the upper bound. We prove the lower bound without assuming any particular shape of the early device.

## 1. A nonnegative cost for each individual flag

Condition on early count $n$ and late count $m$ with $N=n+m$. After the early total is recorded, the common phase drops out of the early density matrix and the late count sectors are an ordinary mixture. Recording the late total is lossless. Write $e=z^n$, $g=z^N$ for $z=1+(\mu/(\mu+R))(\exp(2\pi i/3)-1)$. As before $C(z)$ has diagonal 1 and forward cyclic entries $z$.

Refine early outcomes to single Kraus operators and reveal the extra flags. This only helps the receiver. With the prior absorbed into the columns, each nonzero flag has probability $p$ and a normalized early Gram $H$ with trace one, positive semidefinite and rank at most two. These matrices average to $C(e)/3$ with weights $p$. They and their probabilities may depend on $n,R$, but not $m$. Conditional on the ending the Gram is

$$
 X=\Phi_x(H)=H\circ C(g/e),\qquad x=4|g|^2-1,
$$
where $\circ$ denotes entrywise product. We will keep only a finite list of difficult endings with $x>0$. Near threshold we use the analytic path of [83B](shiftedtarget.md) for $g$ as a function of $x$.

Let $Z$ be the signed Hermitian root of $C(g)$, positive on its largest eigenvalue, and let $l=Z_{ii}=\mathrm{tr}(Z)/3>0$. The joint error at this ending is $l^2$. Put $A=Z^{-1}XZ^{-1}$. Every reading of $X$ is represented by positive $B_i$ summing to $A$, with reported-label Grams $ZB_i Z$. This follows by taking the measurement's Gram contributions, or conversely factoring them and using equality of Grams on the input span. Write $E(X)$ for the optimum. Define
$$
 r_x(H)=E(X)-l\,\mathrm{tr}(ZA)
       =\min_{\sum B_i=A}\sum_i\mathrm{tr}(D_iB_i),
 \qquad D_i=Z|i\rangle\langle i|Z-lZ .
 \tag{2}
$$
The minimization is over positive $B_i$. Each $D_i$ kills coordinate $i$. On the other two coordinates its trace is $1-3l^2$ and its determinant is $l\det Z$, by the rank-one update of $-lZ$ or direct expansion. Thus it is positive there for small positive $x$. Since the mean of $A$ is $I/3$, the average of (2) is exactly the optimized excess over the joint error. This subtraction gives a nonnegative quantity **even for a single flag**, whose state probabilities may be quite unbalanced.

The smaller positive slack eigenvalue is at least $l\det Z/(1-3l^2)$. For $u_i=\mathrm{tr}B_i-(B_i)_{ii}$, positivity gives $\|\mathrm{off}(B_i)\|_F^2\le 2u_i\mathrm{tr}B_i$ by bounding squared entries by products of diagonals. The triangle inequality and Cauchy–Schwarz yield
$$
 r_x(H)\ge\frac{l\det Z}{1-3l^2}\,
 \frac{\|\mathrm{off}(A)\|_F^2}{2\mathrm{tr} A}.
 \tag{3}
$$
Here $\mathrm{off}$ deletes the diagonal. Near the limiting overlap $Z$ stays invertible, $\mathrm{tr} A$ is bounded and $l=c x+O(x^2)$ with limiting $c=1/(8\sqrt\beta)$, $\beta=1/4+2\Re g_*^3$. Thus the penalty controls squared distance to a diagonal matrix with a coefficient of order $x$.

## 2. The local quadratic cost

For any positive vector $v$ summing to one define $H_x(v)$ by
$$
 \Phi_x(H_x(v))=Z\,\mathrm{diag}(v)Z.
$$
This is exactly the target construction of 83B, before imposing a rank condition. It has trace one. Even when $H_x(v)$ itself is inadmissible, (2) is defined in a neighborhood because its final Gram is positive definite. There $r_x(H_x(v))=0$. At $x=0$ the target is $H_0(v)=G(v,e)$ of 83A, since the signed root has zero diagonal and its off-diagonal magnitudes are $1/\sqrt2$.

Let $d(x,H)$ be the minimum signed spectral gap for $\Phi_x(H)$, using [82X](weightspectrum.md) before taking the positive part. Near $H_0(v)$ for interior $v$ the unique minimizing weight at zero is $v$ itself. The positive Hessian on the weight plane in [83A](thresholdcurve.md) and the simple largest eigenvalue make $d$ smooth in all variables there. The Hessian need not separate the two smaller eigenvalues, since their square roots enter only through a trace. At the matched matrix $H_x(v)$ the value is $l$ for $x>0$. The subtracted linear functional in (2) must agree with the derivative of $d^2$ there, as the nonnegative difference has a local minimum. All derivatives below are along trace-zero Hermitian directions.

Write $H=H_x(v)+\Delta$ and $d=d(x,H)$. With $d_{HH}$ evaluated at the matched matrix, Taylor expansion gives
$$
 r_x(H)=
 \underbrace{d_+^2-l^2-2l(d-l)}_{\ge0}
 +l\,d_{HH}[\Delta,\Delta]+O(l\|\Delta\|^3).
 \tag{4}
$$
The first term is nonnegative by convexity of the squared positive part, and vanishes only at $d=l$. At $x=0$ write $\Gamma=d_H(0,H_0(v))$ and $T=\partial_x H_x(v)|_0$. Put $\mathcal Q(W)=c\,d_{HH}(0,H_0(v))[W,W]$ using the limiting overlaps.

Two properties determine the needed lower bound.

* On $\ker\Gamma$, $\mathcal Q\ge0$. Indeed differentiating the zero-gradient identity above gives $d_H(x,H_x(v))[W]=\mathrm{tr}(Z^{-1}\Phi_x(W))/2$ for $x>0$. For $W\in\ker\Gamma$ this is $O(x)$ with the limiting path fixed. At the minimum the Hessian of $r_x$ in direction $W$ is $2d_H[W]^2+2l d_{HH}[W,W]\ge0$. Divide by $2x$ and let $x$ decrease to zero.
* $\Gamma T=0$ and $\mathcal Q(T)=c^2 K(v)$, where $K(v)$ is (2) of 83A. Indeed for $H_0(v)$ the linear functional in (2) equals $l^2$ by the cyclic average. The 83A expansion gives $d(x,H_0(v))=l+O(x^2)$, proving the first equality by comparison with $H_x(v)$. In (4) the first term is therefore $O(x^4)$. The coefficient of $x^3$ on the right is $\mathcal Q(T)$ and on the left is $c^2 K(v)$. These identities use the limiting path and the same fixed $v$ in the two targets.

## 3. A single early choice faces several endings

Take $\epsilon=3\mu/R$ and any sequence with $\alpha$ converging to $\alpha_0\in[0,1]$. Take early counts satisfying $|n-fL|\le R^{2/3}$. In particular $e\to e_*$. Keep a finite set of $k\ge0$ for which $t_k=k+\alpha_0>0$, with $N=L-k$. Then $x_k/\epsilon\to t_k$. Conditional on the early count, the ratios of the Poisson probabilities of the possible late counts $L-n-k$ to that of $L-n$ converge to $h^k$. Denote those ratios by $w_k$.

We first bound $\sum_k w_k r_{x_k}(H)$ **uniformly over a single flag**. It suffices to consider sequences for which this sum is $O(\epsilon^3)$. Otherwise take a bounded subsequence achieving the lower limit, or the desired bound is automatic. By (3), at any one retained ending $A$ is within $O(\epsilon)$ of a diagonal matrix. Its diagonal sums to $1+O(\epsilon)$ because $\mathrm{tr}(ZAZ)=1$ and $Z^2$ has unit diagonal. Normalize those diagonal entries to get $v_\epsilon$. The maps $\Phi_x$ have bounded inverse as linear entrywise maps here. We obtain
$$
 H=H_0(v_\epsilon)+\epsilon W_\epsilon,\qquad W_\epsilon=O(1),
$$
using the current early overlap in $H_0$. Extract a convergent subsequence $v_\epsilon\to v$, $W_\epsilon\to W$. Rank at most two and positivity pass to the limit, so [83A](thresholdcurve.md) puts $v$ on the compact curve (1) of that note, away from zero entries. This justifies the smooth expansions. For each retained ending
$$
 \Delta_k=H-H_{x_k}(v_\epsilon)
       =\epsilon(W-t_k T)+o(\epsilon).
$$

Divide (4) by $\epsilon^2$. Its second term vanishes in the limit. Its first term converges to the nonnegative scalar expression in braces there with $l$ replaced by $ct_k>0$ and $d$ replaced by $ct_k+\Gamma(W-t_kT)$. The assumed $O(\epsilon^3)$ forces this term to vanish. Thus $\Gamma W=0$. Now divide (4) by $\epsilon^3$ and drop the nonnegative first term. It follows that
$$
 \liminf\epsilon^{-3}\sum_k w_k r_{x_k}(H)
 \ \ge\ \sum_k h^k t_k\,\mathcal Q(W-t_kT)
 \ \ge\ c^2K_f \sum_k h^k t_k(t_k-\bar t)^2 ,
 \tag{5}
$$
where $\bar t=\sum h^k t_k^2/\sum h^k t_k$ for this finite list. The last step completes the square on the kernel. It drops $(\sum h^k t_k)\mathcal Q(W-\bar tT)\ge0$ and uses the [minimum of $K(v)$](thresholdcurve.md). Nothing requires that the minimizing direction actually be available to every individual flag.

Because every sequence with bounded scaled loss admits this argument, (5) bounds the lower limit of the infimum over *all* such early counts and normalized flags. This is important for branches whose probability tends to zero. We do not need a uniform bound on the number of flags or a positive lower bound on their probabilities.

## 4. Recover the source average

Average (5) over flags at each early count. Their linear terms give exactly the joint costs as in step 1. The product of the early Poisson probability at $n$ and the late probability at $L-n$, divided by $\Pr(N=L)$, is the binomial probability of $n$ given $L$. The retained central band has probability tending to one under that law. Every omitted ending or early count has nonnegative total excess by joint optimality, including any error on easy endings.

Thus after dividing by $\Pr(N=L)\epsilon^3$, the total excess has lower limit at least the right side of (5). Increase the finite list to include every $k$ with $t_k>0$. A possible zero term has zero weight. The variance becomes $S_3-S_2^2/S_1$. Finally [82Z](brighter.md) gives $J/(\Pr(N=L)\epsilon^2)\to c^2 S_2$ along the subsequence. Multiplication by $R\epsilon=3\mu$ gives the lower bound in (1). The conclusion with the moving $\alpha$ follows by compactness and continuity of the moment sums, including both endpoints. The result matches the achievable coefficient for every lattice position.

**Where the proof would fail.** If the early setting could depend on the late count, one could use $W_k=t_kT$ in (5) separately. That removes the variance. A third coherent level also removes the crucial rank condition. If the initial count is kept coherent, one classical flag may involve several early numbers. Its effective Gram and its distribution at a fixed total can then depend on the late allocation. The common-$H$ step must be reexamined.

## Independent numerical challenges

Run `python3 LocalExchange/memoryprice.py` in the [replay environment](README.md#replay), seed 83003. The [384 arbitrary decompositions](memoryprice-slacks.csv) include deliberately suboptimal readings. The program checks the spectrum, the direct wrong diagonal and (3). The [quadratic calculation](memoryprice-checks.csv) perturbs the factored gap identity of 83A, eliminates **both** weight variations by a two-by-two solve and differentiates the target independently. Direct matrix identities agree to $10^{-8}$ or better. An initial normalization check compared the dimensionless coefficient for relative error to the one for absolute error. The latter contains the additional factor $c^2$, as (4) shows.

The [perturbation test](memoryprice-stress.csv) takes 60 random complex tangents to rank-two matrices, projects out the first-order normal component, realizes them by changing actual two-row factors and reoptimizes all final readings for four possible endings. The worst relative deviations of the scaled cost from the quadratic limit are 0.421%, 0.0420% and 0.0125% at step sizes $10^{-3},10^{-4},10^{-5}$. The finite perturbations are tests of the per-flag bound. They need not assemble into a complete early instrument. The separate [achievability check](shiftedtarget-checks.csv) tests complete instruments.

For equal halves, signal mean 0.5 and $\alpha=1/2$, just 32 endings prove a coefficient of 0.16082. With 128 the bound is 1.07363. With 256 it is 1.09514, approaching the achieved 1.09515. The [variance table](memoryprice-data.csv) includes different signals, fractions and rounding offsets. Its last column removes the common-target restriction as a deliberately unphysical control. The moment sums are truncated at 2,000 terms, with remaining geometric tails negligible at the displayed precision for these signals. These are deterministic comparisons, not samples from a laser.

**Assessment.** A weighted spread in the possible endings now has an operational meaning as the leading cost of a specific memory restriction. The [moderate-power test](fullpulse.md) measures a much larger difference against separate readings. It cannot resolve this coefficient at the proposed precision. The proof uses photon sectors and the usual quantum measurement rule. It explains a limitation of a receiver given those premises. It does not explain where the first discrete event comes from.
