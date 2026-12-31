# 62U · A local read can work even while the wave is trapped

[Index](README.md) · [Prior work and test design](slope-protocol.md) · [Program](slope.py) · [Data](slope-data.csv) · [Checks](slope-tests.csv) · [Time scan](slope-series.csv) · [Replay](README.md#replay)

We can leave the switch connected, let the wave reflect and even let the hopping vary in time. The key is to look along the direction of the flip itself. The interaction cannot rotate that component of the bit directly. Its change measures the turning due to the bit's own gap.

In a simulated device with a deep enough well to trap part of the ordinary launch, the method recovers gaps 0.25 and 1.25. It needs one deliberately prepared bit, a calibrated clock and two readout directions. It can fail badly if the flip points along a different direction. The calculation uses the [known integrated equation for learning a Hamiltonian](slope-protocol.md).

![The spin projection can rise and then fall. The recovered gap stays constant for the calibrated axis and varies for a wrong axis](slope.png)

## What to measure

Use the Pauli matrices $X,Y,Z$ in the ready/set basis, with $Z|0\rangle=|0\rangle$ and $B=(I-Z)/2$. Prepare the bit along positive $Y$, the state $(|0\rangle+i|1\rangle)/\sqrt2$. On fresh launches measure $X$ at the start and end of an interval of duration $T$. In a third group measure $Y$ once at a time drawn uniformly within that interval. Each result is $+1$ or $-1$. Write $x_0,x_T,\bar y$ for the three population means. No repeated measurement on one wave is needed.

In frequency units take
$$
H(t)/\hbar=F(t)\otimes I+C(t)\otimes X+\omega I\otimes B.
$$
The rest can include the propagating wave, a compensating potential and additional inaccessible degrees of freedom. $F,C$ are Hermitian, possibly noncommuting. Assume bounded piecewise continuous generators here. No time knowledge of $F$ or $C$ is needed. Using $[B,X]=-iY$ gives the exact relation
$$
\boxed{x_T-x_0=\omega T\bar y .}
$$
The two unknown terms commute with $X$. The equation holds for any initial joint state. One has learned an angular frequency. Reporting a bare energy requires $D=\hbar\omega$ and the specified Hamiltonian convention. A completely classical array carrying two complex quadratures with these generators satisfies the identical phase relation.

## A time interval that cannot divide by zero

An ordinary ready-state launch on the line stays in the [correlated sector](offset.md) and has both transverse means zero. No inference follows. A free bit initially along $Y$ can also have $\bar y=0$ after a complete turn. To make the probe reliable, take $|\omega|\le W$, $\|C(t)\|\le g$, and the positive $Y$ input. Let $\Omega=\sqrt{W^2+4g^2}$.

In the $Y$ basis the off-diagonal block has norm at most $\sqrt{g^2+W^2/4}$ because it is a phase times $C(t)\pm i\omega I/2$. For the probability $q$ of negative $Y$, the two-sector probability current gives $|\dot q|\le\Omega\sqrt{q(1-q)}$. Integrating the angle $\arcsin\sqrt q$ from zero, or first regularizing at the endpoints, gives $q(t)\le\sin^2(\Omega t/2)$ up to $\Omega t=\pi$. Mixed preparations follow by purification. Consequently
$$
\bar y\ \ge\ \frac{\sin(\Omega T)}{\Omega T}\qquad(0\le\Omega T\le\pi).
$$
The continuous value at zero is one. This is sharp in the allowed class. A scalar $C=g$ and $|\omega|=W$ give a rotation about an axis perpendicular to $Y$ and attain equality. It is a simple use of [subspace speed geometry](slope-protocol.md). In the design $W=1.25,g=1,T=2/3$ this guarantees a mean above 0.63. The norm bound is useful for planning. A measured denominator separated from zero is sufficient for inference.

## What went wrong with a tilted link

Replace $X$ in the coupling by $X\cos\phi+Y\sin\phi$. The commutator now gives
$$
\dot x=\omega y+2\sin\phi\,\langle C(t)\otimes Z\rangle .
$$
At combined step 1.5 and gap 0.25, a tilt of 0.4 radian produces the apparent gap 0.72001. Changing only the orientation of the exchange can defeat the inference. With an independently bounded tilt add $2gT|\sin\phi|$ to the absolute error on the integrated equation. A coupling proportional to $B$ could even imitate a change of the gap itself. These assumptions cannot be dropped silently.

## Reproduction and a finite rejection rule

Run **python3 -B slope.py** here. In the 36-site device the held-out step 1.5 and gap 1.25 give $x_T=0.534599$, $\bar y=0.641519$. The lower gap gives 0.123195 and 0.739167. [Checks](slope-tests.csv) at seed 621235 also cover 30 time-varying complex backgrounds. The DOP853 tolerances and integration nodes vary separately. Final defects stay below $10^{-8}$. [Interval scans](slope-series.csv) are diagnostic, outside the primary design.

Use six groups, three at each gap, of 50,000 fresh binary signed readings. Bound systematic error on each signed mean by 0.004. The six sampling errors stay within 0.020 except with probability at most $12e^{-10}$. For a known aligned link, take all ratios with numerator in the measured difference plus or minus 0.048 and denominator in $T$ times the measured mean plus or minus $T(0.024)$. If the denominator interval crosses zero, report no estimate. Reject only a candidate outside the resulting interval, widened for any timing or alignment uncertainty. At the ideal means these intervals are $[0.148,0.359]$ and $[1.097,1.415]$ after rounding. The table's intervals for deliberately tilted controls assume alignment and are invalid as confidence intervals for the true gap. Calibrate axes, duration, drift, loss and readout in advance. This is spectroscopy on fresh probes, not an inference from untreated output counts.
