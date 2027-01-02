# 67O · Check the lamp across the table

[Index](README.md) · [Prior work and test design](opposite-protocol.md) · [Program](opposite.py) · [Data](opposite-data.csv) · [Checks](opposite-check.csv) · [Controls](opposite-controls.csv) · [Trials](opposite-trials.csv) · [Grid](opposite-grid.csv) · [Replay](README.md#replay)

**Watch the lamp on the other side.** When B reads low, ask how much heat A recorded. Reverse the roles for a low reading at A. Each lamp now has one thermometer. The price is a penalty when *both* give low readings. Dropping that penalty created a false positive from a wave carrying only one hundredth of a unit.

![Sensitivity to overlapping readings and an error that covariance misses](opposite.png)

## The complete rule

Use [67N's apparatus](tworeaders.md), a fresh independent choice of direct with probability 1/3 after every pulse is committed, four receivers with isolated capacity $K=.5$ and the same full energy audit. Each reported value is $y_i=h_i+\eta_i$ for true irreversible heat $h_i\ge0$. A baseline error can have either sign with $|\eta_i|\le r$, primarily $r=.5$. Fix $t=.5$, $c=1.5$, and call $y_i\le t$ low.

| Reading | Add to the bill | Remember |
|---|---:|---|
| A high and B low | $\min(c,y_A)$ | A |
| B high and A low | $\min(c,y_B)$ | B |
| Both high | 0 | No change |
| Both low | $-2r$ | No change |
| Mixed setting | $\min(c,y_+)$ | No change |

Deduct $K$ for the first remembered name and each change of name. Deduct $K$ once more per block for the initial bright reserve, and $\lambda U$ for all energy with $\lambda=(3+\sqrt5)/6$. As before, count every gate, including every silence, and retain the signed readings and all outgoing energy.

## What to calibrate

Conditional on the prior history and actual fields, setting and withdrawals, require on direct gates
$$
 \mathbb E[\eta_A\mathbf1_{y_B\le t}]\le0,\qquad
 \mathbb E[\eta_B\mathbf1_{y_A\le t}]\le0 .
$$
Require a nonpositive mean bright error on mixed gates. Independent centered local errors at given heat suffice. Only these particular moments are used. In calibration evaluate them over **all** repetitions, including zero contribution when the opposite reading is high. Known simultaneous, unequal, weak and blank heating at both sites matters. Any extension from a grid of reference loads to unknown signals and past histories requires a physical bound on that extension.

**Why the debit works.** Replace the single high reading on each named gate by its true clipped heat. This bill is funded by the [disjoint run argument](tworeaders.md). On direct gates the observed credit is bounded by that ideal named credit plus
$$
 E=\mathbf1_{h_A<c}\eta_A\mathbf1_{y_B\le t}
 +\mathbf1_{h_B<c}\eta_B\mathbf1_{y_A\le t} .
$$
If one reading is high, this is the one-sided upper clipping inequality. If both are high the two sides vanish. If both are low, the error could be as negative as $-2r$. Charging that amount keeps the inequality true. On mixed gates use $\mathbf1_{h_+<c}\eta_+$. Each error correction has nonpositive conditional mean and range width at most $4r$. The run penalties are identical before and after replacing the readings.

Use the conditional moment argument of 67N. The tail at $x>0$ of the average excess for $M$ launches is at most
$$
 \exp[-2Mx^2/((c+K)^2+16r^2)] .
$$
Allow separately for aggregate systematics. For example, positive cross moments at most $b$ each contribute at most $2b/3$ to the conditional mean per launch before the switch. With a known upper bound we can subtract this drift at the switch step. A safe way to preserve the displayed tail is to center the **combined** selected credit plus drift by enlarging optical range width from $c+K$ to $c+K+2b$ when using this allowance. A value $.0045$ per cross term already consumes the entire .003 allowance. The numerical primary bound assumes the displayed nonpositive moments.

## Attacks on the calibration

1. **Skip both low readings without a debit.** Send .01 in A and zero in B. Direct A has an independent fair error of $\pm .5$. All other measurements are exact. The high reports of .51 on half the direct gates repeat at one lamp. The equally frequent negative errors disappear. The calculated average excess is **+.07440** despite honest conditional means. Restoring the debit gives **−.09227**. This breaks the proposed shortcut. No optimality claim for the size of the debit.
2. **Just check covariance.** Take two true heats of .5. Draw errors $(.25,-.25),(-.25,.25),(.5,.5),(-.5,-.5)$ with probabilities $.4,.4,.1,.1$. Means and covariance vanish. Both selected error moments are **+.05**. This example invalidates that calibration argument. Its overall score stays below the cutoff.
3. **Preserve the total exactly.** The [67M rounding control](reserve.md) with perfectly opposite half-unit errors gives +.04008 and defeats this test if the cross calibration is skipped.

## Independent checks and decision

Use [67N's photon model](tworeaders-protocol.md), replacing the two thermometers by independent uniform errors on $[-r,r]$ at the active outputs. For a given heat $h$, calculate $l(h)=\Pr(y\le t)$, $v(h)=\mathbb E[\min(c,y)\mathbf1_{y>t}]$ and $w(h)=\mathbb E\min(c,y)$ over the error interval. Given direct heats $h,k$, the mean addition is $v(h)l(k)+v(k)l(h)-2rl(h)l(k)$. The name probability is $l(h)+l(k)-2l(h)l(k)$. On mixed gates use $w(h_+)$. Average over individual photon fates, then use the [67N run expectation](tworeaders.md). [Piecewise integration and quadrature](opposite-grid.csv) agree within $10^{-9}$. A separate check uses 120,000 random fractional pairs.

| Setting | Expected excess | Simulation |
|---|---:|---:|
| .99 absorption, error radius .50 | .02532 | .02505 ± .00043 |
| Radius .51 | .01884 | .01897 |
| Radius .60 | −.03366 | −.03291 |
| .95 absorption, radius .50 | −.02455 | −.02406 |

[Seed 67015](opposite-trials.csv), 4,000 blocks of 192, cutoff .013 with .003 adverse shift. The [primary bounds](opposite-check.csv) are below $4.6\,10^{-9}$ for false rejection and .000606 for a miss. For the latter, relative to an empty insertion the minimum score contribution is at least $-\max(2r,2K-t,r)$ including any change to neighboring runs, and the maximum is $c$. Add $2\lambda$ to this width for photon energy variation and apply bounded differences. The width and calibration refer to the primary hardware model. At radius .50 the uniform single and zero signal bands only meet at one point. [The scan](opposite-data.csv) shows sensitivity to the stronger overlap at larger errors.

**Decision.** One reading per active port can suffice if cross errors are bounded and a double silence incurs a cost. This is a conditional test of local wave funding. It still needs high absorption and accurate thermal calibration. A more basic question is whether changing the number of optical directions removes the need for such high absorption.
