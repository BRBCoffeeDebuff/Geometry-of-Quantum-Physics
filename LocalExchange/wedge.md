# 80R · A finite but weak right-angle test

[Index](README.md) · [Prior work and test design](wedge-protocol.md) · [Program](wedge.py) · [Data](wedge-data.csv) · [Search](wedge-search.md) · [Settings](wedge-settings.csv) · [Tails](wedge-tails.csv) · [Sampling](wedge-trials.csv) · [Checks](wedge-grid.csv) · [Risk](wedge-risk.csv) · [Replay](README.md#replay)

**A finite test exists, but it is a poor experiment.** The previous [102.55° bound](freeaxis.md) assumed every possible last axis. Here a single preparation, one first axis and a lottery of 159 possible last axes already exclude an arrow that can turn at most 90°. The predicted gap is only **1.60 extra rewarded events per million launches**. That is a reason to seek a different test.

A reward just means that the two measured signs fit a rule chosen before the trial. The instrument never measures the hidden latitude or several last answers on the same launch.

![The finite setting list and the two very similar predicted event rates per million launches.](wedge.png)

## The experiment in measured quantities

Use the orthonormal frame $(e,k,n)$ of [80Q](freeaxis.md), set $D=1/10$, $\epsilon=\arctan D$ and $s=\sin\epsilon\,e-\cos\epsilon\,n$. Prepare this pure input. Read $n$ first, then choose a last axis independently after the update. Normalize each integer triple in the [setting list](wedge-settings.csv) to make that axis. Pick row $i$ with probability $|q_i|/S$ where $q_i$ is its signed integer weight and $S=32,584,764$. Give one reward if the first result is positive and the second sign agrees with the sign of $q_i$. Give zero otherwise, including missing or indeterminate records. Retain the raw signs, settings and all timestamps as well.

The plus branch probability is $\eta=(1-\cos\epsilon)/2=.002481405$. Conventional projectors give $P(+\mid +,b_i)=(1+n\cdot b_i)/2$. Therefore the per-launch reward probability is .001662718. The hidden model under test allows all preparation information, a hemisphere sign at each step and any turn at most 90° before the independent last choice. It gives at most .001661123 under ideal calibrated conditions. The coherent state preparation and nondestructive first instrument or corresponding repreparation must be specified. The latter need not preserve an underlying arrow, so a turn cap is a separate premise.

## One geometry constraint per latitude

On the positive first branch write $x$ in the [80Q coordinates](freeaxis.md). Then $\theta\in[\pi/2-\epsilon,\pi/2]$. Denote the coordinates of $x'$ by $(U,V,W)$. For $W>0$ put $X=-U/W$, $Y=|V|/W$. Each of the eight statements

$$
 B_m=\{X>D+(m/2)Y\},\qquad m\in\{2,3,4,5,6,8,12,16\}
$$

implies $|\lambda|>l_m=\arctan(m\cos\epsilon/2)$. Indeed, if $|\lambda|\le l_m$, the dot product is at most

$$
 \cos\lambda\,W\,[-X\sin\theta+\cos\theta+Y\tan|\lambda|]<0
$$

on $B_m$ by $\cot\theta\le D$ and $\sin\theta\ge\cos\epsilon$. This is incompatible with a 90° cap. Set $B_m$ false for $W\le0$. Consequently $P(B_m\mid +)\le H(l_m)$, with $H(l)=1-(2l+\sin2l)/\pi$. This step uses only the incoming law and movement limit. It assumes no outgoing cosine law.

## A finite certificate without hidden tomography

Let $I_i=1_{\{b_i\cdot x'>0\}}$, treating an exact tie as negative. These indicators can be defined for the same post-state because the model uses one arrow independent of the last choice. The [tail table](wedge-tails.csv) lists nonnegative integers $v_m$. The following inequality holds pointwise for all outgoing arrows, including the boundaries,

$$
 \sum_i q_i I_i - K-A\ \le\ \sum_m v_m1_{B_m},
 \qquad K=10,861,586,\quad A=1,192,326.
$$

It can be checked by small integer sums. The list contains the pole with weight $K$. For $W\le0$ the pole contributes nothing and the sum of the other positive weights is at most $K+A$. For $W>0$ set $h=.3$, $z=(X-D)/h$, $r=Y/(2h)$. Paired axes account for both signs of $V$. The nonpolar tests now have boundaries $z=i+mr$ with integer intercepts and slopes, or $r=j/4$. The right-hand indicators have boundaries $z=mr$. At each $r$ sort the thresholds and add their signed weights as $z$ increases, subtracting the tail weights. All coincident thresholds are crossed at once. The score exactly on a threshold is its value just before the jump.

The order changes only at pairwise line intersections and the vertical breaks. The [verifier](wedge.py) enumerates all 140 nonnegative rational breakpoints including zero, a representative between each consecutive pair and one past the last. It checks 36,390 interval scores using integers and obtains maximum $A$. Using the rounded optimization intercept directly would have missed by two integer units. The published intercept uses the exact maximum. Changing the tie convention requires a corresponding check.

Now average the inequality over the actual post-state. Adding $9,669,266$, the sum of absolute negative weights, converts the left score $\sum_i q_i I_i$ to a count with positive rewards. Divide by $S$ and multiply by $\eta$. The resulting conditional ceiling before this last multiplication is .6694282221 compared with .6700711657 for the quantum probabilities. Interval arithmetic encloses their difference between .00064294361 and .00064294363. No trial is conditioned away in the observable comparison.

## Search, negative results and reproduction

Run `python3 -B LocalExchange/wedge.py` for the certificate and tables. Add `--discover` to repeat the final four exploratory optimizations instead. The verification uses the frozen list and does not depend on the optimizer. The design search maximized a signed probability discrepancy subject to the pointwise bound with nonnegative charges for the tails and an absolute coefficient budget. It was performed on model predictions, with no laboratory data.

The [exploration log](wedge-search.md) records the unsuccessful single-cutoff and multiple-cutoff families. A positive result only at $D=0$ is physically useless because the branch is then impossible. For the retained nonzero angle the final search reproduced the rounded coefficients independently of the exact enumeration. A separate floating point mesh checks transcription and cannot certify boundary feasibility.

Seed 80018, 370,000 conditional draws per model. A disk redraw gave a .670332 reward fraction with standard error .000773 and maximum sign error below .000476 on three held-out directions. Leaving the arrow alone gave .635303 and the fixed pole .591141. The sampling errors are too large to resolve the small separation. The exact certificate carries the result.

For a prospective single frozen comparison, suppose the absolute reward probability bias is at most $2\times10^{-7}$ for both models. Reject the capped model at 106,659,542 or more rewards in 64,178,498,626 independent launches. The binomial false rejection and miss probabilities are each below .000102. This precision would require independent control of the incoming distribution, rare branch, setting lottery, sign convention, missed events, timings and angular alignment. Small angle errors need not induce small probability errors for an arbitrary distribution concentrated on sign boundaries. No calibration at this level is available. The exploratory variants must not be searched over again on the same laboratory data without a multiple-testing correction.

**Decision.** A finite mathematical distinction survives. The instrument required to exploit it would be excessively demanding. The standard two-projector formula is much simpler. Next restrict attention to one fixed pair of axes and find which stricter turn limits it can actually test.
