# 65A · What a cycle counter costs a clock dial

[Index](README.md) · [Prior work and test design](cycledate-protocol.md) · [Program](cycledate.py) · [Data](cycledate-data.csv) · [Frontier](cycledate-curve.csv) · [Trials](cycledate-trials.csv) · [Replay](README.md#replay)

A clock dial shows the same position on its next visit. Could we add a counter telling us which visit it is and keep all of the dial's ability to read phase?

For the [two-window test](lastdate.md), the best possible dial leaves the counter guessing. If the counter must distinguish the two visits perfectly, a four-position device has to lose about **.13335** in the sum of the two window scores, whose ideal total is 3. The familiar two-path comparison alone gives only .0625. We constructed an analyzer that reaches the larger cost in this model.

![The exact loss for a cycle guess exceeds the estimate from endpoint interference alone. The optimal device trades some phase score for a higher date score.](cycledate.png)

This statement is about one joint readout of specified orthogonal waves. A binary counter that only distinguishes two chosen dates is easier to build than an absolute clock.

## What is tested

Use $n+1$ orthogonal modes and the same measurement on all preparations. On each record read a date modulo $n$, an angle and a bit. Keep the two shortfalls summed in $D$ from [64Z](lastdate.md) and let $p$ be the bit's mean accuracy when the endpoints $0,n$ are equally likely. Write $T=2p-1$. The decision may use the entire report. Independent guessing gives $T=0$. No time covariance or connection of the angle to energy is assumed.

The endpoint interference obeys $C_n\le\sqrt{1-T^2}$. Indeed let the two endpoint report laws be $p_0,p_n$. Positivity bounds the interference by their affinity. Cauchy–Schwarz applied to the product of the difference and the sum of their square roots gives total variation at most the square root of one minus squared affinity. Any guessing advantage $T\ge0$ is bounded by this total variation. Thus with $r=1/\sqrt n$,
$$
 D\ge (r-r^2)(1-\sqrt{1-T^2})/n . \tag{1}
$$
The [standard two-path inequality](cycledate-protocol.md) loses information about the intermediate dates. A common receiver faces a stronger restriction.

## Sharp solution with one real minimization

For weight $\lambda\ge0$ define $H(\lambda)=\max(\lambda T-nD)$. The following formula gives every supporting line of the lower boundary. Put $m=n-1$ and let $u$ be the all-ones column of length $m$. For $i=0,1$ define
$$
 B_i(b)=[2(1+r)+b]I-2uu^*/n-2i\,e_1e_1^*,\qquad
 z_i(b)=u^*B_i(b)^{-1}u/n^2,\qquad d_i=r-1/n+i .
$$
Here $i$ is the integer indicating the type of date label. Choose $b$ so $B_1(b)$ is positive definite. Then
$$
 \boxed{H(\lambda)=\min_b\left\{mb+2\max_{i=0,1}
 \left[z_i-d_i+\sqrt{z_i^2+\lambda^2/4}\right]\right\}.} \tag{2}
$$
For a **perfect** bit replace the square root by zero. The resulting minimum is $-nD_{\min}(T=1)$. For a required $T$ in $[0,1]$ the minimum $D$ is $\sup_{\lambda\ge0}[\lambda T-H(\lambda)]/n$. Randomly flipping bit outputs allows every lower advantage at the same cost, and mixing devices gives a compact convex feasible set as shown below.

### Why the calculation covers every receiver

Rephase the effect matrices by the angle as in [64Z](lastdate.md). Sum them separately for each guessed date $g$ and bit $h$ to give positive matrices $Y_{gh}$. Their combined diagonal is one. This finite description is exact for the scores. Given **any** such family, distribute each matrix equally over $n+1$ phase roots. Undo the rephasing at each root. All off-diagonal elements of the total cancel because the nonzero differences of date indices have magnitude at most $n$. The resulting effects sum to the identity and reproduce the chosen matrices after correction. This also proves compactness.

Write $L_g=L_0+L_1$ for the two deficit matrices of 64Z at label $g$, and $Z=|0\rangle\langle0|-|n\rangle\langle n|$. Then $nD=\sum\operatorname{tr}L_gY_{gh}$ and $T=\sum(-1)^h\operatorname{tr}(ZY_{gh})/2$ for bit zero indicating the first endpoint. The optimum is a finite semidefinite program. Pricing the unit diagonal by a real diagonal matrix $R$ gives the dual
$$
 \min\operatorname{tr}R,\qquad L_g+R-(-1)^h\lambda Z/2\succeq0
 \quad\text{for every }g,h .
$$
Strict feasibility follows from equal positive multiples of the identity in the primal and a sufficiently large identity in the dual. Hence the minimum equals the maximum. Reflection and permutation of the middle dates allow averaging to $R=\operatorname{diag}(a,b,\ldots,b,a)$. There are only two cases, $g=0$ and a middle label.

For bit zero the middle block is $B_i$. It must be strictly positive. At the singular boundary its lowest eigenvector has strictly positive entries, by the strictly negative off-diagonals or the scalar case. The nonzero coupling $-u/n$ to each endpoint then precludes positivity of the whole matrix. Eliminate this block. The two remaining diagonals are $a+d_i-z_i\mp\lambda/2$ and their coupling is $-z_i$. Their smallest eigenvalue gives exactly (2). With a perfect bit each matrix has zero diagonal and hence zero row at the incorrect endpoint. Delete that coordinate in the primal and dual, so the only remaining test is $a+d_i-z_i\ge0$. Strict feasibility holds on the reduced supports. The scalar minima exist since the objective diverges at the singular boundary and at positive infinity.

### Constructive check

For each active type take a null vector of the reduced two-endpoint matrix with nonnegative entries $l,r'$ normalized by $l^2+r'^2=2$. Restore its middle by $(l+r')B_i^{-1}u/n$. For a perfect bit use $l=\sqrt2,r'=0$. Reflect the endpoints for the other bit and distribute middle labels uniformly. At the minimum, a mixture of active types makes the mean squared middle norm equal to $m$. To see this, the derivative of the corresponding objective branch is $m$ minus that squared norm by differentiating the inverse and the square root. At a tie the one-sided derivatives enclose zero. Normalization of the endpoints and symmetry now give diagonal one. Use the phase-root construction to obtain the actual analyzer. This also explains the scalar search in the program.

## Four-date design

| Cycle accuracy | Date score per window | Phase score per window | Total lost score |
|---|---:|---:|---:|
| .500000 | .750000 | .750000 | 0 |
| .885746 | .771596 | .712374 | .032059 |
| 1 | .806928 | .626397 | .133350 |

For $\lambda=.5$ the maximum $W=.5T-4D$ is .25750805. A secret family flag enabling a separate perfect endpoint reader with an ideal dial on all the window tests gives .5. The [simulated scores](cycledate-trials.csv) are .22946 for the optimized device and .50338 with the switch. A classical linear network of analysis rows has the same intensity means. A normalized single-excitation quantum measurement gives these row probabilities. Both require an apparatus able to implement the intended modes.

**The registered power calculation failed.** With 200,000 independent launches per family and .04 adverse bias, rejecting for excess above .22 has false rejection risk at most $\exp[-2(200000)(.18)^2/321]<3\times10^{-18}$ plus calibration risk. Here the score ranges are $4,12,4,12,1$. But the switch has a nominal excess of .24249. Subtract .04 and it can fall below the threshold. Its simulated rejection proves no power guarantee. For a future independently registered run, a .13 excess threshold gives risks below .000042 for false rejection and .00144 for missing this switch under the same assumptions. This revised threshold is a design calculation only.

Randomize all five preparation families, blind the device, log joint outputs and assign invalid scores zero, including their effects in the budget. Calibrate clock drift, mode phase, losses, false reports, multiple excitations and memory independently. Use **python3 -B cycledate.py**, seed 65001. Propagated row measurements attain the scalar dual within $10^{-8}$ over the [grid](cycledate-data.csv). All reconstructed dual matrices have smallest eigenvalues above $-10^{-8}$. The column named dual subtracts the constant $\lambda$ from (2) for numerical stability, using the reduced value directly for a perfect bit.

**Rounding check.** The [rational calculation](checks/deadline_bound.py) prices every label and bit separately with a slight upward rounding of the two diagonal multipliers. For the other side it takes decimal approximations to the constructed rows as exact rationals, divides the effect weights by their largest combined diagonal, then fills each deficit with a single-coordinate effect reporting that date and the correct visit at either endpoint. Spreading the effects over the five phase roots as above gives an exactly normalized measurement. Scoring the two windows directly brackets both optima,
$$
 .25750804866<H(.5)<.25750804868,\qquad
 .13334979755<D_{\min}(T=1)<.13334979756 .
$$
The displayed .13335 rounds up slightly and would be too strong as a literal lower bound.

At zero deficit even a complete extra record cannot distinguish the two visits. An absolute timestamp translating by a nonzero interval cannot have identical normalized distributions on the real line, since a probability cannot be periodic. How much real timing uncertainty is needed as the deficit tends to zero?
