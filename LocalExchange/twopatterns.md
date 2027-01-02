# 87O · Which way did the wave come back?

[Index](README.md) · [Prior work and test design](twopatterns-protocol.md) · [Program](twopatterns.py) · [Data](twopatterns-data.csv) · [Checks](twopatterns-checks.csv) · [Trials](twopatterns-trials.csv) · [Replay](README.md#replay)

**Send a calibration pulse through the device in each direction.** The forward pulse shows where newly arriving power goes. The pulse through the inverse shows which branches can be occupied when the next sweep begins. Each meter counts what arrived minus what was already there. Knowing only the first pattern misses the second term.

![One forward pattern with two possible returns, and the error in assigning fixed fractions to a signed total](twopatterns.png)

Consider a balanced coupler between the center and port 1, leaving port 2 alone. In a second device swap only the two input ports before this coupler. Both send a central launch to port 1 with fraction .5. With common half-turns the second changes are **(−.5, 0)** versus **(+.5, −1)**. The totals agree perfectly. These are allowed coherent networks, not a claim that both are realized by the same star sweep.

## What to measure

For the fixed unitary $U$, calibrate $u_i=|U_{i0}|^2$ from a central launch and $r_i=|U_{0i}|^2$ from a central launch through $U^\dagger$, same settings and shares. Both sums are $q$. A separate identical device or reproducible complex transfer matrix suffices. In an unrepeatable preparation the reverse calibration may be inaccessible. For the first half-turn the entry populations after reset give $4(1-q)r_i$ directly. This avoids division near $q=1$ when testing the second cycle.

For two consecutive half-turns the individual prediction, counting from zero, is

$$
 y_{1,i}=(3-4q)^2u_i-4(1-q)r_i .
$$

In the example the first device has $u=r=(.5,0)$ and the second has $u=(.5,0)$ and $r=(0,.5)$. The readings differ by a full $N$ in either port. This counterexample rules out universal inference from the whole forward intensity pattern, even at fixed total. The known waveform and hidden shares could give extra constraints in a narrower family.

## Two planes prove sufficiency for any common angles

Use [87M](sweepagain.md) with one central launch $a$ and set the overall phase of $U$ so $U_{00}=c=\sqrt{1-q}$. For $q>0$, write $s=\sqrt q$ and define the unit vectors

$$
 e=(U^\dagger a-ca)/s,\qquad f=(Ua-ca)/s .
$$

Both are perpendicular to the center. Their squared components are $r_i/q$ and $u_i/q$. Between the entry basis $(a,e)$ and turn basis $(a,f)$ the matrix of $U$ is

$$
 R=\begin{pmatrix} c&s\\s&-c\end{pmatrix},
$$

since $Ua=ca+sf$ and $Ue=sa-cf$. This is the two-dimensional singular subspace construction of [the conventional theory](twopatterns-protocol.md). No time-reversal assumption equates the two leaf vectors. Even real symmetric generators at different times can fail to commute.

Starting at $h_0=(1,0)^t$, put $D_j=\operatorname{diag}(1,\exp(i\delta_j))$. For a common leaf command $\delta_j$ throughout forward leg $j$,

$$
 k_j=D_j R D_j^\dagger h_j,\qquad h_{j+1}=R k_j,\qquad
 y_{j,i}=\frac{u_i |(k_j)_2|^2-r_i |(h_j)_2|^2}{q}.
$$

The index 2 denotes the second coordinate of either pair. The reverse step uses the same real matrix in reverse bases. This proves the formulas by induction. For $q=0$ all changes vanish. For $q=1$ the wave returns centrally every time. At a repeated half-turn the two squared factors are $\sin^2((2j+1)\theta)$ and $\sin^2(2j\theta)$ from [87N](twomirrors.md), giving the claimed second reading. The signed vectors always span at most two dimensions. For $0<q<1$ the second half-turn resolves the entire reverse profile if desired. Thus generically $m$ forward readings and $m-1$ additional independent intensities suffice. This reduces a full matrix calculation to two amplitudes and fixed profiles.

## Falsification and independent checks

Reject on the first port of the second half-turn for a residual above .042 with simultaneous absolute budgets .001 on $q,u_1,r_1,y_{1,1}$ including calibration, phase setting, loss and reverse fidelity. Clip only physical intensity inputs to $[0,1]$. The partial derivative bounds are 28, 9 and 4, plus 1 for the meter. One complete trial suffices under hard bounds. For probabilistic budgets split .05 across four inputs and all prespecified settings. Record failed calibrations or missing readings as inconclusive. The external work of reprogramming a phase between cycles is excluded and must be separated experimentally.

* Primary 70/30, $X=.10$, $T=5$ gives $u_1=.32193$, $r_1=.30714$. The fixed-fraction shortcut misses port 1 on the second cycle by .02064. This is below the conservative limit. At the held-out $T=32$ the corresponding miss is .06615 and reaches .70918 within 12 cycles. The tie and zero-phase controls can hide the difference.
* Across the six canonical settings the two profiles agree with direct integrated torques within $10^{-10}$. Time slicing at 8 then 16 steps per duration unit reduced the maximum discrepancy against torques from about $2.49\times10^{-5}$ to $1.56\times10^{-6}$.
* With prescribed changing common phases, 384 independent simulated unitary matrices gave maximum discrepancy below $2.1\times10^{-14}$. Deliberately leaving port 1 out of the phase command broke the reduction, with the illustrated table case missing by .914. No sampling inference is used for the proof.

Run **python3 -B LocalExchange/twopatterns.py**, [solver](sweepagain.py), seed 8715. Zero slice entries for synthetic matrices mean no slicing was required. The observable is signed analog action. Standard coherent evolution predicts the same result. The different patterns suggest a further test of whether a net exchange between ports persists after many repetitions.
