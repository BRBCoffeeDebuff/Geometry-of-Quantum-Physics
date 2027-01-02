# 91Z · How to use a blank that sometimes starts the meter

[Index](README.md) · [Prior work and test design](blanklimit-protocol.md) · [Program](blanklimit.py) · [Data](blanklimit-data.csv) · [Curves](blanklimit-curves.csv) · [Power](blanklimit-power.csv) · [Replay](README.md#replay)

**Send an empty trial with the same controls.** Read whether the meter has already started by the last early slot. If the chance of that event is at most 1%, the [nine-slot comparison](commonjump.md) still requires an error of at least **.48567** for every common payment size. The reader allowed to vary the amount can achieve .47266 under ideal conditions.

The issue is subtle. An early payment on a blank means that some trials can start while the excitation has yet to arrive. A coherent receiver might try to exploit that. For this pair of waves it can do just as well by tossing a coin at the start. On a selected fraction of launches, pay immediately. Use a receiver silent on blanks on all others. This is a performance statement. It does not say that the actual dark events come from independent coins.

![The safest floor falls as the blank allowance rises. Missing logs degrade the simulated ability to test the comparison.](blanklimit.png)

## Exact correction at a specified size

Use the [shared beginning and opposite endings](onememory.md), equal priors, total early probability $1/2$, early weights summing to one, final weight $\lambda>0$, and a single irreversible jump of chosen size $d\in(0,1]$ or no jump. The receiver starts independently and sees only the arrived modes. It now has permission to jump on a blank launch by the last early date with probability **at most** $\delta$. The very last reading after the sign arrives is free of this constraint.

Write $S_d=\min_X J_d(X)$ for the [silent optimum](commonjump.md), $B_d=(1+\lambda)[1/2-d(1-d)]$ for the score of always posting $d$ at the first date. Then
$$
 \boxed{J_{\min}(d,\delta)=S_d+\delta\min(0,B_d-S_d).}
$$
A receiver fitted once for all trials minimizes this expression over $d$. For the nine-slot case, optimizing each term separately gives the convenient, possibly looser floor
$$
 J\ \ge\ (1-\delta)\,.4873429352 + \delta\, .3203125 .
$$
This latter bound even holds for independent random selection of a policy and size before the launch, by averaging with each policy's actual blank probability.

### Why a blind start suffices

Let $X_i$ be the probability of a jump by early date $i$ on either signal. The two prefixes are identical. Let $v_i$ be the corresponding probability on a matched blank, and $P_i$ the mass that has arrived. Both cumulative probabilities are nondecreasing. A prefix effect has expectation at most $P_i$ on the occupied part. Cross terms with the vacuum-prefix contribution vanish by orthogonality of future number. Thus
$$
 X_i\le P_i+(1-P_i)v_i.
$$
Write $X,v$ for the last early values. At this date the remaining half-wave has opposite signs. In the two-label Gram of the paid event the off-diagonal is $X-v$, since the occupied contribution is $X-v/2$ and the late contribution is $-v/2$. The unpaid pair therefore has mass $1-X$ each and inner product $v-X$. Giving the controller its full purification can only help.

For the same $X$, early triggers already fix their contribution to final cost. On the unpaid pair, the positive eigenvalue in [91Y](commonjump.md) is now
$$
 d\left[(1-d)(1-X)+
 \sqrt{(1-X)^2-d(2-d)(v-X)^2}\right].
$$
A smaller absolute overlap can only help. The earlier the prior triggers, the better or equal the early score since the improvement per paid trial is $d(1-d)\ge0$.

* If $X\ge v$ and $v<1$, toss a coin of probability $v$ to start immediately. Otherwise use a silent receiver with early extraction $x=(X-v)/(1-v)\in[0,1/2]$. Its earliest schedule gives cumulative unconditional payments $\min(X,v+(1-v)P_i)$, at least every $X_i$. Its unpaid pair has exactly the same Gram as the original one. Optimize the remaining optical comparison.
* If $X<v$, use a coin of probability $X$, and otherwise wait until the end. The cumulative early probability $X$ dominates each earlier value, and the unpaid pair is orthogonal. If $X=v=1$, simply start every launch.

Thus some mixture of immediate payment and a silent strategy with mixing weight at most $\delta$ is at least as good as any proposed instrument. Optimize the silent branch and then the linear function of the mixing weight. Both endpoints are achievable. This linear result and [91W's square-root bound](payonce.md) concern different observables. The latter permits further changes on a flagged record. Here the jump has already settled the load.

### Where the argument breaks

Let the arrived half of each signal instead occupy distinct orthogonal modes for the two labels. Let the late halves also be distinguishable. Use one early reading of weight one and $\lambda=9/32$, with $d=1/2$ and $\delta=1$. The silent optimum is $.3125+.125\lambda$ by paying on early high and finishing high when necessary. Blind payment costs $.25(1+\lambda)$. Now pay on an early high **or** an empty prefix, and stay silent on early low. The early and late errors are both .1875. This beats either policy and every independent mixture of them. The shared prefix was essential.

## An operational version

Use the [registered test](blanklimit-protocol.md) with 300000 independent signal launches and 50000 randomly interleaved blanks. Allow no signal telling the receiver which type is due. Record cumulative amounts after all nine dates, measuring a blank start above .00025 through the eighth. With absolute reading error at most .0002 this identifies every true early jump if $d>.00045$. A smaller $d$ yields true high-trial losses alone of at least $(1+\lambda)(1-.00045)^2/2$ after weighting by the prior, safely above the stated floor. Clip reported loads to $[0,1]$. The resulting worst score error from metrology alone is at most $2(1+\lambda).0002$.

1. Count corrupted blank logs as starts. Take the exact one-sided .9975 binomial upper limit plus .0005, capped at one, as $\delta_U$.
2. Charge missing signals $1+\lambda$, retain silences at their observed amounts, and log all multiples and recovery flags. Add $.0015+(1+\lambda)\sqrt{\log(400)/600000}$ to the mean score.
3. Reject the common-jump performance hypothesis under the calibration assumptions only if this upper score is below the conservative floor at $\delta_U$. Combined one-sided risk is at most .005. Verify purity, clock gating, mode access, phase, incident labels, efficiency and drift against the remaining budgets. Without these controls a failed comparison could reflect leakage, extra excitations or a preparation tag. A classical noiseless field reader has different access to the incident amplitude.

Run **python3 -B LocalExchange/blanklimit.py** in the [pinned environment](README.md#replay), seed 91026. [320 simulated coherent filters](blanklimit-data.csv) have independent no-payment amplitudes on occupied and empty slots. Full terminal diagonalization, the matched coin and the optimal bound are ordered to $10^{-8}$. [Direct two-port checks](blanklimit-curves.csv) include delayed coins, which lose the earlier credit. With .01 false-start probability a simulated variable reader that blindly posts .5 on those starts rejects in .836 of 12000 repetitions at .8% missing logs and .082 at 1% missing. [Forecasts](blanklimit-power.csv) are simulated, with Monte Carlo errors reported separately.

**Decision.** Matched blank trials replace perfect vacuum silence in the test. This does not remove the single-excitation assumption or establish a physical unit of action. Detector performance agrees with ordinary quantum mechanics.
