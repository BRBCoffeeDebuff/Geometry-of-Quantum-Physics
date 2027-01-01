# 77V · How much delay error can the test tolerate?

[Index](README.md) · [Prior work and test design](slotguard-protocol.md) · [Program](slotguard.py) · [Data](slotguard-data.csv) · [Field checks](slotguard-mesh.csv) · [Leakage](slotguard-leakage.csv) · [Sampling](slotguard-samples.csv) · [Trials](slotguard-trials.csv) · [Replay](README.md#replay)

**Let a little less light reach the clock.** If the timing path is clearer than the interference path, the clock could receive a burst that the other measurement would underestimate. Equalize the losses too aggressively and genuine pairs disappear. The example below has a narrow range in which the trial remains useful.

Suppose 82% of the action reaches the interference measurement. Send 85% to the timing meter on its turns. If the eight delays can differ from their prescribed values by up to 10 ns **relative to each other**, shorten the largest accepted gap from 760 to 750 ns. The most action a passing wave can supply in the relevant interval is **.74266 unit**. The two payments require .75. A little more unaccounted loss or storage would consume this margin.

![Amount reaching the timing meter conditional on a check pass, and the success rate after loss. The gray region has no certified payment ceiling.](slotguard.png)

## Physical model and observable

Use [77U's random branch](eightparts.md) with exactly the original 8 microsecond gate, .12 microsecond payment allowances, capacity 1.25, endpoints and valid readings. Change only the gap cap to .75 and account for both paths. The intensity transmissions to the timing meter and sorter are $t$ and $c$. These are probabilities for a single photon. They are **squared** amplitude factors for the continuous wave. The check measurements now concern actual outputs including the check path loss.

For input slot $j$ write $f_j(u)=f(j+u)$ on $[0,1)$ with zero extension, where time is in microseconds. Before the ideal combiner let
$$
 g_j(u)=\sqrt c\, e^{i\theta_j} f_j(u-\delta_j).
$$
All output times including tails are collected. We allow arbitrary phase offsets in proving the continuous bound. The common shift is irrelevant. Let $s=\max\delta_j-\min\delta_j<1$. We require a true delay on each path, uniform losses, no mixing of additional times and a known common input. An arbitrary dispersive network or a system clipping the delayed edges does not have this representation.

## Why a guard works even for very sharp pulses

At a fixed mixer time $u$, the original times represented by two different slots are $j+u-\delta_j$ and $k+u-\delta_k$. These differ by at least $1-s$. Thus an interval of length at most $1-s$ contains at most one contributing coordinate at almost every $u$. The [one-coordinate argument](eightparts.md) applies to $g$ directly, even when the small shifts have completely changed the interference pattern. Denote the actual bright and total residual actions by $B,D$. The resulting bound on timing-arm action is
$$
 A_t(I)\le\frac{t}{c}\big(\sqrt{B/8}+\sqrt{7D/8}\big)^2,\qquad |I|\le 1-s.
$$
The same upper bound holds with $t/c$ replaced by an upper bound on the individual intensity ratios at corresponding times, provided every relevant input component reaches the sorter. Arbitrarily low absolute transmission need not break this inequality if the ratio is bounded. That situation can still destroy experimental power.

Use the measured thresholds 2.15 and .06. Require the true outputs on a good pass to satisfy $B\le2.30$ and $D\le.11$. With $s=.010$ the covering interval is at most $.75+2(.12)=.99$. For $c=.82$ the coefficient before $t/c$ is .71644731. Certification requires $t<.85840227\ldots$. This is sharp for the stated upper budgets in the worst case, since zero delay error and the [aligned extremizer](eightparts.md) are allowed. Failure of this sufficient test on a particular measured system does not imply that two physical payments are possible there.

The more general [Foucart–Liao theorem, Eq. 9](slotguard-protocol.md) gives a way to check a calibrated network. Let $R,S$ map the input to the measured bright and remaining amplitudes, divided respectively by $\sqrt{2.30}$ and $\sqrt{.11}$. Let $Q_I$ restrict the timing-arm field to the interval. The sharp squared radius for these two bounds is the minimum of $a+b$ over $a,b\ge0$ with
$$
 Q_I^\dagger Q_I\ \preceq\ aR^\dagger R+bS^\dagger S.
$$
Take zero observation map and use central symmetry. Complex fields can be treated as real pairs. In infinite dimensions require the cited joint lower bound on the measured maps for exactness. The displayed inequality by itself always suffices. It must cover every admissible $I$ and every relevant input channel. This is prior operator theory. In this case the guard avoids optimizing over waveforms.

## How it fails

* **Leave the old gap cap in place.** Shift the mixer input for slot 4 by .010 relative to slot 3, numbering from zero. At one mixer offset, two input times only .99 apart now coincide. The two-coordinate example of [77U](eightparts.md) with actual $B=2,D=.05$ puts .84105 units in the timing arm in just over .99 microseconds, about .42052 at each end. Start full. Pair the two marks with the outer edges of the two payments displaced inward by .12. The store suffices. On a 1,600-sample grid the required gap exceeds .75 by just .000625. There is no uniform small error argument based on small shifts alone for unrestricted inputs.
* **Forget one residual port.** Excite only the missed Hadamard row, with aligned delays. The visible outputs vanish. Scaling the field hides arbitrarily large action. This works with no phase error. Even without an exact blind direction, a poorly transmitted sequence of modes can destroy the estimate. A finite list of probes cannot certify all square-integrable inputs without a physical transfer model.
* **Use a communication experiment's loss correction.** [The reported GM4 device](slotguard-protocol.md) had about 20 dB net loss. This was a different configuration. A hypothetical .4 dB per stage for three stages and equal losses to the timing arm already brings the conservative success floor below the comparison ceiling. These losses cannot be divided out of the event record.

## Quantum reference and discrimination

The reference still has two photons in the same normalized constant mode. For one photon at the sorter, the probability of reaching any residual port is
$$
 p_D=c\left(1-\frac1{64}\sum_{j,k}
   (1-|\delta_j-\delta_k|)\cos(\theta_j-\theta_k)\right).
$$
Indeed the bright probability is the norm of the sum of delayed rectangles divided by the normalization, and total transmission is $c$. The mean absolute difference of two independent uniform slot selections is at most $s/2$. Integrate $2F(v)(1-F(v))\le1/2$ across the delay range for their empirical distribution function $F$. For phase representatives in an interval of width $\phi$, the average of $1-\cos(\theta_j-\theta_k)$ is bounded by the variance, at most $\phi^2/4$. Hence $p_D\le c(s/2+\phi^2/4)$. At $\phi=.05$ radians, $c=.82$, $s=.010$, the probability that either photon reaches the residual ports is at most **.009225** by the union bound. Loss to vacuum cannot push the bright output above two. This leaves at least .005775 of the check branch's .015 fault allowance for other harmful events if leakage uses the full bound. The [two-group example](slotguard-leakage.csv) comes close, at .0091933.

On the timing arm protect true times between .13 and 7.87 with true gap over .04 and at most .73. Allow timing error .01 per mark. The sorted uniform pair calculation gives
$$
 g=\frac{(7.74-.04)^2-(7.74-.73)^2}{64}=.1585921875 .
$$
Independent transmission $t$ and detector efficiency .79 give a factor $(.79t)^2$. Retain the .015 harmful-event ceiling per arm, conditional on the past. With the fair coin the quantum success floor is $(1+g(.79t)^2)/2-.015$. For $t=.85$ it is **.52075558**, against **.515** for the bounded continuous supply. Positive separation with these budgets requires $t>.77859$ approximately. The margin for a useful finite sample is narrower.

**Reject at 103,692 successes in 200,000 scheduled launches.** [Conditional tails](slotguard-trials.csv) give at most .000988 sampling risk plus .001 joint calibration risk and .98016 conditional power at the protected alternative. With exactly matched .82 transmissions power at the floor drops to .436. Other losses are diagnostic. Across the four registered decisions 77S–V, the allocated risks sum to at most .008 if all are run. All earlier [calibration and missing-event requirements](eightparts.md) remain. Add independent absolute measurements of differential delay, transmission ratio, per-slot phase, optical dispersion, clipping and residual-mode coverage. The example has not been verified in an instrument.

## Reproduction and decision

Run **python3 LocalExchange/slotguard.py** in the [replay environment](README.md#replay), seed 77022. The [explicit wave calculation](slotguard-mesh.csv) delays sampled rectangles and complex random signals, propagates the transform and searches all full-length guarded windows on five meshes. The rectangle overlap calculation agreed to $10^{-9}$ or better throughout 300 settings. The missing-port and one-sample violations persist on every mesh. Time-slice integration agreed to the same tolerance. [524,288 independent synthetic launches](slotguard-samples.csv) gave .15839 protected before losses and .00916 check leakage at the split setting, with standard errors about .00050 and .00013. Power calculations were checked with 100,000 simulated batches.

A measured timing guard replaces an unjustified continuity approximation. The remaining cost is a calibrated optical model covering all incident fields. A useful next question is whether **the unresolved waveform inside a slot can be made irrelevant** by physically using separate paths for the eight copies, with a comparison based on path occupancy rather than small time intervals.
