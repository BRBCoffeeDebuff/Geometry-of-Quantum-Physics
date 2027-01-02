# 91E · How much variation fits between two clock ticks?

[Index](README.md) · [Prior work and test design](binclock-protocol.md) · [Program](binclock.py) · [Data](binclock-data.csv) · [Meshes](binclock-mesh.csv) · [Controls](binclock-control.csv) · [Buffer](binclock-buffer.csv) · [Power](binclock-power.csv) · [Replay](README.md#replay)

**Suppose your clock only reports which eighth of a pulse triggered the detector.** Every eighth has the expected average payment. Stopping the light between eighths finds no heat still owed to earlier marks. Can the individual payments nevertheless differ? Yes. In a bin, let the earliest marks collect new energy until the end of that bin. Let later marks get half a unit and stop. Balance them so their average is one. A clock that sees only bin boundaries misses the difference.

Here are the largest possible final variances in squared pulse units for eight equal intervals, a half-unit initial floor and one unit available at the mark. The first three rows limit the rate of further uptake to the incoming rate. The fourth lets the receiver save energy and release it faster.

| What else is known, with perfect agreement at the boundaries | Largest variance |
|---|---:|
| Uniform marks and correct mean at every possible stop | .033699 |
| Uniform marks and correct means at the eight endpoints | .035975 |
| Only the overall mean, with unknown mark distribution | .062500 |
| Uniform marks and every mean, with storage and the cumulative supply limit | .035975 |

The most useful guarantee is the third. **It also works with storage.** It needs neither a uniform distribution of marks nor a bound on how fast the store can empty. It does need a limit on the total energy available by the next clock tick. Every value in the table assumes a physical mark on full exposure. Failures are addressed below.

![Early and late marks can get different amounts, with three limits on the resulting variance](binclock.png)

## Measure energy crossing a cut

Use [91D's input coordinate and common pulse prefixes](lagarea.md). A mark first appears at $T\in[0,1]$. The load $Y_s$ is empty before the mark, jumps to $J\in[a,1]$ there and never decreases. Write $Y=Y_1$, with mean one unless otherwise stated. Normalize energies by the full pulse and choose $0\le a<1$, $d=1-a$, $0\le\gamma\le1$.

* Direct uptake allows a measurable rate in $[0,\gamma]$ after the jump and no later jumps.
* The [exploratory storage extension](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4c8aa0b1e3dd0ee147cfed7b665f3fbe81a3a5a1) only requires $Y_s\le1+\gamma(s-T)$ after the mark. At $\gamma=1$ this follows from a reserve $1-T$ and incident input $s$ if no other supply can enter. The unused portion can stay in a separate store. Even this cumulative constraint is a physical assumption.

Divide the input into $n$ intervals of widths $h_i$, largest width $H$. For each internal cut $b$, form
$$
 F(b)=\mathbb E[\mathbf1_{T\le b}Y]-\mathbb E Y_b
     =\mathbb E[\mathbf1_{T\le b}(Y-Y_b)]\ge0,\qquad
 S=\sum_b F(b).
$$
The two terms come from separate randomized groups. They agree with the difference on one hypothetical common history because the shutter has no effect on earlier commitments. The sum counts later increments once per crossed boundary. This is an ordinary ordered transport identity. A mark exactly on a boundary belongs to the bin ending there. A mark at zero belongs to the first bin.

Let $e(T)$ be the right edge of the bin containing the mark. Put $Z=Y-Y_{e(T)}$. Then $\mathbb E Z\le S$ because the first boundary crossed already counts every such increment. If $S=0$, no energy arrives beyond the mark's bin, almost surely. This conclusion uses positivity. A display that can refund heat could hide transfers of opposite signs.

## A bound without a timing law

Let $B=1+\gamma H$. The inequalities $Y\le B+Z$ and $a\le Y\le1+\gamma$ give
$$
 (Y-a)(Y-B)\le(d+\gamma)Z,\qquad
 \boxed{\operatorname{Var}Y\le d\gamma H+(d+\gamma)S.}
$$
Take expectations and use the mean. At another measured mean $m$, replace $d\gamma H$ by $(m-a)(B-m)$. This is the [bounded interval variance inequality](binclock-protocol.md) with a measured correction for energy beyond the interval. If a fraction $f$ of physical attempts never marks and deposits zero, add $aBf$ to the bound, retaining those zero outcomes in the mean and variance. If the mark occurred but the instrument missed it, that is a distinct error in estimating $F$.

The zero-crossing bound is sharp as a supremum. Place tags just inside the left end of a widest bin. Give fraction $d/(d+\gamma L)$ a unit followed by full uptake for the remaining length $L$ of that bin. Give the others $a$ and stop. The mean is one and variance $d\gamma L$ approaches the bound. Equal widths minimize $H$. With equal bins one can even choose the bin uniformly first. That preserves all mean payments and tag counts at bin boundaries while violating uniformity **inside** the bins.

A useful control is the [burst example](binclock-control.csv). At eight equal bins, assume $\gamma=.2$ and $a=.5$. The bound at $S=0$ is .0125. Store the full incoming energy after an early response, paying it to the active group in a lump at the end of the bin. With active probability adjusted as above for actual supply one, the variance becomes .062495. The smaller cumulative supply assumption has failed. With the correct supply one the conservative limit still holds.

## How much does timing calibration buy?

For the next two answers assume $S=0$, uniform marks and exact mean $\mathbb E Y_b=b$ at every bin end. Since no heat crosses between bins, each bin of width $h$ accounts for mean energy $h$ over all launches and has conditional mean one. In each bin reset the origin to its left edge, keeping energy in original units.

### Only the endpoints are checked

For local mark time $t$ set $u=h-t$. The support of the final amount is $[a,1+\gamma u]$. At a fixed conditional mean the chord of $(y-1)^2$ over this interval bounds its average, attained by using the two endpoints. The slope is $\gamma u-d$, increasing in the remaining time. Spend the available mean above $a$ on the largest $u$ first. Moving any mean from a smaller slope to an unsaturated larger one increases the objective.

The cutoff $r$ is determined by
$$
 \int_r^h (d+\gamma u)\,du=dh,\qquad
 r=\frac{\gamma h^2}{d+\sqrt{d^2+\gamma^2 h^2}}.
$$
Tags up to $c=h-r$ receive $1+\gamma(h-t)$ by the end, later tags receive $a$. The maximum contribution to variance, including this bin's probability, is
$$
 W(h)=d^2r+\frac{\gamma^2}{3}(h^3-r^3).
$$
Sum $W(h_i)$ over bins. Immediate collection at rate $\gamma$ by the early group realizes these endpoints, though it generally gives the wrong means inside a bin. Since $W'(h)=\gamma h[d+\gamma(h-r)]$ and $r'=\gamma h/\sqrt{d^2+\gamma^2 h^2}<1$, the function is convex. Equal widths give the smallest worst case.

### All intermediate means are checked

With direct rate limits, rescale the within-bin clock to the unit interval. Earlier bins contribute exactly their completed means. The conditional mean in the current bin must therefore equal the rescaled time. Apply [91B's upper quantile proof](afterthemark.md) with rate $\gamma h$. Its attaining histories stop at the end of their own bin. The sharp variance is the sum of
$$
 V(h)=hd^2\left(k_h+\frac{1-e^{-k_h}}{k_h}-1\right),\qquad k_h=\gamma h/d.
$$
The ratio has value one at zero rate. For $\gamma>0$, $V''(h)=d\gamma(2-e^{-k_h})>0$, again favoring equal widths. Both calibrated equal-bin limits have leading term $d\gamma/(2n)$. Knowing every intermediate mean helps less than calibrating when the marks occur. For zero rate or $a=1$ in the direct model the full mean forces unit payments.

### A store erases that last improvement

This extension was tested after the original comparisons. Keep the cumulative supply cap but allow faster release. Use the same $c=h-r$ as in the endpoint solution. For $\gamma>0$, pay one at each early tag $t\le c$, then hold any further energy until $c$. Between $c$ and $h$ add
$$
 \gamma(h-t)(s-c)/(h-c)
$$
by local stop $s$. Pay $a$ at later tags and stop. The added amount at $c$ is zero and at $h$ exactly equals the additional supply. The linear interpolation stays below $\gamma(s-t)$ throughout. Up to $c$ the bin contributes mean $s$. After $c$ the new marks add rate $a$ while early records add
$$
 \frac{1}{h-c}\int_0^c\gamma(h-t)\,dt=d .
$$
The mean is correct at **every** stop. No future shutter setting is needed. The endpoint upper bound $W(h)$ is therefore still sharp with every mean imposed if the physical restriction is just cumulative supply. At width .125 and half-unit floor the release can reach 8.123 times the incoming rate. An extra inspection at the internal point .109612 in one bin sees crossing heat .007694 per scheduled launch in this construction. The original endpoints all see zero. The new inspection tests this particular device, and another device could adapt to a different fixed partition.

## A finite test and its limits

One narrowband photon with equal weights in eight temporal modes and ideal absorption gives a full unit at the tag. Every $F$ vanishes. So does every $F$ for an engineered receiver confining its transfers to one bin. These observables constrain payment spread without establishing discrete absorption or explaining the chosen unit.

For the [registered comparison](binclock-protocol.md), choose a uniformly random internal cut on every attempt. Group A finishes the pulse and scores full heat on tags already present at the cut, zero otherwise. Group B physically interrupts there and scores all committed heat. Estimate $S$ by seven times the difference of means. Each score lies in $[0,2]$. Use 4 million independent attempts per group, logging missing records at 2 for A and zero for B. With .001 independently established adverse bias on the sum, a one-sided .005 Hoeffding upper limit is
$$
 U=\widehat S+.001+14\sqrt{\log(200)/4000000}
   =\widehat S+.017112652 .
$$
For $m=1$, no physical failures, $a=.5,\gamma=1$, certify variance below .10 only if $0\le U<.025$. A negative upper limit challenges calibration. Allow for errors in $m$, missed marks, shutter timing, energy in the store, dark heat, extra photons, dead time, isolation and delayed commitment. If those change the premises, use the corrected inequality with simultaneous limits or withhold the certificate. There is one primary decision. No comparison across bin counts is treated as independent evidence.

The [normal forecast](binclock-power.csv) is .9993 for ideal unit events. Mixing in .8% of the unconstrained-in-time [91B extremizer](afterthemark.md) lowers it to about .67. The actual variance of this mixture is just .00286. The test can easily be inconclusive even on a good device. Individual accurate calorimetry would be simpler when available.

Run **python3 -B LocalExchange/binclock.py** in the [pinned environment](README.md#replay), seed 91005. The [mesh check](binclock-mesh.csv) enumerates up to 4094 jump and subsequent on/off schedules per bin, then optimizes their probabilities under each set of mean constraints. The two finite optima agree with independent discrete formulas within $10^{-8}$. The 11-cell values at width .125 are .03086 and .03280, with non-negligible bias from delaying marks to cell ends. Separate integration checks continuum moments within $10^{-8}$. The [samples](binclock-data.csv) use 150000 draws per setting. For held-out .35 minimum and .8 rate at eight equal bins, the endpoint forecast .03564 compares with simulated .03626 and standard error .00029. The [storage check](binclock-buffer.csv) integrates intermediate and terminal means independently and checks monotonicity and available energy on a grid. All evidence here is mathematical or simulated.

**Decision.** Coarse timing plus a local energy account constrains individual variation even with arbitrary internal storage. The bound still relies on the same available unit at every mark. Removing that calibration matters more than another refinement of the clock.
