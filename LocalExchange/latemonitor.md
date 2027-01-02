# 92C · Close the shutter and keep the memory

[Index](README.md) · [Prior work and test design](latemonitor-protocol.md) · [Program](latemonitor.py) · [Data](latemonitor-data.csv) · [Sharp cases](latemonitor-attain.csv) · [Phase](latemonitor-curve.csv) · [Power](latemonitor-power.csv) · [Replay](README.md#replay)

**Close a shutter just before the last operation. Leave the receiver's memory alone.** An on/off monitor catches the diverted light. Vacuum enters the final operation in its place. The receiver still answers. A correct answer when the monitor is quiet matters because the apparatus may have other ways to learn the sign.

The useful geometric fact is that probabilities can be drawn as squared lengths. If the last path has occupation probability .01, its amplitude can be .1. Mixing that amplitude with a stored reference can change a guess by almost ten percentage points. An ordinary packet that is literally absent 99% of the time and reveals a fair sign perfectly otherwise can raise a blind guess by only half a percentage point. The latter reasoning fails for coherent waves.

![Probability of a correct answer with a stored phase reference and the failed attempt to detect an extra wire.](latemonitor.png)

## A bound using four joint frequencies

Select a previously declared early event $D$, for example no start by the eighth date, or use all trials. Only then randomize the shutter and the fair label. Use the same label-dependent processing with or without the last input. Do not reveal the shutter choice or the monitor outcome to the apparatus. The method allows arbitrary processing on the last modes and retained memory, even preexisting entanglement. A valid correct answer scores one. An invalid or absent answer scores zero.

| Rate | Event counted over the entire assigned arm |
|---|---|
| $M$ | $D$ on open trials |
| $P$ | $D$ and correct on open trials |
| $C$ | $D$ and monitor click on diverted trials |
| $F$ | $D$, no monitor click and correct on diverted trials |

The monitor has no response to vacuum and clicks with probability at least $\eta>0$ on the orthogonal subspace, in the operator sense. An upper limit on errors in these probabilities can cover departures from this idealization. Put $n=\min(M,C/\eta)$. Then
$$
 P\le U(M,n,F)=
 \begin{cases}
 M,& FM\ge (M-n)^2,\\
 \left(\sqrt F+\sqrt{n[1-F/(M-n)]}\right)^2,& FM<(M-n)^2 .
 \end{cases}
$$
The second case has positive denominator. This is sharp over the specified class at feasible rates. No parity or number measurement enters. The unrestricted final processing can include a side signal present in both arms. [92B](lastsign.md) obtained a different constraint by requiring a particular operation.

**Proof.** On branch $D$ purify the complete state. Include the fair label in a separate register. Split the vector into a last-input vacuum component of squared norm $M-t$ and an orthogonal component of squared norm $t$. Then $\eta t\le C\le t$. Let $E$ be the effect for a correct answer, controlled by the label, and $c$ its expectation in the normalized vacuum component. On diversion the no-click effect is block diagonal with eigenvalue one on vacuum. After replacing the input, the vacuum part contributes $(M-t)c$ to $F$. The contribution from undetected occupied inputs is nonnegative, so $c\le F/(M-t)$ when defined.

The open vector and its normalized vacuum projection are separated by angle $\theta=\arcsin\sqrt{t/M}$. Measurement cannot increase their statistical angle. For a binary effect this follows by Cauchy–Schwarz on its two square roots. Consequently
$$
 \arcsin\sqrt{P/M}\le\arcsin\sqrt c+\theta .
$$
This is the [known binary overlap inequality](latemonitor-protocol.md). The right side can only increase when $t$ is raised to $n$ and $c$ is raised to $\min(1,F/(M-n))$. Cap the angle at $\pi/2$ and expand. The degenerate cases $M=0$ or $n=M$ need only $P\le M$.

**Why no tighter universal bound follows from these rates.** Give the vacuum and occupied components orthogonal memory flags with a coherent superposition of squared weights $M-n,n$. Set the occupied efficiency to $C/n$ when $n>0$. Its missed component becomes vacuum with the second memory flag, orthogonal to both open directions. Set $c=\min(1,F/(M-n))$ when defined and use that extra flag for any remaining $F-(M-n)c$ up to $n-C$. In the two open directions project on $(\sqrt c,\sqrt{1-c})$ in the second case. In the first case accept the whole open vector and a fraction of its perpendicular direction chosen to realize $c$. This realizes the bound, including endpoints by continuity. These effects may use the label-dependent operation. They need not be realizable by a bare phase shift.

It is crucial to keep the memory. With all input vacuum, take the early memory to be a bit one and let the apparatus answer correctly just when it sees that bit. Replacing the memory by zero only in blank controls gives $P=1,C=F=0$ for $M=1$. The premises fail. A shutter leaking its state to the processor can do the same.

## What the checks did and did not establish

For a phase flip and a reference, the state $\sqrt{1-z}|1,0\rangle\pm\sqrt z|0,1\rangle$ gives $1/2+\sqrt{z(1-z)}$ probability of guessing correctly at a balanced mixer. At ideal efficiency and $z\le1/2$ this saturates the bound with $M=1,F=(1-z)/2$. With dephasing the same mixer gives half. An observer handed exact classical amplitudes can detect a sign at arbitrary nonzero amplitude. Such access does not follow from an on/off click.

Run **python3 -B LocalExchange/latemonitor.py** in the [pinned environment](README.md#replay), seed 92003. [320 random matrix tests](latemonitor-data.csv) propagate the memory after diversion directly, [270 extremal tests](latemonitor-attain.csv) check feasibility and equality within $10^{-8}$ and the [phase curve](latemonitor-curve.csv) compares three models.

**Failed sensitivity test.** The [registered design](latemonitor-protocol.md) uses 200000 trials per arm. Subtract $.001+\sqrt{\log(800)/400000}$ from measured $P$ and add that amount to $M,C,F$ separately, with missing entries adverse. Cap probabilities. Use the upper values in $U$ and reject only if the lower $P$ exceeds it. The function is increasing in $F,n$ by the angle form, and in $M$ by the expanded expression and continuity. The combined one-sided risk is at most .005. Verify coverage of the last input, shutter isolation, detector response, timing and stationarity. [All 15000 simulated repetitions](latemonitor-power.csv) with no lost logs missed a deliberately broken extra sign wire present only on 10% of open trials. The average lower success was .4746 and the average upper limit .4852. A wire present in both arms also passed, as allowed. Retain the theorem and retire this sensitivity choice. This limit quantifies the contribution of the last input. It does not derive an action unit.
