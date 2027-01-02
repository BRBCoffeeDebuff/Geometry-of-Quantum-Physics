# 74S · One plan for every pair and division

[Index](README.md) · [Prior work and test design](unequalclock-protocol.md) · [Program](unequalclock.py) · [Data](unequalclock-data.csv) · [Quadrature](unequalclock-quadrature.csv) · [Domain](unequalclock-outside.csv) · [Checks](unequalclock-checks.csv) · [Trials](unequalclock-trials.csv) · [Replay](README.md#replay)

**Sharing an instruction before the pulse arrives can mimic every two-arm split.** Give the readers a common random cutoff between 50% and 100%. When one input exceeds it, let that reader take over and make the other stay silent. When neither exceeds it, run the old equal-input plan. At 70/30 the stronger arm gets 40% of the launches outright and half the remaining 60%. It wins 70% in all.

There is a cost. A tiny change in the input can abruptly cancel or advance a particular reader's report. We can test for this even when individual cutoffs are hidden. A device with a known limit on how fast its **planned time changes with input** must sometimes produce two marks, wait until very near the deadline or miss. The test below uses three settings and no access to the seed.

![Double rates fall away from equal input under the cutoff plan. A continuous alternative for a known pair changes extremely fast near the deadline.](unequalclock.png)

## A common schedule and its exact worst case

Keep the [three stations, random seeds, independent settings and rules for inhibition](stopdelay.md). Any pair may be used, with inputs $p$ and $1-p$. Zero input is silent. A permanent mark can first stop another $d$ gate lengths later, with perfect cancellation allowed at equality. Write
$$
 D_*=\max\left(0,\max_{0\le s\le1-d}\left[F(s+d)-\tfrac12F(s)-\tfrac23\right]\right).
$$
Require first-report probabilities by time $t$ of $pF(t)$ and $(1-p)F(t)$ with the same continuous strictly increasing CDF from zero to one. At $p=1/2$, [74R](stopdelay.md#proof-and-a-schedule-attaining-the-optimum) forces a double rate of at least $D_*$ on average over pairs. Hence it bounds the worst case below.

Draw the two times $A,B$ of that construction at the specified delay. Randomly assign $A,B,\infty$ as the ordinary plans, and $A,B,A$ in the **same order** as the faster plans. Each faster plan alone has law $F$, since $2F_A+F_B=3F$. It never makes a reader later. Independently draw a shared $h$ uniform on $(1/2,1)$. Each station uses its own share $z$ only.

| Input | Time |
|---|---|
| $z<1-h$ | Silent |
| $1-h\le z\le h$ | Ordinary |
| $z>h$ | Faster |

For any selected pair both are ordinary with probability $2\min(p,1-p)$. In this case the label is fair and independent of the first time, with double rate $D_*$. Otherwise only the larger input reports, again with law $F$. These mixtures give the required probabilities at every time and
$$
 D(p)=2\min(p,1-p)D_*.
$$
Thus the **minimum worst rate** is exactly $D_*$. No claim of separate optimality at every division is needed. This uses one random permutation, two shared real draws, a calibrated clock and a stop signal. The ideal quantum comparator uses one occupied spatial superposition, arm detection and the same delay law, giving zero doubles. Neither first-time calculation pays for a mark.

**Failed extension.** With three equal inputs, all three stay silent if $h<2/3$, probability $1/3$. Otherwise the first time is $A$. This plan fails on both completeness and timing. The [other three-arm examples](unequalclock-outside.csv) retain the missed trials.

## What a bound on sensitivity buys us

Fix one pair. Couple the counterfactual inputs by using the same seed, including private randomness. Let each potential time **clipped to one**, assigning one also to a miss, change by at most $\omega(r)$ for a share change of at most $r$. Require this for each seed. No ordering or derivative sign is needed. Set $\delta=2\omega(r)<d$ and $0<r<\min(p,1-p)$. Denote by $P_i(z)$ the unconditional probability reader $i$ is first by the deadline at input $z$, using a fixed tie convention. Then
$$
 \boxed{P_i(p+r)-P_i(p-r)\le
 \Pr_p(\text{double or first time at least }1-\delta).}
$$
A miss has infinite first time. To prove it, consider a seed outside the event on the right. The earlier time is strictly below $1-\delta$. A later time in the gate less than $d$ behind it would have made a second mark. So the clipped separation exceeds $\delta$, even if the later time was beyond the gate. Neither neighboring setting can reverse that ordering or send the earlier reader past the deadline. A positive change of the first indicator requires the event on the right. Integrate. The result concerns potential **commitment times** before any veto. The three actual settings can be tested on independent launches.

If the specified label and time law holds,
$$
 D(p)\ge 2r-\big[1-F(1-2\omega(r))\big].
$$
For the rotation $F(t)=1-\cos^4(\pi t/2)$ the bracket is $\sin^4(\pi\omega(r))$. A uniform bound $\omega(r)=Kr^\alpha$ with $\alpha>1/4$ forces a positive double probability at **every interior setting for every positive delay**. Choose sufficiently small $r$. Continuity alone is weaker.

### A continuous escape for one known pair

Use thresholds $U,1-U$ for a fixed pair with $U$ uniform. At local input $z$ and threshold $v$, cross at $F^{-1}(v/z)$ if $v\le z$, and miss otherwise. Exactly one reader crosses almost surely, since a deadline tie requires $U=p$. The first arm crosses by $t$ when $U\le pF(t)$ and similarly for its partner. On $z\ge\epsilon>0$ the clipped argument $\min(1,v/z)$ is uniformly Lipschitz with constant $1/\epsilon$. The inverse CDF is uniformly Hölder of order $1/4$. Indeed $F'(t)\ge c\,t(1-t)^3$ for some $c>0$. On the central half of an interval of length $\ell$, both factors $t,1-t$ are at least $\ell/4$ and one is at least $1/2$. Integration gives a CDF increment at least a constant times $\ell^4$. The fourth root near the deadline is necessary for this example. This proves sharpness on compact interior intervals for a **known pair**. Three stations cannot all have pairwise complementary uniform thresholds, since that would fix all three at $1/2$.

## Prospective test and independent checks

Use one fixed pair, $d\ge .10$, a per-seed Lipschitz constant at most one, and the difference of first rates at .54 and .46 minus the union rate at .50 with cutoff .92. The ideal exclusive record predicts $.08-\sin^4(.04\pi)=.0797532\ldots$. Independently calibrate the share steps, gate and earliest possible stop. Check the slope bound from the circuit or by replaying held seeds over the operating domain. A smooth mean time is insufficient. Include uncertain deadlines, losses, multiple counts and timestamp errors in the union or a prevalidated absolute bias budget of .002 per rate. With 16,384 independent launches per setting reject this timer class only above
$$
 .006+\sqrt{3\log(1000)/(2\cdot16384)}=.0311480\ldots
$$
by one-sided Hoeffding at .001 for the one registered score. If input steps or sensitivity are uncertain, use the worst certified $\delta$ and change the late cut before testing. All 20,000 synthetic ideal batches with adverse bias passed the cut, no biased boundary batch did. This tests a response restriction. A discontinuous classical comparator can pass the same test as a quantum device.

Run `python3 -B LocalExchange/unequalclock.py` in a disposable copy. Seed 74019. Direct simulations cover all six ordered pairs, ten divisions and three delays with 120,000 draws per setting. Every first-label/time and double-rate error was below .008. The 40 and 120 point product meshes sum all permutations separately. They are quadrature, not trials. The pathwise test had zero violations for bounded slopes with or without misses. The fourth-root control violated the **unit-slope** test on about 8.02% of seeds. An initial diagnostic treated some planned times beyond the deadline as second marks. Requiring both reports in the gate corrected the with-misses union rate from .222258 to .221992 and left zero violations. The corrected code and tables are linked above.

**Decision.** The half-input limit suffices for all divisions between two active stations. A new premise about smooth response gives a stronger, experimentally different restriction. Next, require the same three local devices to cover the full triangle of input shares.
