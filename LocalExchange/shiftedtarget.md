# 83B · Aim just short of perfect exclusion

[Index](README.md) · [Prior work and test design](shiftedtarget-protocol.md) · [Program](shiftedtarget.py) · [Data](shiftedtarget-data.csv) · [Target checks](shiftedtarget-checks.csv) · [Replay](README.md#replay)

The [triangle](thresholdcurve.md) is optimal under a promise the laser need never make. It protects the precise boundary between pulses that can and cannot give perfect answers. But the boundary usually lies **between two possible photon counts**. We can aim the early device at a count where mistakes actually occur.

For half a signal photon and two equal portions, aim about 25 photons short of the boundary. This setting is determined by the source powers before the pulse arrives. It cuts the leading penalty by roughly two thirds. At reference mean 256 the same rule makes things **worse**. The distinction between a limit and an engineering recommendation matters here.

![At large reference powers, an earlier target wins and the opposite shift loses. Exact integer alignment can cause errors at the first ordinarily perfect count, much smaller than the total extra error.](shiftedtarget.png)

| Mean reference count | Relative excess, threshold target | Earlier target | Opposite shift |
|---:|---:|---:|---:|
| 256 | 0.513% | 0.649% | 2.946% |
| 1,024 | 0.210% | 0.0849% | 0.854% |
| 4,096 | 0.0688% | 0.0225% | 0.230% |
| 16,384 | 0.0192% | 0.00630% | — |

All rates compare to the joint receiver's own wrong-exclusion probability. Every launch counts. The shifted target preserves the perfect integer endings in the last three rows of the improved design. At 256 it misses some. If the threshold lands exactly on an integer, a small nonzero error there can persist even at large reference strength.

## Prediction

Use the [82Z optical experiment and notation](brighter.md) with $\mu>2\log(2)/3$ fixed, two fixed nonzero portions and reference mean $R$ increasing. Let $\nu$ be the real-valued threshold, $L=\lceil\nu\rceil-1$ the last fallible integer, $\alpha=\nu-L$, $h=2\log(2)/(3\mu)$, and $S_j=\sum_{k\ge0} h^k(k+\alpha)^j$. Let $K_f$ be the smaller-root coefficient of 82Z. Aim at $\nu-b$ for bounded $b$. Write $Q_b$ for the resulting error after optimizing the final reading and $J$ for the joint optimum. Then
$$
 \frac{Q_b}{J}
 =1+\frac{3\mu K_f}{R}
 \frac{S_3-2bS_2+b^2 S_1}{S_2}+O(R^{-2}).
 \tag{1}
$$
The best displacement in this family is $b=S_2/S_1$. Compared with aiming at the threshold, the leading penalty is multiplied by $1-S_2^2/(S_1 S_3)$, strictly between zero and one by Cauchy–Schwarz. For $\mu=0.5$ this is close to one third. Equation (1) is a construction. A separate lower bound is needed before claiming optimality among other early devices.

## How to set the early apparatus

Write $z=1+(\mu/(\mu+R))(\exp(2\pi i/3)-1)$, using its small positive argument for real powers. The three unweighted columns at any candidate total have unit diagonal in their Gram matrix and forward cyclic entries $g=z^N$. Denote this Gram by $C(g)$. Write $e=z^n$ for the measured early overlap, $g_*=z^{\nu-b}$ for the design overlap, and $Z_*$ for the Hermitian root of $C(g_*)$ positive on its largest eigenvalue and negative elsewhere. This root varies smoothly through the threshold. It represents the optimal joint reading on the difficult side. For a negative displacement we just continue the formula.

1. Choose $v=(a,(1-a)/2,(1-a)/2)$. Form $X_*=Z_*^\dagger\mathrm{diag}(v)Z_*$. Keep the diagonal. Multiply its forward entries by $e/g_*$ and use conjugate reverse entries. Call the resulting early matrix $H$.
2. Choose $a$ to make $H$ positive of rank two, on the branch continuing the smaller root. Take the three cyclic shifts of $H$ as the unweighted output Grams of the three flags. Each has trace one and they sum to $C(e)$. This gives the [82W qubit operation](twokept.md). No knowledge of the actual late count is required.
3. At total $N$ multiply the early cyclic entries by $g/e$, with $g=z^N$, to obtain the conditional prior-weighted Gram $X$. Apply the [82X optimum](weightspectrum.md). The remaining symmetry still allows just one scalar in that calculation.

At the hypothetical target $X=X_*$. The amplitude rows of $\sqrt{\mathrm{diag}(v)} Z_*$ implement the joint answer split among the flags. For $b\ge0$ the optimum there is exact. The real power specifies a matrix used to build the apparatus. It does not assert a fractional photon count.

Near $n=f\nu$ the root in step 2 is simple at $b=0$ by [83A](thresholdcurve.md), and $g_*-z^\nu=O(1/R)$. Thus a smooth positive rank-two continuation exists. Away from this region use the threshold protocol, including the original special cases for $n=0,1$ or $n\ge\nu$. The numerical receiver uses the proposed shift only within $|n-f\nu|<0.14\nu$ when the root is bracketed, the second eigenvalue is positive and the second easy count is certified perfect. One may also use the threshold design outside the numerical early-count support. All fallbacks depend only on the calibrated source and early data.

## Why a weighted average of shortfalls appears

Temporarily fix $e$ near its limit. Set $x=4|g|^2-1$ for the real ending and $s=4|g_*|^2-1$ for the target. Near zero the phase of $g$ is an analytic function of $x$, with uniformly bounded derivatives because $\arg z/(-\log|z|)$ stays bounded. Treat $x,s$ as two independent real variables.

For the conditional Gram write $d(x,s)$ for the locally minimized **signed** spectral gap of 82X. The actual cost is its positive part squared. The positive Hessian in [83A](thresholdcurve.md) at the threshold, uniqueness there, and compactness away from its minimizer give a unique analytic minimum nearby. In particular for $x>0$ it is positive, since otherwise all cyclic flags would be perfect while the joint receiver cannot be. At $x=0$ continuity implies $d(0,s)\ge0$ with equality at $s=0$, so $d(0,s)=O(s^2)$. At $s=0$ we have $\partial_x d(0,0)=1/(8\sqrt\beta)$ by 82Z with $\beta$ evaluated at the actual limiting phase for the given $R$.

Let $j(x)$ be the analytic continuation of the joint **squared signed** gap. For $x>0$, $D(x,s)=d(x,s)^2-j(x)$ is nonnegative and vanishes at $s=x$. Its first $s$ derivative also vanishes there. Analytic division by $(s-x)^2$ follows by Taylor's formula about the diagonal, continuing the two vanishing coefficients to the origin. Since $D(0,s)=O(s^4)$, the quotient has no constant or linear-in-$s$ term. At $s=0$ its linear-in-$x$ coefficient was computed in 83A. Thus for difficult endings
$$
 D(x,s)=(x-s)^2\left[\frac{K(e)}{64\beta}x+O(x^2+s^2)\right].
$$
Here $K(e)$ is the local smaller-root value. At $N=L-k$, $x=3\mu(k+\alpha)/R+O((k+1)^2/R^2)$ and $s=3\mu b/R+O(R^{-2})$. The [82Z averaging argument](brighter.md#proof-after-averaging-over-every-launch) replaces $K(e)$ by $K_f$ in the leading term and sums the geometric weights. The scaled numerator is proportional to $\sum h^k(k+\alpha)(k+\alpha-b)^2$. The joint error has the second moment in place of that weighted square. This gives (1) on the difficult side.

**The first easy total cannot be omitted.** For $x\le0$ near zero, $d(x,s)\le C s^2+c x$ with $c>0$ by the derivative just computed. Hence the first easy total $L+1$ costs at most $O(R^{-4})$ in this region. At $L+2$ one is at least one full count beyond threshold, and the gap is negative for large $R$. Later endings can discard extra late copies and use the same perfect reading. For an ending separated from the threshold by a fixed fraction of a count, even $L+1$ is perfect eventually. The scaled Poisson mass at $L+1$ stays bounded relative to that at $L$. This completes (1), uniformly in the lattice offset. In particular, along sequences with $\alpha=1/2$ the construction beats the exact-threshold optimum to leading order while preserving *every* perfect integer ending. The exact-alignment case is different.

## Checks and two corrections

Run `python3 LocalExchange/shiftedtarget.py` in the [replay environment](README.md#replay). The [direct checks](shiftedtarget-checks.csv) construct columns for both portions and propagate all three early maps. The chosen-target errors agree within $10^{-10}$. A separate bisection at the third step below $L$ gives a scaled relative penalty of 12.4671 versus 12.4557 predicted for equal halves, $\mu=0.5$, $R=65{,}536$. The original comparison mistakenly omitted division by $k+\alpha$ in this conditional *ratio*. The table keeps the incorrect column, which gives 41.80 there.

For diagonal $(D,B,B)$ and cyclic entries $(E,F,E)$ the perfect-exclusion test is
$$
 D(B-|F|)-2|E|^2\ge0
$$
when $D>0$ and $B\ge|F|$. This is positivity of the comparison matrix with negative off-diagonal magnitudes, or the [three-state condition](thresholdcurve-protocol.md). An initial implementation missed the factor two, falsely reporting no failures at exact alignment. The program now checks the determinant of the full comparison matrix independently. In the aligned example $\mu=0.75$, $L=256$ the first easy count alone adds $5.32\times10^{-7}$ times the joint error. At $L=4096$ this falls to $1.71\times10^{-9}$. At half-count displacement the extra cost there is zero in both cases.

The [all-launch table](shiftedtarget-data.csv) includes the revised first easy count and the opposite shift. It uses conditional binomial counts and Poisson ratios, direct matrix readings, convex tangent bounds and the 82Z tail estimates. Numerical widths are below $10^{-8}$ relative to joint error and analytic tail allowances below $10^{-10}$. These checks do not certify floating-point signs within roundoff of exact equality. No fitted or experimental data enter. The same [82Y test](fullpulse.md) applies at moderate brightness. The observed improvements at high power are far smaller than its calibration allowance. An experiment to distinguish the two early operations would require a different precision budget.

**Decision.** The exact-threshold optimum cannot be promoted to an optimum for a fluctuating integer total. The smaller-root triangle gives a useful starting point. The optimal target within the shifted family is set by a weighted average of shortfalls. How much further can *any* qubit instrument improve upon it when the early total is recorded?
