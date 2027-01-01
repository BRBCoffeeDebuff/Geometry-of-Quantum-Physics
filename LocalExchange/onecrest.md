# 75I · Every pair can pass while one history fails

[Index](README.md) · [Prior work and test design](onecrest-protocol.md) · [Program](onecrest.py) · [Data](onecrest-data.csv) · [All pairs](onecrest-pairs.csv) · [Trials](onecrest-trials.csv) · [Replay](README.md#replay)

Run three separate groups of launches. Stop the first group early, the second in the middle and the third late. No wave is measured twice. Here are six possible observations.

| Stop | Arm-one probability | Mean sign after mixing |
|---|---:|---:|
| 1 | $4/13$ | $12/13$ |
| 2 | $1/2$ | $2/3$ |
| 3 | $9/13$ | $12/13$ |

Choose **any two rows** and there is a random forward half-turn that fits them. Yet no forward program can fit all three, even if we throw away the arm populations. The interference signal has to climb too much.

![Three points on the semicircle and the two rises that exceed a single crest](onecrest.png)

This is a consequence of one fixed orientation of the two wave components. Reversals, relative phase changes or a source that responds to the chosen stop require separate diagnoses.

## Where the pair tests fail

Use the [75H](orderedarc.md) real wave. Let $T_i$ be its arm-one intensity fraction at stop $i$. The signed $X$ mean conditional on this wave is $2\sqrt{T_i(1-T_i)}=\sin\theta_i$. It can be read by mixing on a balanced analyzer and subtracting normalized intensities, or by averaging binary outcomes with the usual quantum probabilities.

Put $a=4/13,\ b=9/13$ and $p=13/18$. For stops 1 and 2 take $T_1=a$ and $T_2=a$ with probability $p$, otherwise $T_2=1$. For stops 2 and 3 take $T_3=b$ and $T_2=b$ with probability $p$, otherwise $T_2=0$. For stops 1 and 3 use the fixed pair $a,b$. Each program gives exactly the requested two rows. The two laws for the middle stop are incompatible with having both fixed outside stops.

In fact the two outside points are pure, lying on the upper boundary of the disk. Strict concavity forces their populations in every launch. Any forward history must stay between them in the middle, giving a signed mean at least $12/13$. Even allowing other histories anywhere on the same semicircle, a fraction at least $1-(2/3)/(12/13)=5/18$ must fail. This is attained by sharing the middle population equally between $a,b$ with total weight $13/18$ and between $0,1$ with the remaining weight. The outer stops stay fixed.

## Exact test needing only the mixer

Let $y_i$ be the unconditional signed mean at each stop and append zeros at both ends. For a specified finite list there is a common ensemble of forward half-turns with those interference means exactly when

$$
 y_i\ge0,\qquad R(y)=\sum_{i=1}^n (y_i-y_{i-1})_+\le1.
$$

Each forward sine profile rises at most once and never above one. Convexity gives necessity. For sufficiency, at every height $u>0$ split the indices where $y_i\ge u$ into consecutive runs. Each run defines a path with angle zero before the run, $\pi/2$ on it, and $\pi$ afterward. Join between stops continuously. Weight it by the height increment. Each new run at height $u$ begins at a rise spanning $u$, so integration uses exactly $R(y)$ mass and reconstructs every $y_i$. The leftover mass can traverse the whole arc between stops. This is the optical realization of the [known interval polytope](onecrest-protocol.md). There is no speed limit in the premise.

For the three rows the total rise is $12/13-2/3+12/13=46/39$. Even every three-stop check can miss a longer failure. The five means $.6,.3,.6,.3,.6$ have total rise 1.2 while the largest alternating triple is .9.

## Smallest fraction that must depart from the rule

Suppose $0\le y_i\le1$. Allow exceptional histories to move anywhere on the same semicircle, including backtracking. For interference data alone the exact minimum exceptional mass is

$$
 r_*=\max\left(0,\ \max_{k\ge2,\ i_1<\cdots<i_{2k-1}}
 \frac{y_{i_1}-y_{i_2}+\cdots+y_{i_{2k-1}}-1}{k-1}\right).
$$

An empty inner maximum adds no constraint. A forward history contributes at most one to any alternating sum of this form. An unrestricted history contributes at most $k$. This proves the lower bound.

For sufficiency take $r=r_*$. The contribution $g_i$ from the forward part must stay in $[(y_i-r)_+,\min(y_i,1-r)]$. Start at zero and at each index move the previous value only as far as necessary to enter this interval. Every strict rise ends at $y_i-r$, every strict fall ends at $y_i$. Read the successive peaks and intervening valleys of the resulting trace, omitting plateaus and any final descent. If there are $k$ peaks its total rise is the corresponding alternating sum of the $y_i$ minus $kr$. This is at most $1-r$, also for one peak. The no-rise case is immediate. Decompose $g$ by the run construction and fill its mass to $1-r$ with invisible turns. The remaining vector $y-g$ lies in the cube $[0,r]^n$ and can be produced by a mass $r$ of arbitrary paths. No attainment of these bounds for a more constrained detector follows.

The interference-only minimum is $7/39$ in the table and .1 for the five-stop example. These are mathematical minima at the exact means. Measurements with uncertainty require lower confidence limits and a declared orientation. Permitting the opposite sign at the middle stop invalidates the same-semicircle fraction.

## Replication and test

Run the program in the replay environment. It propagates the explicit paths by matrix exponentials, compares the fraction formula to a linear program on all binary patterns and checks the constructive decomposition. Arbitrary profiles in the unit cube are mixtures of such patterns. The run proof justifies restricting the forward portion to interval patterns. There are 60 random controls through ten stops. Errors were below $10^{-8}$. Enumeration is deterministic.

For the single registered three-stop contrast use 8,192 independent launches per stop. Count every sign, record misses as zero successes before converting the positive fraction to twice that fraction minus one, and keep timing. Check orientation, source independence, mixer gain, stop errors and loss to a combined .005 binary probability bias per stop. Reject if

$$
 \hat y_1-\hat y_2+\hat y_3>1+.03+\sqrt{6\log(1000)/8192}=1.10113
$$

approximately. The one-sided Hoeffding budget is .001. In 20,000 simulations per case with seed 75009 the adverse boundary never rejected, while the adverse example always rejected. A sign reversal control also always rejected. For a data-selected alternating sum use simultaneous intervals instead. With $n$ stops and $m$ independent launches per stop, subtract $(2k-1)(.01+\sqrt{2\log(2n/\alpha)/m})$ from each sum before applying the fraction formula for a conservative simultaneous lower bound at error $\alpha$.

**Decision.** A single calibrated interference analyzer tests the entire finite list under a fixed orientation. Pairwise testing loses the common distribution of histories. The next issue is whether the restriction to one semicircle is doing the explanatory work.
