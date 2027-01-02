# 90S · When the meters stop climbing

[Index](README.md) · [Prior work and test design](meterlimits-protocol.md) · [Program](meterlimits.py) · [Data](meterlimits-data.csv) · [Wave checks](meterlimits-check.csv) · [Bursts](meterlimits-bursts.csv) · [Power](meterlimits-power.csv) · [Replay](README.md#replay)

**The meters may stop climbing, provided they stop late enough.** With a 40% early target the final deposit meter needs a range of 2.5 units and the escape meter needs 1.5. The early credit stops at one. These instruments can handle pulses of any size in the mathematical test. Real meters would need an independent check that an overload always reads as full, even after an earlier overload.

An example shows the danger. Send 2.5 units, one early and 1.5 late, perfectly matched. Take all the light. The early receiver gets one. If the final meter stops at one and the escape meter reads zero, a naive analyst allows only 0.4 for the early part. Even subtracting the interference correction of 0.06667 leaves a false excess of 0.53333. With the correct range the early allowance is one.

![Bright classical pulses can pass the wrong test and fail to exceed the correct bound](meterlimits.png)

## Cap the comparison itself

Use the [90R variables and settings](earlyfringe.md). Independently choose a shutter, full capture setting or interference audit after committing each input. Define
$$
 P=\min(X,1),\quad F=\min(1,Y,a(Y+U)),\quad D=\min(1,gZ).
$$
Here $X$ and $Y$ refer to early and final uptake under the two shutter choices. $U$ accounts for all other whole-pulse energy and $Z$ is the calibrated interference output. $g=107/45$ for $a=.4$. For any fixed past and field the classical premises imply
$$
 P-F\le\min(1,(E-aS)_+)\le D.
$$
Indeed if the middle minimum is one, there can be no gain. For either other branch use $X\le Y$, $X\le E$ and the squared-norm identity of 90R. This also works if the shutter choice fixes only a common distribution for the earlier capture. The expected inequality needs neither a ceiling nor a finite mean energy. It does require known passive accounts, no late withdrawals, and an analyzer that collects all the relevant modes.

### The exact range requirement for this statistic

For $0<a<1$ clip $Y,U$ independently at $r_Y,r_U$. To recover $F$ exactly from these two numbers for all nonnegative inputs, the necessary and sufficient conditions are
$$
 r_Y\ge1/a,\qquad r_U\ge (1-a)/a.
$$
Above the first threshold the answer is always one. Above the second, if $Y\le1$ then $a(Y+U)\ge Y$, and if $Y\ge1$ then $a(Y+U)\ge1$. Conversely hold $U=0$ and vary $Y$ across $1/a$, then hold $Y=1$ and vary $U$ across $(1-a)/a$. Smaller respective ranges collapse distinct answers. A physical store guaranteed to hold at most one needs only a unit final meter. The escape threshold is unchanged.

More generally the largest ambiguity over identical clipped readings is
$$
 \max\{0,\ 1-ar_Y,\ 1-a-ar_U\}.
$$
When $Y$ is saturated the maximum possible answer is one and the minimum is at least $\min(1,ar_Y)$. If only $U$ saturates the largest gap occurs at $Y=1$ or is bounded by the gap there. The two examples above attain the corresponding positive widths whenever they dominate. The safe fallback is to replace saturated unknown values by infinity in $F$ and retain the trial. This may lose all power.

## A sequential source at a fixed sample size

The three choices are equiprobable. Record respectively $3P-2$, $1-3F$ or $1-3D$. Each belongs to $[-2,1]$. Their conditional average is the desired difference, at most zero under the null. Score any missing launch as $-2$. Conditional Hoeffding bounds apply even if the next input depends on the past. With 150000 launches reject only if the sample mean exceeds
$$
 .008+3\sqrt{\log(200)/(2\cdot150000)}=.02060752\ldots .
$$
This is a single fixed-horizon test at risk .005. The first term must cover all upward biases in conditional means on average. Independently verify settings, timing, escaped energy, mode matching, overload behavior, thermal recovery, dark heat, and optical isolation. These requirements are stronger than merely recording whether a detector crossed a threshold.

For the same [standard one-photon source](beforetheend.md) as 90R, the fully coherent ideal audit outcome is one with probability $.011215$ and zero otherwise. Its capped cost is now that probability. The ideal mean score is .065617. Half empty launches give .032808. A completely missing observation is different from a measured zero. With 2% independent erasures across all settings the mean drops to .024304. At 4% it is already negative. Measure extra photons and dark events separately. The examples assume neither.

## Independent checks

Run **python3 -B LocalExchange/meterlimits.py** in the [pinned environment](README.md#replay), seed 90019. Interval endpoints for the latent readings verify the ambiguity for 15 configurations. The initial uniform numerical grid missed the corner at $Y=1$ and failed the exact tolerance. Adding that point resolves it. A separate physical simulation covers 720000 variable-energy field pairs, with the next block depending on previous scores. No excess exceeded $10^{-9}$. The power table uses 20000 multinomial repetitions per model, giving .8766 at 2% erasures (standard error .0023). The burst curves are deterministic.

**Decision.** A ceiling on the source was avoidable. The cost is trusted behavior at high input, including a complete account of escaped light. This is a test of the proposed energy bookkeeping, with no new physical unit or quantum prediction.
