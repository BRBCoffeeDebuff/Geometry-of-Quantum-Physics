# 86H · How far can one arrival predict?

[Index](README.md) · [Prior work and test design](earlytrace-protocol.md) · [Program](earlytrace.py) · [Data](earlytrace-data.csv) · [Late failures](earlytrace-trials.csv) · [Replay](README.md#replay)

A single unusually fast arrival can tell us what happens when we swap the ports. Under the calibrated conditions of [86D](weakdirect.md), if the forward fraction reaches **62.21265625%** at the chosen stop, the reverse fraction must be **0.78765625%**. Those numbers were one example. Now the second follows from the first for any allowed fixed device, including ones with hidden modes.

If the forward result is only known to be at least 62%, the reverse result is below **4.67%**. The guarantee becomes weak away from the optimum. At 60% the simpler [average bound](switchends.md) works better.

![Fixed-time response band and reverse inference under imperfect forward arrival](earlytrace.png)

The response curve concerns a single pair of modes. A movie of all internal currents or a unique microscopic Hamiltonian would be a stronger conclusion. In particular there is no reason to translate a negative argument of the curve into physical travel to the past. Swapping the endpoints of a unitary matrix gives the required probability at positive laboratory time.

## From a single fraction to a curve

Use a fixed Hermitian generator $H$ with occupied spectrum in $[-1,1]$ after subtracting the common carrier and scaling by the calibrated angular half bandwidth. Take orthogonal unit launch $u$ and receiver $v$, and $|v^\dagger Hu|\le d\le1$. Let $0<t<\pi$ and require $d<\cot(t/2)$, so the ceiling is on its rising branch. Define

$$
I(h)=d\sin h+(1-d^2)(1-\cos h)/2,\qquad
\epsilon=I(t)-|v^\dagger e^{-itH}u|.
$$

By [86D](weakdirect.md) this **amplitude** deficit is nonnegative. Rephase $v$ once to make the amplitude at $t$ real nonnegative. Then if $\epsilon=0$,

$$
v^\dagger e^{-ihH}u= I(h)\qquad\text{for every real }h.
$$

The weaker conclusion for $\epsilon>0$ uses

$$
m=1-\cos t,\quad R=m(1+d^2)/2,\quad a=1-R,\quad b=\sin t-md,\quad
c=\sin t\,(a t^3/12+b^2t/6).
$$

All are positive in the stated range. For $L=(1-\cos h)/m$ the amplitude error at $h$ is at most

$$
L\epsilon+\sqrt{\epsilon\left[
\frac{2d}{b}(\sin h-L\sin t)^2+
\frac{2R}{c}\left(\frac{|h|^3+Lt^3}{6}\right)^2
\right]}.
$$

Take this allowance on both sides of $|I(h)|$, clip the amplitude interval to $[0,1]$ and square. One fixed rephasing works for the entire interval. A carrier shift adds only a common time-dependent phase.

### Why the frequencies are constrained

Write $Z(x)=e^{-itx}-a+ibx$. The [line proof](weakdirect.md) gives $|Z|\le R$. We need the stronger pointwise statement

$$
R^2-|Z(x)|^2\ge c\,x^2(1-x^2).
$$

For $0<x\le1$ divide the left side by $x\sin(tx)$ to get $2b-2a\tan(tx/2)/x-b^2x/\sin(tx)$. It vanishes at 1. The last two quotients have nonnegative power series in $x^2$ with quadratic coefficients $t^3/24$ and $t/6$ respectively. For the first use the recurrence from $\tan'=1+\tan^2$. For the second iterate $\sin y/y=\prod_{j\ge1}\cos(y/2^j)$ and use nonnegative coefficients of $\sec$ from $\sec'=\sec\tan$. These series converge on the interval since $t<\pi$. Keeping the quadratic differences alone and using $\sin(tx)\ge x\sin t$ proves the claim. Evenness covers negative $x$.

Set $D=-i v^\dagger Hu$ and $\delta=R^2-\|Z(H)u\|^2$. Then

$$
\epsilon=(R-\operatorname{Re}v^\dagger Z(H)u)+ b(d-\operatorname{Re}D)
\ge\frac{\delta}{2R}+\frac{b|D-d|^2}{2d}.
$$

Use Cauchy–Schwarz and $|D|\le d$. At $d=0$ omit the last term and use $D=0$. Thus the spectral mean of $x^2(1-x^2)$ is bounded by $\delta/c$. At zero deficit only frequencies $-1,0,1$ can be occupied. In fact $Z(H)u=Rv$, and averaging $Z$ against the launch gives zero by orthogonality. Its imaginary part forces equal endpoint weights and its real part gives total endpoint weight $R/m$. Degeneracies inside each frequency remain free.

### Interpolating the rest of the motion

The quadratic matching $e^{-ihx}$ at the three nodes is $1-i x\sin h-(1-\cos h)x^2$. The remainder has modulus at most $|h|^3|x|(1-x^2)/6$. To use the real interpolation formula for this complex function, project onto the phase of the pointwise error before applying it. On the input vector the remainder norm is thus at most $|h|^3\sqrt{\delta/c}/6$. Subtract $L$ times the corresponding formula at $t$ to cancel the unknown quadratic moment. Orthogonality removes the constant. The amplitude error is bounded by

$$
L\epsilon+|\sin h-L\sin t|\,|D-d|+
(|h|^3+Lt^3)\sqrt{\delta/c}/6 .
$$

Combining the last two terms with the previous shared deficit by Cauchy–Schwarz proves the stated bound. For $h=-t$ and the benchmark $t=\pi/2,d=0.35$, it is at most $\epsilon+3.426\sqrt\epsilon$. Inserting the forward lower bound 0.62 gives reverse probability below 0.0467.

## Where prediction fails

Small clock errors accumulate. Scale the attaining matrix by $1-3/(4n)$, keeping the original upper bounds on bandwidth and direct strength. The shortfall tends to zero. At $h=2\pi n$ the ideal amplitude is zero, while the scaled device has the same probability as at $+\pi/2$ in the ideal device. Thus **no error allowance vanishing with the deficit can hold uniformly for all times**. The large allowances in the second table are deliberate. The theorem also excludes the plateau where $b=0$.

For 3 and 9 modes the checks compare spectral propagation, the swapped matrix exponential and a separately integrated reverse leg, including additional complex terms, a changed loop phase, a slowed clock, zero and unit caps, and $t=1.314,d=0.287$. Seed 8608. The numerical tolerance is $10^{-8}$. Sampling a time mesh only checks implementation. The proof controls the continuum.

## Measurement cost

A bench can compare calibrated power fractions directly with the curve. Independently check direct slope, timing, preparation, directional gain and stability under port exchange. For a counting version, preselect one pair of stops and form one-sided lower confidence limits for both fractions on independent launches. Allow 0.005 error probability per limit and use every launch. At two million shots per direction the Hoeffding deduction is about 0.001151 each. Deduct the independently bounded upward bias as well. With exact benchmark caps reject if the forward lower limit is at least 0.62 and the reverse lower limit exceeds 0.0467. If calibration changes the caps, maximize the allowed reverse result over the uncertainty set first. Low precision quickly exhausts the 0.002127 gap to the benchmark ceiling. The [average comparison](switchends.md) can be much cheaper. No gain in sensitivity to fundamental departures from quantum mechanics follows.
