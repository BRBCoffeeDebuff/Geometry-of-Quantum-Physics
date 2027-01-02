# 88M · The best two equal waits

[Index](README.md) · [Prior work and test design](twinphase-protocol.md) · [Program](twinphase.py) · [Data](twinphase-data.csv) · [Gains](twinphase-trials.csv) · [Settings](twinphase-settings.csv) · [Replay](README.md#replay)

**Two equal waits can improve the count rate if we mix the waves between them.** At the best duration, the largest discrepancy across all gains falls from 13.769 to 12.983 percentage points. The price is a total interaction time about 69% longer. Spending that whole time in one unbroken drift can even make the wrong output brighter.

At a 70/30 preparation the new first-port rate is 68.235%. At 1/99 it is 13.362%. An ordinary analyzer with the gain already encoded in its amplitudes gives 70% and 1% directly. The new device receives a programmed phase difference instead. Matching the sign of that difference has proved easier than matching the count rate.

![Worst bias by interaction duration and probability versus the signed difference for three controls](twinphase.png)

## The exact comparison

Keep the [two-eigenphase device](halffringe.md). At each of at most two visits the phase is $\theta=a(p-x)$ with $a=\Omega\tau\ge0$. Here $p$ is the first gain, $x$ an independent uniform share held fixed within the trial, and $\tau$ the time per visit. All other controls, readout, and the chosen scale are independent of both $p$ and $x$. Every launch has one binary answer. Optimize the worst absolute deviation of its average first rate from $p$. There is no separate gain input.

[The endpoint argument](twodrifts.md) reduces the objective to the two extreme gains. Reflection and complementation followed by averaging never increase it. By [the two-way synthesis result](halffringe.md) the resulting contrast $S=2f-1$ ranges over exactly
$$
 S(\theta)=A\sin\theta+B\sin(2\theta)=\sin\theta\,P(\cos\theta),\qquad
 P(t)=A+2Bt,\quad |P(t)|\le g(t)=\frac{1}{\sqrt{1-t^2}},\quad -1<t<1 .
$$
The bounds hold over the full phase circle because a physical device remains a contraction at every phase. For $a>0$ write $c=\cos a$, $m=(1+c)/2$. The bias magnitude at the endpoints is
$$
 E=\frac12-\frac{1}{2a}\int_0^a S(\theta)d\theta
 =\frac12-\frac{1-c}{2a}P(m).
$$
The primitive gives this identity even after multiple turns. Zero duration or an integer number of full turns has best bias $1/2$.

**A sharp bound for each duration.** Put $u=1/\sqrt2$. For $0\le m\le u$ the tangent line
$$
 P(t)=\frac{1-2m^2+mt}{(1-m^2)^{3/2}}
$$
attains the pointwise bound $P(m)=g(m)$. Convexity gives the upper constraint. Its intercept is nonnegative and its slope lies between 0 and 2, so the lower constraint follows from $2|t|\le g(t)$, equivalent to $(2t^2-1)^2\ge0$.

For $m\ge u$ express $P(m)$ by linear extrapolation from $P(\pm u)$. The coefficient on $P(u)$ is $(u+m)/(2u)$, the coefficient on $P(-u)$ is $(u-m)/(2u)$. Using the upper bound $\sqrt2$ at $u$ and the lower bound $-\sqrt2$ at $-u$ gives $P(m)\le2m$. Equality holds for $P(t)=2t$, simply the doubled drift. The unconstrained tangent fails here. At $a=1$ its peak absolute contrast exceeds 2, giving negative probabilities.

**The global minimum.** For any feasible line the improvement over guessing is at most
$$
 H(a)=\frac1a\sqrt{\frac{1-\cos a}{3+\cos a}} .
$$
For $a\ge\pi$ this is at most $1/\pi$, less than the attainable improvement at $\pi/2$. On $(0,\pi)$ put $z=\tan(a/2)$. Then $H=z/[2\sqrt{2+z^2}\arctan z]$. Its derivative has the sign of
$$
 F(z)=2(1+z^2)\arctan z-2z-z^3.
$$
Since $F'(z)=z(4\arctan z-3z)$ and $\arctan z/z$ decreases strictly from 1 to zero, $F$ first increases and then decreases. It starts at zero, has $F(1)=\pi-3>0$ and tends to $-\infty$. Its unique positive root exceeds 1, hence $m=1/(1+z^2)<1/2$. The tangent is feasible there, so the upper bound is attained. This proves optimality over all common durations.

| Control | Total dimensionless exposure | Worst bias |
|---|---:|---:|
| One optimized visit | 2.331122 | .137694 |
| Two half turns | 6.283185 | .181690 |
| One uninterrupted drift of length $2a_*$ with quadrature mixer | 3.949503 | .285921 |
| Two visits at $a_*=1.974751411767$ | 3.949503 | .129825 |

At the optimum $A=.94303661$ and $B=.17539863$. The sign is correct on the whole physical difference range except the tie since $A>2|B|$ and $a_*<\pi$. The second visit improves the best calibration by .787 percentage points. It cannot remove the [continuous-response obstruction](twodrifts.md). The pairing of successive visit counts in the half-turn calculation depends on that duration.

## Verification and possible test

Run **python3 -B LocalExchange/twinphase.py**. The [settings](twinphase-settings.csv) use the [88L convention](halffringe.md). Two complex amplitudes evolve through the recorded projectors. Integrating the resulting squared first component with 96 Gauss nodes gives the [rates](twinphase-trials.csv). Against the formula the synthesized response differed by less than $10^{-14}$ at 24,001 shifted phases. An independent intersection of 8,192 half spaces in the two coefficients, optimized over 16,000 scale values through $2\pi$, gave .12982546. A continuous scalar optimizer on the proven first interval agreed within $10^{-11}$. The sampled constraints relax the true bound. Grid points do not give a statistical confidence interval.

Use the same exposure in both test arms at $p=.01$. Compare the mixed device with the uninterrupted quadrature drift. Randomize and log independent uniform shares, use single heralded photons in separated gates and calibrate total transmission to .72 in both arms. Ideal first-click probabilities per gate are .09621 and .20338 respectively. The second probabilities are .72 minus those values, the missed fraction .28, and the coincidence fraction zero. For 5,000 independent gates per arm, reject equal rates if the uninterrupted excess exceeds .02448 plus certified systematic error, one-sided Hoeffding level .05 for this single comparison. Check phase per pass, launch distribution, mixer errors and path-dependent loss independently. Include all gate patterns and bound false counts, extra photons and recovery effects before applying this comparison. A failure tests the programmed controls and source assumptions. Classical intensities and quantum single-photon probabilities give the same ideal fractions.

The apparatus assumes the difference coupling and an existing photon. It supplies neither the action scale nor a physical origin for the individual record. The next question is which cost persists when there is no fixed visit length.
