# 78V · A direct bound on timing calibration errors

[Index](README.md) · [Prior work and test design](clockerror-protocol.md) · [Program](clockerror.py) · [Data](clockerror-data.csv) · [Search](clockerror-scan.csv) · [Calibration](clockerror-calibration.csv) · [Integrals](clockerror-smooth.csv) · [Controls](clockerror-controls.csv) · [Replay](README.md#replay)

**Calibration limits how much the best score can change.** A detector may read time so sharply that a tiny change flips every answer. Still, a nearby apparatus cannot give the entire class of readers an arbitrarily large new advantage. A short average of each response proves this, with no change to the physical experiment.

![Single-step changes never exceeded one in the scan. The proved square-root estimate improves with calibration and hits a resolution limit.](clockerror.png)

Keep the exact private repetitions and pure translations of [78U](uncutclock.md). Let $x,y$ be two profiles of the eight public timing differences, in the same units. Write $D=\sum_e |x_e-y_e|$. The duration $B$ measures how much of a range of random delays the best classical strategy can exploit. Then
$$
 \boxed{\left|\sqrt{B(x)}-\sqrt{B(y)}\right|\le\sqrt D.}
$$
This is sharp at zero. Put a delay of length one at the setting 5 end of 15 only. Read 15 for arrivals in $[0,1)$ and always read 25, 34, 78. No other reports occur. At $W=1$ this covers every setting once without any error, giving $B\ge1$. The bound by the sum of absolute delays gives $B=1$, compared with zero for a completely aligned apparatus. All units can be scaled together.

## Proof

Write $F_x(W)=(W-B(x))_+$ for the integrated cost, the sum over settings before dividing by $7W$. Fix the private bits. Let $0<a<W$ and replace each binary public response $f$ in a nearly optimal $x$ strategy by
$$
 g(t)=a^{-1}\int_0^a f(t+s)\,ds .
$$
This is an auxiliary fractional response. It is $1/a$-Lipschitz by the overlap of two intervals. At setting time $t$ apply this **same averaging interval** to every response. The absolute deviation of the resulting sum from one is at most the average of the old absolute deviations, by convexity. Restrict to $0\le t\le W-a$. The entire moving interval now fits, and integrating the averaged deviations costs at most the old integral.

At the $P$ ends replace arguments shifted by $x_e$ by those shifted by $y_e$. All other ends keep their times. This raises the integrated cost by at most $(W-a)D/a$. For a commensurate $y$ the minimum integral cost at width $W-a$ is no greater than that fractional cost. This follows from the [fractional argument](uncutclock.md#a-finite-comparison) applied separately at every fractional coordinate, as in [78T](countends.md). For arbitrary $y$ take commensurate approximations along the convergent sequence of [78U](uncutclock.md#passing-to-real-travel-times). The very same averaged functions converge in their costs by the Lipschitz bound. Taking the initial strategy to its infimum gives
$$
 F_y(W-a)\le F_x(W)+(W-a)D/a.
$$

Assume $W=B(x)\ge B(y)$, so the first term on the right vanishes. For $0<D<W$ choose $a=\sqrt{WD}$. Then $B(y)\ge(W-a)(1-D/a)=(\sqrt W-\sqrt D)^2$. For $D=0$ or $D\ge W$ the conclusion is immediate. Interchange the profiles if necessary. The proof also implies continuity for completely arbitrary real perturbations.

## Evidence for something simpler

The stronger possibility $|B(x)-B(y)|\le D$ survived **104,976** one-coordinate perturbations from ternary profiles and 3,500 random integer comparisons. These finite checks are not a proof. The left panel shows the 3,500 changes. The next approach is to look at the uncovered sets from the two ends of a long window.

In [78U's example](uncutclock.md), the new enclosure at $q=408$ shrinks from .049 ps to .032 ps for exact inputs. With an error allowance of .001 ps per difference and the finer $q=985$ the width is at most 1.378 ps, compared with 4.337 ps from the earlier calculation. Both are conservative. The method also controls the [two-irrational case](clockerror-calibration.csv). It leaves all earlier photon, isolation, clock and fault assumptions in place. There is no new experimental decision.

**Reproduction.** Run **python3 LocalExchange/clockerror.py** with the saved 78T table present, in the [recorded environment](README.md#replay), seed 78022. The script rechecks all 256 sign patterns, performs exact squared-inequality tests on integer values and encloses the irrational radii by outward integer square-root bounds. The [smoothed single-delay example](clockerror-smooth.csv) uses direct integration by two methods agreeing within $10^{-7}$. A [fast alternating control](clockerror-controls.csv) still changes essentially every response when shifted by one millionth of the interval. The averaging step is in the proof only.
