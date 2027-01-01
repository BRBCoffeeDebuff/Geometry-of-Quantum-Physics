# 74Y · A fair answer can know when the marker moved

[Index](README.md) · [Prior work and test design](newturn-protocol.md) · [Program](newturn.py) · [Data](newturn-data.csv) · [Several windows](newturn-windows.csv) · [Controls](newturn-controls.csv) · [Trials](newturn-trials.csv) · [Replay](README.md#replay)

**The timing obstruction fails when the marker can change its mind on each turn.** Watch the first quarter of a turn. Did the hidden marker switch arms at least once? Wait a full revolution and ask the same question again. If the answers differ, report the first one. If they agree, toss a fair coin instead.

With a fresh crossing on each passage this guess is **72.54% correct**, averaged over a uniformly chosen remote angle. At every single remote angle the reader says yes exactly half the time. A reader that sees only the same phase repeated forever gets no useful timing information under that constraint, as [74X](quietphase.md) showed. This is a counterexample to extending that result to all minimum-motion paths.

![The reader's answer stays fair while its hidden inputs vary. More independent observations improve guessing accuracy even under a constant answer rate.](newturn.png)

It is essential to distinguish **the guess** from **the evidence that the guess was correct**. A programmable emulator can keep a separate audit register. A quantum experiment only sees the public record. Even a later measurement of the entangled pair can give exactly the same data as an unused random coin.

## Change the motion, keep every snapshot

Use the maximally entangled source, angle units and operators of [74W](hiddenorbit.md#model-and-units). Write $B=\pm1$ for the fair remote outcome, $b\in[0,\pi)$ for its freely chosen setting. For the local side $A(t)=\pm1$ require
$$
 \Pr(A(t)=s,B=r\mid b)=\tfrac14[1+sr\cos(t-b)].
$$
One conventional prediction is half the trace of the product of the corresponding projectors after transposing the second. At most one undisturbed local time is measured per run.

At every angle $b+j\pi$ the conditional sign is fixed at $(-1)^jB$. Between these successive extrema any history must change at least once. Choose exactly one change at
$$
 t_j=b+j\pi+V_j,\quad \Pr(V_j\le v)=(1-\cos v)/2,\quad 0\le v\le\pi.
$$
The resulting conditional mean at offset $v$ is $(-1)^jB\cos v$. Thus every snapshot is right, whatever the dependence between offsets, provided they have this distribution given $B$. The conditional jump hazard for the fresh construction before crossing is $\tan(v/2)$ per radian. Its divergent integrated hazard at the endpoint guarantees the change, and the crossing time has no endpoint atom. This is a hidden process indexed by the remote setting. Only the readout rule below is independent of the setting. No Bell-local mechanism has been constructed.

* In the repeating process all $V_j$ are the same draw.
* In the fresh process they are independent. Both achieve the same minimum of one change per interval.
* For a control pick the repeating law on a fraction $\rho$ of complete histories and the fresh law otherwise. This preserves the same single-time results.

## Count windows that a local clock can actually define

Let $Y_k$ be one if any switch falls in $[2k\pi,2k\pi+\pi/2)$, zero otherwise. No alignment to the remote angle is required. In a repeating path $Y_0$ is precisely the old early-phase bit. In a fresh path there can be two changes inside a window, or none in an entire local half turn. Count two changes as yes. The question concerns the **first crossing after the fixed start**.

For $0\le b\le\pi/2$ the window straddles an extremum. The two relevant changes land inside with probabilities $u=(1-\cos b)/2$ and $v=(1-\sin b)/2$. Under repetition those events are disjoint, under renewal they are independent. For $b\ge\pi/2$ a single interval covers the window. The fresh probability is
$$
 p_b=\begin{cases}
 u+v-uv & 0\le b\le\pi/2,\\
 (\sin b-\cos b)/2 & \pi/2\le b<\pi .
 \end{cases}
$$
The windows are independent at fixed $b$ under the fresh law since their sets of interval indices do not overlap. Averaging gives $\bar p=3/8+3/(8\pi)=.4943662\ldots$. The best uninformed constant guess scores 50.56%.

For the two-window reader,
$$
 \Pr(G=1\mid b)=\tfrac12+\tfrac12 E[Y_0-Y_1\mid b]=\tfrac12,
 \qquad
 \Pr(G=Y_0\mid b)=\tfrac12+\tfrac12\Pr(Y_0\ne Y_1\mid b).
$$
The first equality needs only matching marginals. The second expression is $1/2+(1-\rho)p_b(1-p_b)$ for the mixture. Its fresh angular average is .7253778123. The perpendicular setting can use a constant fair arm independent of $B$. It then has no switches, and the answer is still fair. It is excluded from the **uniform in-plane score**, never discarded from the controls.

Release only $G$ at a fixed time. A delay revealing use of the coin or an exposed tie flag would reveal a rate $p_b^2+(1-p_b)^2$ on fresh paths, ranging for example from .500 at zero to .60447 at $\pi/4$. Keep two guesses from disjoint pairs of windows and their joint law is exactly two independent coins, even under the mixture. At any one final angle $t\ge4\pi$ the first guess is independent of the joint $(A(t),B)$ given the setting. In the fresh case the later interval uses a new draw, and $Y_k$ does not use $B$. In the repeating case the guess is a coin. This remains true on mixing. A conventional independent coin and a standard delayed measurement therefore reproduce this entire selected record.

The measured arm difference between sequential sharp measurements at $0$ and $\pi/2$ has probability $1/2$ at every $b$. Even the **hidden endpoint difference** fails to define the target when two switches occur. At $b=\pi/4$ the hidden difference probability is .25 and the any-switch probability is .27145. The [controls](newturn-controls.csv) keep these operations separate.

## Best use of several windows

Restrict the device to $m$ such binary windows of a fresh path. Require its output to have a common yes rate $c$ for every angle. Take $J=\sum Y_k$. Then the exact best accuracy for predicting $Y_0$ is
$$
 \boxed{1-\min_{0\le c\le1} E|J/m-c|.}
$$
The expectation includes the prior on $b$. Choose any median of $J/m$. This follows from [standard statistical principles](newturn-protocol.md).

Indeed, $J$ is binomial at fixed $b$. Conditional on $J=j$ all binary words are equally likely. Let $r_j$ be the conditional report rate. Then the binomial polynomial with coefficients $r_j-c$ vanishes for an interval of probabilities $p_b$. Dividing by $(1-p_b)^m$ yields an ordinary polynomial in the odds, so every coefficient vanishes. Thus the report must have rate $c$ in each count class. The target has rate $j/m$ in that class. The two can agree with probability at most $1-|j/m-c|$. Achieve it by placing the yes answers first among words with $Y_0=1$, randomizing as necessary within that group or the remainder. This also handles $j=0,m$.

| Number of windows | 1 | 2 | 4 | 8 | 64 | Limit |
|---|---:|---:|---:|---:|---:|---:|
| Best accuracy in percent | 50.56 | 72.54 | 77.65 | 81.31 | 85.25 | 85.77 |

The approximation $J/m\to p_b$ in mean absolute error is uniform to $1/(2\sqrt m)$ by the binomial variance. Half of the angles have $p_b\le1/2$ and half have $p_b\ge1/2$. Integrating at median $1/2$ gives $1-E|p_b-1/2|=11/8-13/(8\pi)$. This limiting upper bound even applies to readers given the whole history. At each setting their target and answer must still have rates $p_b,c$.

## Checks and decision

Run `python3 -B LocalExchange/newturn.py` with seed 74025 in a disposable copy. Exponential hazard thresholds drive the switches. A separate matrix calculation checks single-time probabilities. At 120,000 histories per case all registered rate differences from theory were below .007, including held-out angles. The [window table](newturn-windows.csv) compares two angular meshes, direct optimizations over all binary words through six windows and independent history samples. An initial optimization used the prevalence of yes as the baseline for an always-no prediction, giving .49437 instead of .50563 at one window. Correcting that objective restored agreement. The Purdue notes were available as a search excerpt only.

For the single prospective **emulator** check, calibrate clock alignment, independent settings, time steps and counting of multiple changes using a separate recorder. Capture all launches including missing flags, assigning those random guesses. Require absolute accuracy bias at most .005 including audit errors. Compare the specified two-window reader under repeated versus refreshed phases. With 2,048 independent random-angle launches reject the repeating model for accuracy above $.505+\sqrt{\log(1000)/(2\cdot2048)}=.54607\ldots$. In 20,000 synthetic experiments with adverse biases, four repeating and all fresh and half-fresh batches crossed the cut. This is one one-sided .001 test. An audit register with privileged access would itself change the record available in a real laboratory.

**Decision.** Repetition was doing essential work in the timing obstruction. Independent changes restore information about timing while hiding it from the external distribution of the guess. This adds a memory and hidden randomness without improving any verified prediction over a coin and a quantum measurement. Next require a full stream of reports with no look ahead and check whether it can still hide the setting.
