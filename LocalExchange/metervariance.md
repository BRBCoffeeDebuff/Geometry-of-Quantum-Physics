# 84M · What an average hides

[Index](README.md) · [Prior work and test design](metervariance-protocol.md) · [Program](metervariance.py) · [Data](metervariance-data.csv) · [Products](metervariance-pairs.csv) · [Variances](metervariance-contrasts.csv) · [Profile](metervariance-profile.csv) · [Precision](metervariance-trials.csv) · [Replay](README.md#replay)

**Averages forget who shared.** Imagine the two otherwise exclusive records $(1,0)$ and $(0,1)$ soften to $(.7,.3)$ and $(.3,.7)$. Their average is unchanged. But multiplying the two readings gives .21 both times, where before it gave zero. Does the real sweep supply both sides of this example equally often?

To leading order, yes. Each close pair occurs just as often in one order as the other. The resulting error cancels from every mean. It adds in every product of distinct readings. This offers a continuous measurement that needs no cutoff for a large deposit.

![The average errors are much smaller than a score formed from products. Opposite signs cancel in the mean while the product stays positive.](metervariance.png)

For the original three-port pulse at duration 512 the two numerical runs put the score near .032. The largest individual mean error was below .00041. An apparatus assigning the whole action to just one meter each time could match the means closely while giving a zero score.

## A prediction for every linear contrast

Use [84K](sharingpair.md) with fixed $m\ge3$, equal links, fixed strictly positive nominal probabilities $p$ and the same uniform input and pulse profiles. Let $q$ denote the vector of **port** fractions alone, and $q_0$ the center. Compute per run
$$
 S=\left(\sum_i q_i\right)^2-\sum_i q_i^2
   =2\sum_{i<j}q_i q_j .
$$
It is in $[0,1]$, with no division by transmitted action. Complete central retention gives zero. Keep the separate center reading.

Put $\epsilon=T^{-n/(n+1)}$, with $B$ the common integral in 84K. In [84L, Eq. (2)](threemeters.md) take two tones at scaled offsets $0,z$, and write $l(z)$ for the second population. Define
$$
 J_*=\int_0^\infty l(z)(1-l(z))\,dz,\qquad
 a_T=2B J_*\epsilon,\qquad H=\operatorname{diag}p-pp^\top .
$$
Here $J_*$ is a scalar integral. The predictions are
$$
 E q=p+o(\epsilon),\quad E q_0=o(\epsilon),\quad
 E(q_i q_j)=a_T p_i p_j+o(\epsilon)\quad(i\ne j),
$$
$$
 E S=a_T(1-\|p\|^2)+o(\epsilon),\qquad
 \operatorname{Cov}(q)=(1-a_T)H+o(\epsilon).
$$
Thus the variance of **any fixed nonconstant** contrast of deposits shrinks by the same relative amount at first order compared with a categorical assignment. The matrix is singular along the total, as it must be at leading order. This result alone gives no second-order rate for the means.

## Proof and a more general comparison

Include the center as coordinate zero of $Q=(q_0,q)$. For a Lipschitz function $F$ on the closed simplex subtract its value at the ideal unit vector $e_w$ of the lowest frequency. Write $M_F$ for the Lipschitz constant in the sum norm. Then
$$
 |F(Q)-F(e_w)|\le 2M_F(1-q_w).
$$
The off-winner fraction is the **square** of the norm in all other modes. By [84K, Step 2](sharingpair.md), with first gap $D$, it is bounded by $C\min(1,(D/\epsilon)^{-2(n+1)/n})$. Here $D\le1$ absorbs the additive tracking term. This integrable tail replaces the compact support that worked for hard cuts.

For the change of variables in [84J](twolow.md) and 84K, $D=b_2(a)\epsilon z$ with $b_2$ from 84L. The inverse derivative $dv/dD=(1+t_{(2)})^2$ stays bounded even away from ties because $t_i\le 1/p_i$. Hence the integrand divided by $\epsilon$ after the Jacobian is dominated uniformly by a constant times the integrable tail in $z$. Use the fixed remaining simplex as in 84K, and set the integrand to zero outside its feasible range. The limiting deposit for first $i$, second $j$ is $(1-l)e_i+l e_j$, with all other entries zero. Since $E F(e_w)=\sum p_i F(e_i)$ by the [known selector](twolow-protocol.md), dominated convergence gives
$$
 \lim_{T\to\infty}\frac{E F(Q)-\sum_i p_i F(e_i)}{\epsilon}
 =B\sum_{i\ne j}p_i p_j\int_0^\infty
 [F((1-l(z))e_i+l(z)e_j)-F(e_i)]\,dz .
$$
This is a sum over ordered pairs. For linear $F$ terms cancel in opposite orders. For any convex $F$ the sum is nonpositive by the chord inequality applied to each order. For a distinct-port product only two orders contribute and both give $J_*$. Finiteness follows from the same tail and positivity from continuity at the equal split. Finally $q_i^2=q_i-q_i q_0-\sum_{j\ne i}q_i q_j$ and $0\le q_i q_0\le q_0$ give the covariance claim. A single unit input with ideal number readout in standard quantum mechanics would instead have diagonal second moments equal to its probabilities and all off-diagonal products zero on each shot.

## Computation and failed controls

The [reduced check](metervariance-profile.csv) uses real Bloch rotations about $(y^4,0,z)$, starting in the upper instantaneous eigenvector at finite $L$, and Simpson integration over positive $z$. Starting this way has the same limit as the bright vector since their difference is $O(z/L^4)$ for fixed $z$. At $L=8$ the last two steps .001 and .0005 give $J_*$ near .5688042 and .5688044 on $[0,64]$. Truncating at 4 gives only .55230. These are estimates, with no rigorous remainder based on the last sample. There is no fit to the full sweep.

| Inputs | Duration | Leading $E S$ | Two scrambled estimates | Largest raw mean errors |
|---|---:|---:|---:|---:|
| 60/30/10 | 128 | .09791 | .10520, .10518 | .00526, .00539 |
| 60/30/10 | 512 | .03230 | .03236, .03199 | .00022, .00041 |
| 60/30/10 | 2048 | .01065 | .01055, .01053 | .00049, .00057 |
| 50/25/15/10 | 512 | .04276 | .04352, .04431 | .00087, .00386 |

The 128 score shows appreciable finite-time error. At 2048 the raw mean error increases on these grids, unlike the score. Subtracting the hidden ideal answer on each numerical draw and adding back its known mean **does not reliably improve** the quadrature. It is a simulation diagnostic only. Scrambles 84130 and 84131 use nested 2,048 to 8,192 point sets and the [84K propagator](sharingpair.py). The 512 first-port variance in the first run is .22567 against the hard .24 and leading .22564. See [all contrasts](metervariance-contrasts.csv), [pair products](metervariance-pairs.csv) and [replay](README.md#replay). Turning off the last link forces a .10 mean discrepancy. A scalar power-law correction cannot rescue that control. The first plotting pass reused the profile variable for a full array. Separate arrays now preserve the two calculations.

## Readout and a rejection rule

At the turn, calibrate each port and center against the independently prepared action. Form the product score per launch before averaging, correcting separately characterized correlated offsets and bounding residual error. Suppose independent launches, scores in $[0,1]$, and a verified bound $b$ on total systematic shift including any clipping, missed attempts and drift. Then with 95% coverage,
$$
 |\bar S-E S|\le b+\sqrt{\log(40)/(2N_{\rm trials})}.
$$
For a single preselected 60/30/10 run at 512, take $b=.00403738$ and 113,153 trials for error about .00808. Reject a calibrated all-or-one model with zero sharing if the observed score exceeds that error. For a calibrated finite-sweep prediction include its own uncertainty and reject only if intervals are disjoint. The [precision table](metervariance-trials.csv) scales the design to other settings. It treats each as a separate candidate, so choose one before observing data or adjust the confidence level for multiple tests. No asymptotic estimate alone gives that finite calibration.

Classical waves with the same switch give the same score. One ideal photon count supplies no simultaneous meter product. Next ask which repeated measurements can access the score and what extra assumption repeated use of the same hidden configuration would cost.
