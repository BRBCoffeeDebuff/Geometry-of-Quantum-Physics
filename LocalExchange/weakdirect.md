# 86D · A sharper clock test for a weak direct link

[Index](README.md) · [Prior work and test design](weakdirect-protocol.md) · [Program](weakdirect.py) · [Data](weakdirect-data.csv) · [Spectral search](weakdirect-trials.csv) · [Other arrays](weakdirect-random.csv) · [Replay](README.md#replay)

Start with everything in the incoming wave and the pad empty. Measure the fraction that gets there by a particular time. A surprisingly early arrival can establish a **minimum strength of direct coupling**, even when the instrument cannot see any intermediate modes.

At the earliest possible full arrival for an unrestricted pair of modes, a direct strength capped at 35% of the angular half bandwidth allows **62.21%** to arrive. The previous safe estimate allowed 72.25%. A simple three-mode rotation reaches the tighter ceiling. Conversely, 99% arrival at that time requires direct strength at least 89.99% of the half bandwidth, rounded to two decimals.

![Arrival limits at several direct strengths and comparison with the earlier bound and a numerical search](weakdirect.png)

Here connection strength describes the initial rate of amplitude change into the target. It is different from the integrated energy on a link in [86C](fastsupply.md). All predictions apply equally to ordinary wave fractions and single-excitation probabilities in the same apparatus.

## The sharp bound

Assume fixed lossless linear evolution. Subtract a common carrier and scale the generator by an upper bound $\Omega$ on the half width of its occupied angular frequencies. Call the result $H$, with launch spectrum in $[-1,1]$, and set $t=\Omega\tau$ at laboratory time $\tau$. Use a unit launch $u$, orthogonal projection $P$ onto an initially empty target, $Pu=0$, and a calibrated cap $\|PHu\|\le d\le1$.

For $0<t\le\pi$ put $r=\min(d,\cot(t/2))$. Then

$$
\boxed{\quad \|Pe^{-itH}u\|^2\ \le\
\left[r\sin t+(1-r^2)\sin^2(t/2)\right]^2.\quad}
$$

The maximum is attained at each time. In particular the earliest complete arrival is $2\arctan(1/d)$ in scaled time, with the value $\pi$ at zero. The bound starts at zero and is nondecreasing up to complete arrival. For example, on the first branch its amplitude derivative is $d\cos t+(1-d^2)\sin t/2$, positive up to that time. Afterward choose a smaller link to finish exactly at the requested time. The maximizing device can depend on the stop.

At $t=\pi/2$ an arrival fraction $q$ therefore requires

$$
d\ge\max\{0,1-\sqrt{2(1-\sqrt q)}\}.
$$

At $d=0$ this recovers [60F](early.md). At $d=1$ it gives the usual two-mode speed limit up to $\pi/2$.

### Proof by enclosing a circular arc

For $0<t<\pi$ write $m=1-\cos t$, $s=\sin t$ and choose

$$
R=m(1+r^2)/2,\qquad a=1-R,\qquad b=s-mr .
$$

Both $a,b$ are nonnegative because $r\le\cot(t/2)$. The line $a-ibx$ stays within $R$ of $e^{-itx}$ for every $-1\le x\le1$. To see this, the squared error subtracted from $R^2$ is

$$
2 b x\sin(tx)-2a(1-\cos(tx))-b^2x^2.
$$

This vanishes by substitution at $x=0,1$. On $0<x\le1$ divide by $x\sin(tx)$. The result is $2b-2a\tan(tx/2)/x-b^2 x/\sin(tx)$, nonincreasing because $\tan y/y$ and $y/\sin y$ increase on the respective ranges. Thus the difference is nonnegative. Use symmetry for negative $x$ and continuity at the limiting times.

The spectral theorem bounds the norm of the error applied to $u$ by $R$. Projection kills the constant term, and the linear term costs at most $bd$. Thus the amplitude is at most $R+bd$. Since $b(d-r)=0$, this equals the expression in brackets. This is where the weaker link information in the older inequality can be used a second time.

### A device that attains the bound

In source, intermediate, pad order let $k=\sqrt{(1-r^2)/2}$ and

$$
H=iA,\quad A=\begin{pmatrix}0&-k&-r\\ k&0&-k\\ r&k&0\end{pmatrix}.
$$

The angular speed is $\sqrt{2k^2+r^2}=1$. With $A^3=-A$ the pad amplitude is the $(3,1)$ entry of $I+A\sin t+A^2(1-\cos t)$, exactly $r\sin t+k^2(1-\cos t)$. The direct and two-link amplitudes add in phase. With three nonzero links this construction needs phases around a loop. Whether reciprocal real couplers can do as well is a separate question.

### Attempts to exceed the bound

* Independently evolve the three modes by DOP853 and matrix exponential, including the time 1.937 and links 0, 0.1, 0.35, 0.75 and 1. Check agreement to $10^{-8}$. Evolve 72 further asymmetric complex examples up to 17 modes, seed 8614, varying target rank. None exceeds the bound. These are numerical checks.
* Search in frequency space. For a unit target vector $v$ the cross weights $z_j=\langle v,E_j u\rangle$ from the spectral projections have $\sum |z_j|\le1$, $\sum z_j=0$ and $|\sum x_j z_j|\le d$. Conversely take components of magnitudes $\sqrt{|z_j|}$ and appropriate phases on both vectors, padding leftover norm on disjoint nodes. Thus every feasible list is physically realizable. The program maximizes the real part of the transition amplitude using a linear program on a finite grid of frequencies and weight phases. For a lower bound it also sets the real first moment to zero. This search never uses the proposed formula. The largest amplitude deficit falls from 0.01023 at 9 nodes and 16 phases to 0.00919 at 33 nodes and 16 phases, then below 0.000046 at 256 phases. An asymmetric grid is retained separately. These discretization errors exceed the propagation error.
* If the true bandwidth is twice the reported value, even the zero-link three-mode example can deliver everything by the nominal $\pi/2$. With the quoted bandwidth it could deliver only one quarter. Independent calibration matters.

## What to measure

Send a known mode into an empty array. Independently bound the frequencies and the initial amplitude slope at the target by spectroscopy and short-time coherent response. Calibrate leakage of the prepared pulse into the target, clock error, dark counts, loss and detector response using blocked and bypass runs. Choose a single stop with $t\le\pi/2+0.01$, $d\le0.36$ and combined upward probability bias at most 0.01. The predicted fraction before bias is at most 0.639255. For 2,000 independent single-excitation launches reject the calibrated assumptions at **1,367 or more** definite target records, since the one-sided 1% Hoeffding margin is $\sqrt{\log(100)/4000}$. Count all launches and give no credits for ambiguous or missing records. This is conditional on the stated calibration bounds. The grid and additional times are exploratory. A classical power experiment instead needs a lower uncertainty limit above the calibrated ceiling.

An excess would first challenge bandwidth, unintended coupling, initial emptiness or time independence. Both ordinary wave theory and quantum mechanics allow the attaining device. The result gives no quantization of action and no photon path.
