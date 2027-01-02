# 90U · A filter and two unknown counters

[Index](README.md) · [Prior work and test design](onefilter-protocol.md) · [Program](onefilter.py) · [Data](onefilter-data.csv) · [Waves](onefilter-check.csv) · [Threshold](onefilter-control.csv) · [Power](onefilter-power.csv) · [Replay](README.md#replay)

**Dim just the first arm to 16% before asking whether it alone clicks.** On the other setting remove that filter, subtract the two waves and monitor the difference exit. No conversion from a click to an energy is needed. In one ordinary photon forecast the direct outcomes would force a classical model with matching counters to give a difference click at least **3.565%** of the time. Quantum optics gives **0.174%**. This is a proposal with important detector assumptions.

Why dim the arm? If even this weaker signal is stronger than the second arm, there cannot be much cancellation. In that case the difference output is at least as bright as the weakened signal. A common abrupt switch would always fire there too. Random counters can give some exceptions, but the observed number of double clicks and blanks limits how many.

![A triangle comparison sets the transmission, while erasures reduce the statistical separation](onefilter.png)

## Exact criterion for the five measured numbers

Per launch allow arbitrary paired classical fields, possibly multimode, of energies $E=\|A\|^2,L=\|B\|^2$. Before the independent random switch these and the response are committed. The direct setting delivers $tE,L$. The other setting delivers $Z=\|A-B\|^2/2$ to the monitored output. The response probability is a common nondecreasing function $f$ of integrated energy alone in all three places. It can change between launches. Given the fields and this curve the direct noises are independent. Let

| Direct pair | Probability |
|---|---:|
| First only | $a$ |
| Second only | $b$ |
| Both | $c$ |
| Neither | $d$ |

Let $w$ be the probability of a difference click in its own setting. For $0<t\le t_*=(1+\sqrt2)^{-2}$, valid probabilities are feasible **exactly when**
$$
 \boxed{w\ \ge\ [a-\min(b,\sqrt{cd})]_+.}
$$
With the same deterministic hard threshold at all ports the exact condition is $w\ge a$. For $t_*<t\le1$ every table is possible even with a common hard threshold. The assumption $t>0$ matters.

### Necessity

By the triangle inequality $\sqrt E\le\sqrt L+\sqrt{2Z}$, so $tE\le\max(L,Z)$. This is the familiar [attenuation scale](onefilter-protocol.md) in a two-setting form. Write $u=f(tE),v=f(L),s=f(Z)$. On the part of the ensemble with $u>v$, $s\ge u$, enough to cover all first-only events there in expectation. On $u\le v$ the conditional first-only rate obeys
$$
 u(1-v)\le v(1-u),\qquad
 u(1-v)\le\sqrt{uv(1-u)(1-v)} .
$$
Integrate and apply Cauchy–Schwarz. The uncovered portion is at most $b$ and at most $\sqrt{cd}$. For a common hard threshold a first-only event already requires $u>v$.

### Sufficiency, even with one fixed curve

Take the energy threshold one, inclusive. When $w\ge a$, assign amplitudes for first-only as $(2/\sqrt t,0)$. For second-only use $(0,1)$ or $(-.5,1)$ for quiet or firing difference. For both use $(2/\sqrt t,\pm2/\sqrt t)$, and for neither use $(.85,\pm.85)$. The plus sign cancels. Mix the two variants of each of the last three types in the proportion needed to supply $w-a$. This works for all $0<t\le1$. Above $t_*$ a first-only with quiet difference is also possible. Use $(1,\sqrt{t_*})$ scaled by the inverse square root of an energy strictly between $t_*$ and $t$. This proves the abrupt-threshold claims.

For $w<a$ put $z=a-w$. Then $0<z\le b$, $z^2\le cd$. In particular $d>0$. Let $k=1/\sqrt t\ge1+\sqrt2$, $H=k-.25$, $M=k+.1$. Use one response curve equal to zero below 1, $p=z/(d+z)$ from 1 up to $(k-.5)^2$ and one thereafter. The following table specifies amplitudes, all real.

| Weight | Pair | Effect |
|---:|---|---|
| $w$ | $(kH,0)$ | First only and difference would fire |
| $b-z$ | $(H,H)$ | Second only, difference quiet |
| $c-z^2/d$ | $(kH,kH)$ | Both, difference quiet |
| $(d+z)^2/d$ | $(M,M-1)$ | Two independent chances $p$, difference quiet |

In the last row both direct energies lie on the plateau and $Z=1/2$. Its contributions are $(z,z,z^2/d,d)$. Thus the nonnegative weights sum to one and all five probabilities match. This is a construction for the stated data with unrestricted input strengths and phase. Additional source or detector calibrations may exclude it.

## What can break the claim?

* A shared mean sensitivity does not guarantee conditionally matched, independent responses. Use $E=L=1$, aligned, $f(0)=0$ and $f(t)=f(1)=.5$. Have exactly one counter fire, chosen fairly. The direct singles are both .5, with no doubles or blanks and a quiet difference port. Anticorrelated noise defeats the bound.
* With different hard thresholds, set the first threshold below $t$ and the second above one for the same wave. Monitor the difference with the first. The direct first always fires alone and the difference stays dark.
* A counter that reads the power history or receives information about the setting can escape the scalar comparison. Partial source coherence is allowed, but mixing errors must preserve the norm inequality on every admitted mode. At .16 the amplitude budget is $1/\sqrt{.16}=2.5$ against $1+\sqrt2\simeq2.414$. Calibrate actual transmission, relative gains and that inequality independently.

## Same observations in quantum optics

Use the equal path superposition at one carrier, with 0, 1 or 2 photons in proportions .09, .90 and .01. In the direct setting each photon has probabilities $t/2,1/2$ of reaching the two counters, otherwise it goes to the loss port. Choose relative phase to give a difference probability $h=.001$ when recombined. Use independent efficiency .8 and dark probability .001 per gate after full recovery. Guard the gate by more than the recovery time and fix the coincidence window in advance. Keep late, missing, blank and double records.

Let $B(q,j)=.999^j\sum p_n(1-.8q)^n$. Then $d=B((1+t)/2,2)$, $a=B(.5,1)-d$, $b=B(t/2,1)-d$, $c=1-a-b-d$, $w=1-B(h,1)$. At $t=.16$ this gives $(.058843,.366097,.000937,.574123)$ and $w=.001735$. The bright output can be monitored independently, with probabilities obtained by the same formula using $h,1-h$ and total one. Multiphoton contamination and losses occur in the forecast. No continuously split energy to click rule was used.

Use only the preregistered linear score $a-10c-.025d-w$. Since $10c+.025d\ge\sqrt{cd}$, the wave ceiling is zero. For two million independent launches per setting in randomized order, reject if the measured score exceeds
$$
 .003+\sqrt{122\log(200)/(2\cdot2000000)}=.01571215\ldots.
$$
The ranges are 11 and 1, giving one-sided risk .005. Require an independent .003 total allowance for upward bias, including mismatched responses, calibration and any departure from conditional independence. Matching weak-probe averages alone cannot establish it. Missing direct and difference records count as a double and a difference click respectively. At nominal settings the score is .033387. With .3% erasures it falls to .000287. At held-out $h=.01$ and .1% erasures estimated power is .54025 (standard error .00455). A null result there is weak evidence.

## Checks and decision

Run **python3 -B LocalExchange/onefilter.py** in the [pinned environment](README.md#replay), seed 90021. All 6000 physical reconstructions across 2000 direct tables matched to $10^{-8}$. An initial construction put the intermediate plateau too high and broke the second-only row. The slightly unequal last pair fixes it. Four hundred random mixtures test stepped and smooth responses. Explicit photon routing and false-event enumeration agree with the silence formula. Each power forecast uses 12000 repetitions. No measurements were made.

**Decision.** The shutter and absolute calorimetric calibration can be removed. A common integrated-energy response and conditional noise assumption now carry the burden. The test cannot explain where individual clicks or their action scale come from.
