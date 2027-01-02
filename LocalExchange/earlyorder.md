# 84S · The largest signal is already visible early

[Index](README.md) · [Prior work and test design](earlyorder-protocol.md) · [Program](earlyorder.py) · [Data](earlyorder-data.csv) · [Bounds](earlyorder-bounds.csv) · [Checks](earlyorder-checks.csv) · [Precision](earlyorder-trials.csv) · [Replay](README.md#replay)

**Scope correction from the repository audit.** [74P](stillcenter.md) already proved strict ordering with feedback for the constant drive up to time 1. I missed that result in the initial screen. The extension here covers a moving center, shaped nonnegative links and a longer static example. It uses a phase sign argument without conservation of a time-independent Hamiltonian. The uniform positive seed and slope bounds are useful in [84U](longdecisions.md).

A tuning fork slightly closer in pitch to a driver can ring a little louder. Here the driver itself changes as the other forks ring. Surprisingly, we can still guarantee the order of **every** reading if we start below all their pitches and stop sufficiently early. That includes pitches too close for a particular meter to tell apart.

For example take two branches with frequencies .01 and .99, the center at −.2 and total coupling .4 for 1.5 time units. The center keeps .71997. The two deposits are about .15920 and .12083 of the prepared action. The lower frequency comes first even though it receives less than a sixth. This information could start a separate contest in a powered receiver.

![Early deposits have the right order on the left, often by a tiny margin. Attenuating the first link before normalizing all links can reverse that order on the right.](earlyorder.png)

## What the meters would have to measure

Use a programmable lossless wave network, initialized only at its center. Measure the two or more individual branch intensities and the center on each launch at one fixed time. In the [canonical implementation](../PhaseRouting/README.md) these branch fractions equal the respective action changes divided by $N$ up to this instant. The source supplies the total branch gain. Any quench, transducer or subsequent drive has to be accounted for separately. Ordinary coherent propagation gives the same powers. One quantum in the input gives these as probabilities for separate ideal counting trials, including the central output. It cannot furnish the simultaneous powers from a single photodetection.

For 60/30/10 we used the same 4,096 input points in each row. An entry is resolved here when the **true** difference between the top two exceeds twice a per-channel absolute error budget $e=10^{-6}$ in units of $N$. This guarantees the correct ranking under bounded readout errors.

| Drive | Mean central fraction | Median lead | Resolved | Unresolved |
|---|---:|---:|---:|---:|
| First 1 of duration 8 | .999610 | .00000114 | 914 | 3,182 |
| First 2 of duration 16 | .998522 | .00001756 | 3,838 | 258 |
| Constant, duration 1.5 | .711172 | .00485966 | 4,094 | 2 |

[Other error budgets](earlyorder-trials.csv) show why a strict mathematical order says little about a robust readout. A measured lead above $2e$ also certifies the true rank. The two tests may classify different trials as uncertain. Calibrate links, pitch, launch purity and meter errors independently. For a fixed preselected pair whose frequency separation is certainly at least $D>0$, a measured lower-pitch minus higher-pitch deposit below $\ell D/m-2e$ contradicts the assumptions if $\ell$ is a certified lower bound over the control errors, including timing. Allow additional model error for link imbalance or loss. In the flat three-port drive with $D=.1$, even the conservative minimum contrast is .0002808. For independent repeats with unbiased bounded readings in $[0,1]$, a single mean difference has Hoeffding half-width $\sqrt{2\log(40)/n}$ at 95% coverage. Systematic errors survive averaging. The grids here are quadrature, with no sampling claims.

## Ordering theorem

Use dimensionless time (physical angular frequency scale times seconds) and normalize action to one. Remove constant link phases. For any finite $m\ge2$ and fixed $d_i\in[0,1]$ solve

$$
 i\dot c=a(t)c+b(t)\sum_i y_i/\sqrt m,\qquad
 i\dot y_i=d_i y_i+b(t)c/\sqrt m,\qquad c(0)=1,\quad y_i(0)=0.
$$

The controls are real continuous, $a_{\min}\le a(t)\le-h<0$, $b(t)\ge0$ and $b$ is positive on an interval. Through the reading time $\tau$ define $B(t)=\int_0^t b$, $B=B(\tau)$, $M_j=\int_0^\tau t^j b(t)\,dt$. Require

$$
 B<\pi/2,\qquad C=(1-a_{\min})\tau-\log\cos B<\pi .
$$

Write $H=2(BM_2-M_1^2)>0$, $U=1-a_{\min}+\max b\,\tan B$. Then $q_i=|y_i(\tau)|^2$ obeys, for $d_i<d_j$,

$$
 0<\ell=H\cos^2 B\,h\,\frac{\sin C}{C}
 \ \le\ m\frac{q_i-q_j}{d_j-d_i}\ \le\ H U.
$$

Tied frequencies have equal readings. All $m q_i$ lie between $B^2\cos^2 B\cos^2(C/2)$ and $B^2$. Total branch action is at most $\sin^2 B$.

**Proof.** Norm is conserved by the Hermitian matrix. Write $c=r e^{i\theta}$ starting at zero phase. Cauchy–Schwarz gives $|\dot r|\le b\sqrt{1-r^2}$ while $r>0$. Hence $r(t)\ge\cos B(t)$, by integrating the angle from the last point with $r=1$ and taking limits. This excludes a first zero. Also

$$
 \dot\theta=-a-\frac{b}{\sqrt m\,r^2}\sum_i\operatorname{Re}(\bar c y_i)
 \le -a_{\min}+b\tan B(t).
$$

Consequently the phase differences $\Delta_d(t,s)=d(t-s)+\theta(t)-\theta(s)$, $s<t$, are at most both $C$ and $U(t-s)$ for $0\le d\le1$. Here $\int b\tan B(t)\,dt=-\log\cos B(t)$ up to a constant.

The important sign follows from the exact driven solution

$$
 y_i(t)=\frac{-i}{\sqrt m}e^{-id_i t}\int_0^t b(s)c(s)e^{id_i s}ds,\quad
 \operatorname{Re}(\bar c(t)y_i(t))=
 -\frac{r(t)}{\sqrt m}\int_0^t b(s)r(s)\sin\Delta_{d_i}(t,s)\,ds.
$$

Initially $\dot\theta\ge h$. At a putative first zero of this derivative every earlier phase difference would be in $[0,C]$, making each real part nonpositive. The phase equation would give $\dot\theta\ge h$, a contradiction. The same sign now gives $\dot\theta\ge h$ everywhere. Thus $\Delta_d(t,s)\ge h(t-s)$.

Freeze the actual common history $c$ of this run and consider $F(d)=|\int_0^\tau b(t)c(t)e^{idt}dt|^2$. Then $m q_i=F(d_i)$. We vary a Fourier argument only. Varying a physical branch in a different run could change the entire drive. Project the integrand onto the middle of its phase interval, of width at most $C$, to obtain the stated positive lower bound. Differentiation gives

$$
 -F'(d)=2\int_{0\le s<t\le\tau} b(s)b(t)r(s)r(t)(t-s)\sin\Delta_d(t,s)\,ds\,dt.
$$

Use $x\sin C/C\le\sin x\le x$ on this interval. Twice the integral of $b(s)b(t)(t-s)^2$ over the triangle is $H$, positive by the nonzero time spread. Integrating the derivative proves the claim. With zero coupling every deposit vanishes. No strict ordering follows in that limit.

## What was simplified

In [Note 12](../PhaseRouting/README.md) the frequencies $d_i=X_i/(X_i+p_i)$ code the order of the known minimum adjustment. The theorem needs just a strictly increasing bounded calibration of that score. Under the original uniform shares its largest branch has the known probabilities $p_i$ for any positive gains, including arbitrarily small ones. This reuses the prior selector. Neither the gain inputs nor the distribution of shares follows from early ordering. For the **label**, the constant drive removes the sweep, the spectral gap condition and the infinite-time limit. For **amount**, every leaf is populated. The [finite-time obstruction](../PhaseRouting/FollowUp/deposits.md) remains intact.

The shortest weak-drive calculation replaces $c$ by $e^{-i\int a}$. A constant pulse then gives a squared sinc response centered at $a$. The [checks](earlyorder-checks.csv) show a branch error of .01932 for that approximation in the worked example. The proof includes depletion. Extending the flat pulse to 13 reverses the selected label on 2,481 of 4,096 three-port points. Putting the center above all leaves reverses it on all 4,096. Reducing link 1 by 20% before normalization changes 2,458. A common phase operation alone guarantees none of these rankings.

[Bounds](earlyorder-bounds.csv) and [simulation](earlyorder-data.csv) use direct star evolution without a comparator in its equations. [Replay](README.md#replay) uses DOP853, two RK4 meshes, 96-node quadrature of the common history and constant-matrix diagonalization. The largest refined RK4 error in the reference cases is $1.33\times10^{-11}$, the largest history discrepancy $2.28\times10^{-13}$. Scrambled Sobol seeds 8419 plus dimension $m$ and reference generator seed 8419. The next question is whether an ordinary amplifier can use that small lead without being told which port leads.
