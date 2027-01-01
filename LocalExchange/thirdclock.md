# 75M · A third stop separates two and four modes at equal speed

[Index](README.md) · [Prior work and test design](thirdclock-protocol.md) · [Program](thirdclock.py) · [Data](thirdclock-data.csv) · [Matrices](thirdclock-generators.csv) · [Trace](thirdclock-trace.csv) · [Errors](thirdclock-slack.csv) · [Trials](thirdclock-trials.csv) · [Replay](README.md#replay)

Imagine trying to reproduce the motion of a signal with only two wave components. The source starts in one arm and finishes in the other. You can change the drive and its phase on every launch, but there is a calibrated speed limit. At three different times on separate launches, a detector reads one sign.

With the settings below, a pure two-mode description can score at most **0.4243**. Connect a second two-level system, keep exactly the same maximum speed, and the score can reach **0.6000**. The extra system lets the visible signal pass through a state with no preferred arm or phase while the complete wave stays pure.

![Three stops in an explicit four-mode evolution, and the ceiling for a two-mode explanation](thirdclock.png)

This is a distinction between two models of the apparatus. Ordinary quantum mechanics predicts the larger result. Four classical complex wave amplitudes, read by summing intensities over the unresolved partner, give the same means. An unconstrained two-mode device can fit them as well. The speed limit on **each launch** is central.

## One binary question at each stop

The maximum ray speed is $\Omega$ in radians per unit time. Use $\Omega t$ as the time coordinate. For a unitary generator a spectral span at most $2\hbar\Omega$ suffices, since its energy standard deviation is bounded by half that span. Arm endpoints are the north and south poles. Write $X,Y,Z$ for orthogonal sphere directions and their Pauli analyzers, and $M=(X+Y)/\sqrt2$.

Fix $0<a\le1/3$, $\gamma=\arcsin a$, $k=\cos\gamma$. The four consecutive time allowances in scaled units are

$$
 \pi/4,\quad \gamma/2,\quad\gamma/2,\quad\pi/4 .
$$

For $a=.30$ these are .785398, .152346, .152346 and .785398. Measure only once on each launch. At the first stop measure $X$, at the middle stop $M$, or at the third stop $Y$. With signed means $u,v,w$ use

$$ S=u-\sqrt2 k v+w. $$

The analyzer choices must sample the same preparation and trajectory law. A balanced two-port mixer can select these three relative phases. No detector access to an individual path is assumed.

## Sharp ceiling for pure two-mode paths

For a single path call the three unit Bloch vectors $A,B,C$. Since sphere distances are twice ray distances the timing implies

$$
 A_z\ge0,\quad C_z\le0,\quad A\cdot B\ge k,\quad C\cdot B\ge k.
$$

The score on that path is $(A_x-k B_x)+(C_y-k B_y)$. We prove $S\le\sqrt2 a$ pointwise. This proves the ensemble bound without any restriction on correlations between speed, phase or preparation choices consistent with the endpoints.

Reflect the polar coordinate and exchange $A,C$ and $x,y$ if needed so that $B_z\ge0$. Put $z=B_z^2$, $\rho=\sqrt{1-z}$. The transverse part of $C$ has dot product at least $k$ with the transverse part of $B$. Thus $\rho\ge k$ and $z\le a^2$.

For a unit vector constrained to dot at least $k$ with $B$, its largest $x$ component is $1$ if $B_x\ge k$. Otherwise it is $kB_x+a\sqrt{1-B_x^2}$ by projection onto the rim of the cap. The same formula applies to $y$. Each residual component in the score is at most $a$ since $|A-kB|,|C-kB|\le a$. If $B_x\ge k$ or $B_y\ge k$, one residual is at most $1-k^2=a^2$, and $a+a^2\le\sqrt2 a$ in our range.

In the other case put $T=|B_x|$. Then $A_x-kB_x\le a\sqrt{1-T^2}$. To bound $C_y$, maximize that coordinate in the **disk** of transverse vectors with dot at least $k$ against $(B_x,B_y)$. Since $B_y<k$ the maximum is on the limiting chord. This gives

$$
 C_y-kB_y\le \frac{k z}{\rho^2} B_y+\frac{\sqrt{a^2-z}}{\rho^2} T
 \le\frac{kz}{\rho}\sqrt{1-T^2}+\frac{\sqrt{a^2-z}}{\rho^2}T .
$$

Use $B_y/\rho\le\sqrt{1-T^2/\rho^2}\le\sqrt{1-T^2}$. By Cauchy–Schwarz the sum is at most the square root of

$$
 (a+kz/\rho)^2+\frac{a^2-z}{(1-z)^2}
 \le 2a^2+z(2a+3a^2-1)\le2a^2.
$$

Indeed $k/\rho\le1$, $z\le a^2$, and subtracting $a^2$ from the second term leaves $-z(1-2a^2+a^2z)/(1-z)^2$. This proves the bound. For equality take $B=\pm M$, $A=kB+a(X-Y)/\sqrt2$ and $C=kB-a(X-Y)/\sqrt2$. Join consecutive points and the poles by shortest segments. Equal weights for the two signs give $(u,v,w)=(a/\sqrt2,0,a/\sqrt2)$.

The extension to **every** $a$ fails. The numerical search already exceeds this ceiling at .4. For an exact control at $a=.5$, take $B=(0,k,a)$, $C=Y$, $A=kB+aX$. All constraints hold and $S=a+a^2=.75>\sqrt2 a$. The .30 example lies inside the proved range.

## A four-mode program meeting the same limits

Use the [qubit fidelity hemisphere](mixedturn.md) for the observed system. Take reduced Bloch vectors $aX,0,aY$ at the three stops. They have consecutive Bures angles precisely equal to the stated allowances from pole to pole. This can be realized with one two-level partner.

Identify a joint state with its $2\times2$ coefficient matrix $W$, so the visible density matrix is $WW^\dagger$. For the middle three states use $W=\sqrt{\rho}$ with $\rho=(I+r\cdot\sigma)/2$. For the initial state keep only the first row of the first square root and normalize that row. For the final state keep only the last row of the last square root and normalize. Successive global overlaps are real and equal to $\cos$ of the four allowances. At the outside this follows from the equal diagonal populations. In the middle it follows by summing the square roots of eigenvalues $(1\pm a)/2$ and dividing by $\sqrt2$.

For consecutive normalized joint vectors $p,q$ at angle $h$, set $v=(q-p\cos h)/\sin h$. Use the dimensionless Hermitian generator

$$
 G=i(|v\rangle\langle p|-|p\rangle\langle v|),\qquad H=\hbar\Omega G.
$$

It rotates $p$ to $q$ in scaled time $h$, with spectrum $-1,0,0,1$ and unit uncertainty all along. Thus the same maximum speed suffices. The [complete generator table](thirdclock-generators.csv) supplies all four matrices in row-major basis order $00,01,10,11$. The visible score is $2a$. This is also an upper bound for a fixed reduction of any larger pure system with the same caps. Apply the hemisphere lift to $A,B,C$ to obtain unit vectors in four real coordinates. Each inner dot is at least $k$ by monotonicity of fidelity, so each residual component is at most $a$. The two can now be maximal together.

## Tolerance, falsification and replication

Allow each interval an additional .001 ray radian and each endpoint .001 Bloch radian of alignment error on every realization. Then $A,C$ can miss their required hemispheres by at most $\eta=.003$ sphere radians. Move each offending point to the equator at cost at most $\eta$. The new middle allowances are bounded by $\gamma'=\gamma+.002+\eta$. Set $a'=\sin\gamma'$, $k'=\cos\gamma'$. Since $a'<1/3$, changing the score coefficient back and allowing for the two corrections yields the conservative ceiling

$$
 U=\sqrt2(a'+|k'-k|)+2\eta=.4391423\ \text{approximately}.
$$

This angular budget requires independent bounds on control bandwidth and strength, endpoint preparation, motion during switching and interruption timing. Mean drive power alone does not certify it. Use a fixed visible reduction and independent calibration of the mixer axes, efficiencies, sign coding and false positives. Count missing positive outcomes as zero successes and retain the individual time and loss records. Require total residual probability bias at most .003 per axis.

With $n=16384$ independent launches per setting and coefficient vector $c=(1,-\sqrt2 k,1)$, the sole registered rejection is

$$
 \hat S> U+.006\|c\|_1+\sqrt{2\|c\|_2^2\log(1000)/n}=.515992
$$

approximately. The one-sided risk bound is .001. In 20,000 synthetic experiments with seed 75013 the adverse ideal boundary never rejected, and the adverse partner model rejected 19,998 times. Removing the speed constraint lets pure signals independently visit the two eigenstates of each analyzer with probabilities chosen for the same means. This control also always rejected. A positive result challenges the speed-limited pure description within the calibration assumptions.

Run the program in the replay environment. It checks all four generators, propagates by exponentials and a separate DOP853 solver, and traces over the partner. At .30 a six-variable constrained optimization over pure sphere directions matched the exact ceiling within $10^{-5}$. Five of 28 starts failed convergence or feasibility and three others returned inferior local maxima. Tables include these counts and the wider-angle failure. The time samples in the trace are numerical checks only.

**Decision.** This is a gap between two physical models at a calibrated speed. It supplies neither a new action unit nor a departure from conventional wave physics. How much visibility must disappear at the middle stop for a given intermediate score?
