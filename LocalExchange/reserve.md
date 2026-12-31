# 67M · A lower bound on needed reserves

[Index](README.md) · [Prior work and test design](reserve-protocol.md) · [Program](reserve.py) · [Data](reserve-data.csv) · [Checks](reserve-check.csv) · [Trials](reserve-trials.csv) · [Replay](README.md#replay)

**How much energy would a receiver need in reserve?** Imagine watching two bowls fill and drain. When both drain at once, the same rainfall can help both. When one drains repeatedly it needs a bigger supply or more water saved. Bookkeeping works for drops of any size.

In a simulated record of 384,000 launches the largest local store would have to hold **at least .803** in our chosen energy units for the specified wave explanation to survive this test. The result is a lower confidence bound under that model. It does not demonstrate that any such store exists. It also depends on the quality of the individual measurements. A control that gets **every total and every local average right** produces a spurious bound of .968 for a wave with empty stores.

![A randomized readout can imitate a large reserve. Intersection with the decision curve gives the lower bound for the photon simulation.](reserve.png)

## The experiment without a mark

Use [67L's four physically separate receivers and late switch](alltheheat.md). Measure irreversible energy withdrawn at each receiver during each gate. Measure the full energy budget $U$ per block including escapes and changes in stores. Allow divisible classical waves with arbitrary history and energy, no outside income, no re-use and no exchange. Use an independent choice after commitment on every gate, direct with probability $1/3$, balanced mixing otherwise. Count every launch.

Choose a reference energy $c>0$ before seeing the data. Credit $\min(h,c)$ for a withdrawal of $h\ge0$ at an active receiver. The cap limits one reading's influence. For example a withdrawal of .37 earns .37 when $c=1$. A withdrawal of 2 earns 1 and contributes the full 2 to the audit. There is no minimum withdrawal. The reference could be a calibrated electrical heating pulse.

Suppose every store can retain at most $K$. Start two **hypothetical** direct accounts at $K$. On a direct gate with credited withdrawals $d_A,d_B$, top both up by
$$
 y=\max(0,d_A-x_A,d_B-x_B)
$$
where the $x_i$ are prior fills. Spend $d_i$ and keep $\min(K,x_i+y-d_i)$ at lamp $i$. For $K=.5$ the pair $(.8,.3)$ needs .3, leaves $(0,.5)$, and a following $(.2,.95)$ needs .45. Skip mixed gates in this calculation. Write $P_K$ for the sum of top-ups and $H_+$ for the total credited bright withdrawals on mixed gates. Always audit the difference port too.

## A bound in physical units

Let $\lambda=(3+\sqrt5)/6$. For a fixed number $M$ of launches partitioned into blocks define
$$
 D(K)=\frac1M\sum_{\rm blocks}\left[P_K+H_+-K-\lambda U\right].
$$
Use the **same** full upper audit for every $K$. No re-estimation from the selected lamps. In the ideal calibration the upper tail under the stated wave hypothesis with capacities at most $K$ satisfies
$$
 \Pr\left\{D(K)>(c+K)\sqrt{\frac{\log(1/\alpha)}{2M}}\right\}\le\alpha .
$$

**Proof.** On any interval the income on one hypothetical arm must cover the larger cumulative direct demand less $K$. The [67H recurrence](equalfeed.md) is unchanged for real, simultaneous withdrawals. Iterating it expresses $P_K$ as the maximum over disjoint intervals, with one lamp chosen per interval, of the sum of that lamp's demand on the interval less $K$ per interval. The empty family is allowed. This proves monotonicity in $K$ and shows that an overstatement of one local withdrawal by $\epsilon$ can increase $P_K$ by at most $\epsilon$.

Each lamp can meet credit at most $c$ and end full with income $c+K$. Apply the [clipped income proof](alltheheat.md) with $L=c+K$. Giving both direct lamps the larger clipped income suffices. At the bright receiver subtract its possible initial fill once per block. The projection inequality and the independent switches give the claimed tail even for dependent blocks. Single-gate spending may exceed $c$, as dropping excess demand can only help.

**Inversion.** Add a guaranteed adverse measurement allowance $\epsilon$ to the right-hand threshold. Reject every candidate $K$ for which the observed $D(K)$ exceeds the resulting level. The left side decreases and the threshold increases. The upper endpoint of the rejected interval, zero if empty, is a lower confidence bound on the true largest capacity. Indeed overshooting the true maximum implies rejection at that one true value, of probability at most $\alpha$ plus any calibration failure probability. No search penalty across $K$ is needed. The same reasoning does not authorize optimizing $c$, the switch or the meter after the run. Rescaling all energies including $c,K,\epsilon$ multiplies both sides equally. Nothing here fixes the unit of action.

## Checks and failure

Take $M=384000$, 192 gates per block, $c=1$, $\alpha=.001$ and $\epsilon=.003$. All numbers are in reference units. The photon benchmark uses [.001 vacuum, .998 single, .001 pair and .996 contrast](paidchoice.md#ordinary-prediction). Each absorbed photon contributes one reference unit to a local withdrawal and each escaped photon one to the independent exit total. Read all of the absorbed energy. There are no electronic flags. The ordinary calculation enumerates the three fates of each incident photon, then propagates the two fills with their probabilities gate by gate. Independent photon losses and full recovery are assumed.

| Case | Expected excess at .5 | Simulated excess at .5 | Lower capacity bound from simulation |
|---|---:|---:|---:|
| .99 absorption | .028741 | .02842 ± .00034 | .80344 |
| .95 absorption | −.007805 | −.00812 ± .00044 | .40794 |
| Balanced wave and accurate heat readings | | −.04483 | 0 |
| Same wave and randomized direct meter | | .04000 | .96815 apparent |

[Checks](reserve-check.csv) compare continuous amounts with independent interval optimization and a factor-seven change of units. [Trials](reserve-trials.csv), seed 67013, compare the simulation to finite expectations at .5, .75 and 1. Bisection width below .000023 is numerical resolution, distinct from sampling uncertainty. [Points on the curves](reserve-data.csv) use the same records.

The cutoff at .5 is .007499. The miss bound for the primary comparison allowing .003 adverse shift is below $1.9\,10^{-15}$ by bounded differences. Changing a whole direct gate can add at most one to the minimum common bill even if both lamps spend, because one unit on each arm covers both. Relative to an empty gate either route adds between zero and one. The budget changes by at most two. Use width $1+2\lambda$ as in 67L. This power guarantee does not extend to .75, where it is weak, or to the loss control.

**Counterexample.** Send two equal in-phase half-energy arms. On a direct gate the true withdrawals are $(.5,.5)$. Display $(1,0)$ or $(0,1)$ by independent fair coin on each such gate. The bright output correctly reads 1 on mixed gates. The conditional means of both direct meters are right and the sum is exact. This is precisely the ideal photon record. A nonlinear maximum rewards the fluctuations. The false positive violates the local reading accuracy premise, leaving the proof intact.

One sufficient calibration bounds the sum of local credit overstatements plus $\lambda$ times any budget shortfall by $.003M$, including other errors in equivalent units. Calibrate with simultaneous unequal and equal heating, dark gates, recovery tests and a check for common electronic processing. The mean alone fails. Next ask whether two independent readings of the same heat can tolerate substantially more noise.
