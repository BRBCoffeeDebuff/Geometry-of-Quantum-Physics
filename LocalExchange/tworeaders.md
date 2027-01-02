# 67N · One reading chooses and another checks

[Index](README.md) · [Prior work and test design](tworeaders-protocol.md) · [Program](tworeaders.py) · [Data](tworeaders-data.csv) · [Checks](tworeaders-check.csv) · [Trials](tworeaders-trials.csv) · [Grid](tworeaders-grid.csv) · [Demands](tworeaders-demands.csv) · [Replay](README.md#replay)

**The easiest way to fool this instrument is to set negative readings to zero.** Even in the dark, a thermometer fluctuating equally above and below its baseline then reports positive heat on average. Our empty apparatus would appear to beat the wave limit by .081 units per launch.

A second error is more subtle. If we choose the hotter receiver and use the same number to estimate its heat, we preferentially pick upward errors. Use one thermometer to choose and another to check. Keep signed readings relative to the baseline. In our simulation even a check error ranging over a whole energy unit left a detectable difference.

![How noise affects independent and copied readings. The latter can manufacture a positive result from balanced waves.](tworeaders.png)

## A check on the same heat

Use the four isolated receivers, full block audit $U$, independent late switch and units of [67M](reserve.md). Each gate is assigned to one route. Irreversible local heat $h$ can have any nonnegative value. Each lamp may keep $K=.5$ for later. Define $c=1.5$ and $\lambda=(3+\sqrt5)/6$. Use the following rule for each block of 192 launches.

* On direct gates choose A, B or neither from the first readings. The primary rule chooses the larger if above .5. On mixed gates always check the bright lamp.
* When a lamp is checked add $\min(c,h+\eta)$, its second reading clipped only above. The second instrument observes the same withdrawal without spending it again. Keep all other observations and count every launch.
* In the selected direct list, ignoring gaps, deduct $K$ per run of the same lamp. A, blank, A, mixed, B, A costs three deductions. Subtract $K$ once more for the bright starting reserve, then subtract $\lambda U$ for the full incident budget measured at the outputs.

The first reading can be very inaccurate. What matters is that on a checked gate, **given the prior record, physical inputs, true withdrawals and current selection**, the second error has nonpositive mean and lies in $[-.5,.5]$. For a real device two separate amplifiers sensing the same fluctuating substrate may violate this. Treating two files of the same readings as separate confirmations certainly can.

## Proof for arbitrary pulses

For comparison let the true credit be $\min(c,h)$. Each direct run occupies the interval from its first selected gate to its last. These intervals are disjoint. A lamp can enter a run with at most $K$, and is funded only on direct gates. The [67M interval bound](reserve.md) covers the true credits of these runs less their starting allowances. It holds for every selection. So does the bright balance. This step can lose power relative to choosing optimal intervals.

For every real error,
$$
 \min(c,h+\eta)\le\min(c,h)+\mathbf1_{h<c}\eta .
$$
For $h\ge c$ this discards any negative correction. For $h<c$ it follows by dropping the upper clip. Set the error term to zero for unselected gates. Conditional on the current selection it has nonpositive mean and range of width at most one. Its positive exponential moment at parameter $t$ is at most $\exp(t^2/8)$. The [67L optical term](alltheheat.md) conditional on the committed fields has centered width at most $c+K=2$. Taking these conditional expectations in reverse order and iterating over launches gives
$$
 \Pr\{\text{total excess}/M\ge x\}\le
 \exp[-2Mx^2/((c+K)^2+1)] .
$$
The source can adapt to earlier measurements. The switch must still be independent of its current fields. We conditioned on the current selection only in the **error** estimate.

## Photon benchmark and controls

Use [67M's photon source, recovery, outputs and absorption](reserve-protocol.md). A first thermometer adds independent Gaussian noise of standard deviation $s=.20$. Check noise is independently uniform on $[-.5,.5]$. For true direct heats $h,k$ the probability of choosing the first lamp is
$$
 a(h,k)=\int_{(.5-h)/s}^{\infty}\phi(z)\Phi(z+(h-k)/s)\,dz
$$
with standard normal density and distribution. At integer heat 0, 1 or 2 the mean signed check is respectively 0, 1 or 1.5. Sum over the photon numbers, routing and absorption. Write $q$ for the probability of a selected direct gate and $f,g$ for mean direct and mixed credit per launch including the setting probabilities. Names on selected direct gates are independent and fair. Conditional on $m>0$ names the mean number of runs is $(m+1)/2$. Thus the mean excess is
$$
 f+g-\lambda-\frac K n\left(1+\frac{nq+1-(1-q)^n}{2}\right).
$$

[Quadrature](tworeaders-grid.csv) and [independent simulation](tworeaders-trials.csv) with seed 67014 agree. [Fractional demands](tworeaders-demands.csv) include payments above the cap and arbitrary choices of lamp.

| Case | Predicted excess | Simulated excess |
|---|---:|---:|
| .99 absorption | .02753 | .02744 ± .00041 |
| Pilot noise .35 | .00697 | .00732 |
| .95 absorption | −.00902 | −.00880 |
| Balanced waves, independent random meters | −.12658 | −.12654 |
| Same waves, second reading copies the first | .04008 | .04012 |
| Vacuum, signed readings | −.00260 | −.00220 |
| Vacuum, negative readings set to zero | .08073 | .08075 |

In the balanced control the true direct withdrawals are both .5. Each meter rounds the pair to one fair whole label. The bright reading is exact. With probability $\rho$ the check repeats the first label and otherwise uses an independent coin. Its expected added bias is $\rho/6$ per launch. The [mean crosses the cutoff](tworeaders-check.csv) around .838 copying in this control. A copying probability of .018 would by itself consume the .003 error allowance here. These numbers are specific to that control. In the vacuum case the pilot skips all direct gates. A uniform error floored at zero has mean $1/8$, enough on mixed gates alone to invalidate the inference.

**Fixed test.** For 4,000 blocks reject above .013, allowing .003 adverse change averaged over all 768,000 launches. The wave risk at .010 is below $4.6\,10^{-14}$. Inserting one direct label adds zero, one or two runs. Relative to skipping a gate its net contribution lies between $-.5-2K$ and $c$, a range also containing a mixed contribution. The photon energy total changes by at most two when replacing a gate. Bounded differences with width $c+.5+2K+2\lambda$ gives a miss bound below .000116 for the independent primary model. The held-out losses and noisier pilot both fail at this cutoff.

Use independent calibration heat pulses over both receivers, including no heating, asymmetry and simultaneous equal inputs. Check error **after** selecting the larger indication, investigate thermal correlations and delayed responses, and verify the complete energy budget independently. Include any calibration failure probability in the reported risk. The simulation has no such hardware. It establishes a conditional inequality and exposes the two ways of breaking it.

**Decision.** The check can tolerate large random error if the selected reading has a controlled conditional bias. A second sensor per lamp has a physical cost. Can the opposite lamp's own reading do the selecting?
