# 89D · When a straight rotation is optimal

[Index](README.md) · [Prior work and test design](phasewidth-protocol.md) · [Program](phasewidth.py) · [Data](phasewidth-data.csv) · [Controls](phasewidth-trials.csv) · [Programs](phasewidth-probes.csv) · [Replay](README.md#replay)

**Knowing which way a phase turns can matter more than how intricately we steer it.** Take the two sources in [89C](shortangles.md) with shifts up to seven units. One gives whole steps and one gives half steps. When every shift is nonnegative, move the reference by a quarter-turn. Instead of measuring the horizontal component of the rotating arrow, measure the vertical one. The two probabilities are now **50% and 66.23%**. In the ideal model a calibrated test can distinguish those two preparations in hundreds of launches.

Now reverse each shift with a hidden, fair coin, once per launch. The sine signal cancels. Give the experimenter freedom to steer the probe, add levels and measure any final output. For the same half-cycle of available rotation, the **largest possible one-launch probability gap** falls to about **0.0061 percentage points**. A straight rotation attains it.

![Exact single-launch contrast and the consequence of a sign reference or an integer null test](phasewidth.png)

On the left the two curves concern different pairs of source distributions. The right compares the **same magnitudes** with or without direction information. The orange points refer to a rare event that is impossible on integer inputs. Its small rate explains why it helps to distinguish two meanings of “best”.

## What the experimenter can control

Take a common scalar x throughout one launch and a finite probe, including any auxiliary systems. Let
$$
 i\dot U_x=(H_0(t)+xB(t))U_x,\qquad U_x(0)=I,\qquad
 W=\int(\lambda_{\max}(B)-\lambda_{\min}(B))\,dt .
$$
The two generators are Hermitian, integrable and independent of x. The probe state and final measurement are independent of x. Units are angular frequency for the generators when x counts calibrated increments. W measures available relative angle per increment, including all passages. No direct access to the source, its sign or a branch-dependent environment is allowed. This permits noncommuting control axes. A parallel interrogation pays for the joint generator width. It does not constrain independent reference phases. We count the width for a given program and allow unused budget.

**Source pair.** For integer $r\ge1$, take $J\sim\mathrm{Binomial}(r,1/2)$ and $x=a+J/2$. Compare the conditional laws for even and odd J. Define contrast as the absolute probability difference of an event. Maximizing over all output events is total variation, or trace distance before readout if all measurements are available. With equal prior odds the maximum success probability is half of one plus the contrast.

| Preparation | r | a | Largest contrast at $W=\pi$ |
|---|---:|---:|---:|
| Nonnegative, whole vs halfway on $[0,M]$ | $2M$ | $0$ | $2^{-M}$ |
| Magnitudes of [89C](shortangles.md), with fair unobserved sign | $4M$ | $-M$ | $4^{-M}$ |

The first line changes the magnitudes' distribution too. In the second, binomial reflection preserves parity and both signs have equal weight given each nonzero magnitude. At x=0 the coin makes no difference.

## Sharp one-launch bound

For either source pair and any r and a as above,
$$
 \max\text{ contrast}=\sin^r\!\big(\min(W,2\pi)/4\big).
$$
This is an application of [the published sharp finite difference inequality, Eq. (5.3)](https://arxiv.org/pdf/1003.3982#page=17). Its hypotheses matter.

For any single outcome event represented by an effect E, put $f(x)=2\operatorname{Tr}(E U_x\rho U_x^\dagger)-1$. Then $|f|\le1$ on the **entire real line**, including inputs that never occur. This follows from the specified linear Hermitian coupling. As in [85Q](numberturn.md), remove the spectral midpoint of B. The complex propagator is entire by the convergent ordered series, and differentiation of the norm squared gives $\|U_z\|\le e^{W|\operatorname{Im}z|/2}$. Extend the adjoint factor as $U_{\bar z}^\dagger$. Thus f is entire of exponential type at most W.

The two conditional probabilities differ in absolute value by
$$
 2^{-r}\left|\sum_{j=0}^r(-1)^j {r\choose j} f(a+j/2)\right|
 =2^{-r}|\Delta_{1/2}^r f(a)| .
$$
Each difference costs at most the factor $2\sin(W/4)$ in supremum norm for $W\le2\pi$ by Bernstein's inequality. It preserves the type. Iterate r times. The probability bound one suffices beyond a full turn.

**Equality.** Use two paths with differential phase $w(x-a-r/4)$, where $w=\min(W,2\pi)$. The alternating binomial sum of their complex relative phase divided by $2^r$ equals $(-i\sin(w/4))^r$ using the positive exponent convention. Choose the reference to read its nonzero quadrature. For even r the cosine does it. This ordinary Ramsey experiment uses a two-state probe. At zero width no measurement helps and at one full turn the two supports separate perfectly.

A simple consequence survives multiple independent launches. If each new draw sees a program with that same width limit, replacing the source one draw at a time increases the final probability difference by at most the one-launch bound per replacement. Condition on earlier classical results, or include an incoming quantum memory in the probe and absorb all future common processing into the effect. This gives the necessary condition $N\sin^r(w/4)\ge.9$ for both errors at most 5%. The much stronger [89C](shortangles.md) count requires its specified cosine-bit readout.

## Two attempts to push the conclusion too far

**The sign is a physical assumption.** Restore the folded nonnegative $X=|J-2M|/2$ of 89C, $r=4M$. With the sine event $(1+\sin(\pi X))/2$ the integer probability is one half. The half-integer excess is
$$
 2^{1-4M}\sum_{k=0}^{M-1}(-1)^k {4M\choose 2M+2k+1}.
$$
This follows by pairing the two symmetric values of J for every magnitude. At $M=7$ the excess is .1623174. This is an achievable gap with known direction. We have no optimality proof for this asymmetric folded law. A fresh independent random sign erases it. An unknown sign fixed over many launches could be learned. A nonlinear coupling directly to $\sin^2(\pi x)$ would give perfect separation with width $\pi$ in that new variable. It has already encoded the distinction being tested.

**Maximum contrast need not give every useful record.** For the random-sign pair take $2M+1$ small probes at $W=\pi$ with individual widths $\beta=\pi/(2M+1)$ and reference angles $\beta k$, $k=-M,\ldots,M$. Keep the same shift and record whether every probe gave minus. The probability is
$$
 A(x)=\prod_{k=-M}^M\sin^2\!\big(\beta(x-k)/2\big).
$$
It vanishes on all allowed integers and is strictly positive elsewhere in the interval. Every factor is a two-path comparison and the widths sum to the budget. For M=1 the half-integer rate is about .00224. The optimal straight cosine bit has strictly positive probabilities for both answers on the integer source. Any random processing of that bit giving zero under the integer source necessarily always gives zero. Thus this new event cannot be simulated from that bit, even though it has smaller contrast. The processing result in 89C is exact for cosine waits, and the larger class changes it. An entire collection of coherent probes on one shift is a different measurement from an average of separate launches.

## Instrument, checks and limits

For a blinded programmable test choose the positive folded seven-unit pair with the sine reference. Calibrate the oscillator, scale, orientation, common paths, visibility, both detectors and missing-event probability independently. Compare all triggers with a fixed warning fraction threshold .5811587 (use the exact midpoint in the table calculation). For gap g and a certified total probability bias at most $g/8$, Hoeffding gives $N\ge32\log(20)/(9g^2)$, or **405** fresh launches. Classify above the midpoint as halfway. The 5% bounds condition on successful calibration. Use a separate error allocation if calibration is statistical. A reference angle error $\delta$ costs at most $|\delta|/2$, a width error $\epsilon$ at most $7|\epsilon|/2$. Include ambiguous triggers as worst-case assignments. No selection among other programs after viewing records. A failure tests the two specified preparations and phase law. Randomize signs as a separate diagnostic and check the sine signal vanishes.

The ideal rare-event column uses $\lceil\log(.05)/\log(1-p)\rceil$ launches for at least one event with 95% probability on the halfway law. At M=7 it exceeds $10^{16}$. Even a tiny background can destroy its interpretation. It is a counterexample to statistical sufficiency, with no practical claim of improved sampling.

Run **python3 -B LocalExchange/phasewidth.py** with [replay versions](README.md#replay). Seed 8904 specifies the five-segment programs. Direct density matrices and the two output intensities check saturation in 48 cases. Matrix exponentials and spectral evolution agree within $6\times10^{-15}$ in 432 disordered probes with two, three or five levels. None beats the bound to the $10^{-10}$ tolerance. The rare-event product is checked with path differences and 75-digit arithmetic. These are numerical checks on fixed laws. They contain no experimental counts.

**What became simpler?** For maximum one-launch contrast, set the axis once and use the full available rotation through one turn. The shortest conventional quantum derivation already gives that straight probe. Geometry identifies the cost in relative angle. The sign, law of shifts, relation to action and production of an individual record still require physical premises.
