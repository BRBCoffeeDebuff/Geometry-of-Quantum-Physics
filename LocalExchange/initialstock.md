# 91F · A triangle measures the unavoidable wait

[Index](README.md) · [Prior work and test design](initialstock-protocol.md) · [Program](initialstock.py) · [Data](initialstock-data.csv) · [Path checks](initialstock-mesh.csv) · [Mixtures](initialstock-systems.csv) · [Order](initialstock-order.csv) · [Power](initialstock-power.csv) · [Replay](README.md#replay)

**A receiver can spend stored energy very quickly. It still cannot spend energy before it arrives.** Suppose the meter holds .45 pulse units at the start, and first signals after another .25 has arrived. If the final load is 1.12, at least .42 has to arrive later. Even a perfect collector needs another .42 of the pulse. Even if the receiver can empty a store instantly, the unpaid amount must stay above the sloping edge set by the incoming energy. It must cover at least the triangle of area $.42^2/2=.0882$ in the picture.

A random shutter measures the average area of unpaid energy, which includes this triangle. A separate measurement of starting balances tells us how much of each payment could have come from storage. Together they bound the average squared error of the final deposits from one reference unit. We do **not** need to know which starting balance went with which record. Nor do we have to assume that one unit was present at the first response.

![Unavoidable triangle under a supply ceiling and a case where ignoring it fails](initialstock.png)

## Four numbers from three ensembles

The reference energy $E_0$ is a calibrated full classical pulse. Divide energies by $E_0$. The input consists of physically identical prefixes up to a randomly chosen stop. Let $R\ge0$ be the initially usable reserve with finite second moment, $T\in[0,1]$ the first mark in cumulative input units, and $Y_s$ the amount irreversibly committed to the load by input $s$. It is zero before the mark, nondecreasing, and
$$
 0\le Y_s\le R+s.
$$
Set $Y=Y_1$. A physical miss has $T=1,Y=0$. The assigned time is harmless for continuous inspections. All of these variables may depend on the same underlying history. Arbitrarily fast transfers out of a buffer are allowed. Any energy from elsewhere must be included in the budget. A thermal display can lag commitment, provided the independently measured shutter response really recovers the amount already committed.

Use a fresh uniform inspection $X$ independent of the history. Let $H=\mathbf1_{T\le X}$, and $L=Y_X$. Randomly interleave identically prepared groups.

| Group | Readout | Contribution |
|---|---|---|
| Starting balances | Read the store before the exposure. | $A=\mathbb E(R^2+R)$ |
| Complete pulses | Read total heat, tag count and heat from trials tagged by inspection. | $B=\mathbb E Y$ and $\mathbb E[H(Y-1)]$ |
| Interrupted pulses | Stop at inspection. Record the flag, stop and total heat. | $G=\mathbb E[(2X-1)H-2L]$ and $\mathbb E[L-H]$ |

The fourth number is $I=\mathbb E[H(Y-1)]-\mathbb E[L-H]$, the [inspection difference](lagarea.md). Each expectation divides by **all** scheduled trials in its group. The subtractions use the same flag law in the two groups. Do not discard misses. These are quantities to be measured, with no imposed mean curve, mark distribution, minimum jump, fixed starting sum, or pairing of reserve and payment.

With $J=1+A-B+G$, the [immediate commitment test](threeaverages.md) would stop at $J$. The general result is
$$
 \boxed{\mathbb E(Y-1)^2\ \le\ J+\sqrt{2(1+4A)I}.}
$$
The right side can be loose. It is a sufficient guarantee. For a mean of one the left side equals variance. Multiply by $E_0^2$ for physical squared error.

## Why the triangle is enough

Fix one possible history. Define $i=\int_T^1(Y-Y_s)\,ds$ and $x=(Y-R-T)_+$. The common-past assumption gives $I=\mathbb E i$. Monotonicity and the cumulative energy ceiling imply
$$
 i\ge\int_T^1(Y-R-s)_+\,ds=x^2/2.
$$
Here $Y\le R+1$ ensures that the triangle ends before the pulse does. This inequality bounds only the amount that **had to be funded later**. A previously funded payment held back until later can have $x=0$ and positive area. The area cannot in general bound all post-mark heat, as the [buffer counterexample](lagarea-control.csv) shows.

Integration over the shutter turns the contribution to $G$ into $T(1-T)-2(1-T)Y+2i$. Subtracting the squared error from the corresponding contribution to $J$ gives
$$
 (R+T-Y)(1+R+Y-T)+2i .
$$
For $Y\le R+T$ this is nonnegative. Otherwise it equals $-(1+2R)x-x^2+2i\ge-(1+2R)x$. Average and apply Cauchy–Schwarz. Since $\mathbb E(1+2R)^2=1+4A$ and $\mathbb E x^2\le2I$, the bound follows.

**An exact equality case.** Choose $(R,T,Y)=(0,.4,.42)$ with probability .3 and $(.75,.1,.9)$ otherwise. At the tag use everything present, then collect at incoming rate until the target is reached. Each triangle is filled exactly and $x=.02(1+2R)$. The [values](initialstock-data.csv) are $I=.000935$, $J=.01442$, and both the corrected bound and actual error equal .10792. This prevents decreasing the universal coefficient. It does not assert a sharp answer for every specified quadruple.

### Can the square root be replaced by a simpler linear correction?

No, even under several ideal calibrations. Let $T$ be uniform, $R=1-T$ and $v=\min(\epsilon,1-T)$. Conditional on $T$, with probability $1/(1+v)$ pay one immediately and then take incoming energy for another $v$ units. Otherwise flag and pay nothing. The full mean conditional on the tag is one. All the inputs except the interrupted payment can thus look exactly right.
$$
 \mathbb E(Y-1)^2=\epsilon-\epsilon^2/2,\qquad
 I=\int_0^1\frac{v^2}{2(1+v)}\,dT\sim\epsilon^2/2,\qquad J=2I .
$$
For $\epsilon=.01$ the actual squared error is .00995, the uncorrected answer .00009835 and the corrected one .02074. No constant times $I$ suffices for arbitrarily small $\epsilon$. A mark with no energy is essential to this example as written. The primary theorem does not assume such marks exist.

## Controls, quantum comparison and failure modes

* With $R=1-T$ and immediate unit payments, $I=J=0$. The conclusion holds even for nonuniform times. On a distribution of reserves with a 3% large component and delayed releases, the [held-out case](initialstock-data.csv) has error .0710, immediate estimate .01754, corrected limit 1.1701. The latter is too large to be useful.
* If an unmeasured source funds payments .5 and 1.5 equally at the same mark with $R+T=1$, both $I$ and $J$ vanish, yet error is .25. The larger payment violates the local budget. A hidden negative transfer can instead cancel the area. The [shutdown rule](threeaverages.md) $1\pm(s-T)$ after a uniform mark has $I=J=0$ and error $1/3$. It violates irreversible commitment. Cutting a pulse in a way that signals the planned stop in advance also invalidates the common-history calculation.
* One ideal photon at a fixed narrow carrier, with $E_0=\hbar\omega$ and a uniformly weighted temporal envelope, gives $Y=1$, $H$ with conditional mean $X$, and $L=H$ at an interrupted gate. For an empty participating store this gives $I=0,J=-5/6$. The negative bound rules out the assumed classical per-launch supply. It is consistent with ordinary quantum absorption. The [single-tag control](initialstock-data.csv) instead puts the photon in one ideal temporal bin at .5, giving $J=-.75$. A uniform spare reserve adds $5/6$ to $J$. With that reserve the first four averages of the uniform photon case can all be reproduced by an engineered cutoff that pays at once. The comparison does not select a unique microscopic mechanism.

## A finite aggregate test

For the [registered rule](initialstock-protocol.md) take $u=.02$. Use $\sqrt{2(1+4A)I}\le u(1+4A)/2+I/u$. Form the following linear score from block averages of 16 scheduled launches per group. Subscripts identify the group.
$$
 Z=1+u/2+(1+2u)\overline{R^2+R}
 +\overline{-Y+H(Y-1)/u}_{\rm full}
 +\overline{(2X-1)H-2L+(H-L)/u}_{\rm cut}.
$$
Record the starting reserve statistic with a calibrated nonlinear readout. Heat in the other groups can be totaled by gated integrators. Require $R\in[0,1]$ for the forecast, $Y,L\in[0,2]$, and flags in $\{0,1\}$. The score is below 105. For unresolved launches assign 2 for the reserve statistic, 50 for the entire full contribution, 51 for the entire cut contribution. Real nonresponses receive their actual zero energy. Check saturation, independent assignment, drift, multiphoton tails, thermal and switch delays, dark heating, additional work and tag loss. A .01 adverse bias allowance on the **combined** score is demanding. A systematic error of .0002 in $I$ alone consumes all of it.

Under the null of true error at least .10, the measured score has mean at least .09 given this allowance. For 20000 independent identically prepared blocks, form
$$
 K=\prod_{j=1}^{20000} [1+(.09-Z_j)/128].
$$
Each factor is positive and has null expectation at most one. Independence and Markov's inequality give $\Pr(K\ge200)\le.005$. Certify error below .10 only for $K\ge200$ with nonnegative average score and valid premises. A negative mean is a reason to recheck the apparatus. There is one decision, with no selection among several values of $u$ or block sizes.

There are 960000 launches per proposed experiment. In 100 [simulated experiments](initialstock-power.csv) per setting, all 100 ideal fixed devices met the criterion, 65 at $\epsilon=.01$ and 21 at .02. Monte Carlo standard errors for the latter two are .048 and .041. At .04 none passed despite the true error .0392. Power depends strongly on readout quality and on fluctuations within each group. If the blocked totals are harder to measure than single-event heat, compare the squared errors directly.

Run **python3 -B LocalExchange/initialstock.py** in the [pinned environment](README.md#replay), seed 91006. [Path optimizations](initialstock-mesh.csv) maximize cumulative loads at midpoint inspections, allowing delayed jumps. The minimum area for a .27 payment starting empty at zero is .03645, with 192-cell error below $4\times10^{-7}$. [36 additional programs](initialstock-systems.csv) maximize squared error over mixtures with fixed aggregate targets, up to 7225 possible triples. Discrete optimality checks use $10^{-8}$. Grids and quadrature are separate from simulated launches. The equality proof and order counterexample hold in the continuum.

**Decision.** This replaces a cap at the mark by a measured reserve moment and a supply law. The small triangle is the useful geometry. It gives no reason why the reference pulse itself should carry one particular action, or why a physical receiver should have a matching store.
