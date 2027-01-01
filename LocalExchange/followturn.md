# 75A · When a distant drive can choose the hidden switch

[Index](README.md) · [Prior work and test design](followturn-protocol.md) · [Program](followturn.py) · [Data](followturn-data.csv) · [Meter](followturn-meter.csv) · [Extra traffic](followturn-extra.csv) · [Meshes](followturn-grid.csv) · [Pairs](followturn-pairs.csv) · [Trials](followturn-trials.csv) · [Replay](README.md#replay)

Picture two lamps whose hidden arm labels start equal. Alice turns her switch through a half-turn. Bob can turn with her or wait until she finishes. When he keeps pace, unequal labels have **zero probability the entire time**. If labels can only move one at a time, neither can move. When Bob waits, halfway through the experiment the labels have to be opposite. Only Alice has moved.

Both programs return exactly the same pair of waves. A local notebook faithfully recording even just the parity of Alice's unobserved changes would carry a bit chosen at Bob's laboratory. Ordinary quantum instruments cannot do this. In fact a real two-gate parity meter here always says “changed”. It briefly alters the pair even when the final state is fully restored.

![Two schedules and the disagreement between a passive record and an interacting meter](followturn.png)

The white circles are simulations. The left panel needs both laboratories' readings on launches ended at different times. In the right panel the blue curve describes the unobserved path under an additional motion law. Nobody measures that curve locally in this calculation.

## What follows from support alone

Use the product basis of the two arms. The input is $\Phi=(|00\rangle+|11\rangle)/\sqrt2$. Write time as local angular speed times elapsed time. The Hamiltonian divided by $\hbar$ is $(\dot\alpha Y_A+\dot\beta Y_B)/2$ in physical time, with $Y$ the Pauli matrix. Alice turns at unit speed in these coordinates to $\pi$ and rests until $2\pi$. Bob keeps pace to $s$, waits to time $\pi$, then finishes at unit speed and rests. For $d=\alpha-\beta$ the amplitudes in binary order are

$$
2^{-1/2}(\cos(d/2),-\sin(d/2),\sin(d/2),\cos(d/2)).
$$

They have norm one. Each reduced state is $I/2$ and the unequal-arm probability is $\sin^2(d/2)$. The same identity follows from real rotations $R(\alpha)R(\beta)^T=R(d)$. Each slot starts and ends at $\Phi$.

Suppose there are actual right-continuous arm paths with finitely many changes on compact intervals. Impose the squared amplitudes as their instantaneous joint probabilities, forbid simultaneous changes and freeze an arm while its drive is off. Take no jumps at prescribed gate boundaries, as in the continuous-rate process below.

* For $s=\pi$ equality holds on a countable dense set almost surely and hence throughout, including the endpoint by its own distribution. A single change would break equality. For $s=0$ Bob holds his starting arm during the first leg, so Alice must have flipped an odd number of times when she stops. She then stays there.
* More generally equality holds until $s$. Bob is then fixed until Alice stops. **Alice's odd parity has probability $p_s=\cos^2(s/2)$**. This requires neither independence across slots nor a choice of rates. The two extreme schedules can prescribe any entire binary parity word, one entry per slot.
* As a consequence, a local passive payment that vanishes on a motionless path and is strictly positive on every odd path would also signal. This applies to a store gaining one fixed positive action per actual crossing with no other contributions. A background independent of the path and schedule cannot hide it exactly. The positive Laplace transform of any finite nonnegative background cancels from the equality of the two payment laws. Active absorption changes the premise.

A synchronized simultaneous flip of the two labels at a random time during matched rotation preserves all populations and destroys the inference of rest. It changes the allowed edges. Choosing the eigenbasis of $Y$ as the actual arms makes both drives diagonal. The basis is physical input to this path theory. There is no claim of a basis-independent particle route.

## How much of the time history could leak?

Use the established minimal Markov law along each active edge, with rate from $i$ to $j$ equal to the positive part of $2\,\mathrm{Im}(\bar\psi_j H_{ji}\psi_i)/\hbar$ divided by $|\psi_i|^2$ on occupied states. There is no flux out of a supported arm during matched rotation. While Bob waits the only flow is from equality to inequality. Per radian Alice's hazard is $\tan((t-s)/2)$ while still equal. Her switch time $V$ has law

$$
K_s(dt)=\tfrac12\sin(t-s)\,{\bf1}_{s<t<\pi}\,dt,\qquad
K_s(\{\varnothing\})=\sin^2(s/2).
$$

The atom means no change. On the catch-up leg only Bob can move. Given unequal arms, survival of inequality through angle $w$ is $\sin^2((\pi-s-w)/2)/\sin^2((\pi-s)/2)$, with hazard $\cot((\pi-s-w)/2)$ where defined. There is no need to divide by a zero population. Conditional on the past the switch law in each new slot is the same for either starting sign. For a fixed schedule the times therefore have product law, independent of the first fair sign.

Consider any fixed probabilistic reader of the local path, with the local drive, private randomization and arbitrary memory. It receives no other data about Bob or the joint state. For a report event let $q$ be its conditional probability averaged over the fair initial sign. For one slot the unconditional probability is

$$
h(s)=q(\varnothing)+\tfrac12\int_s^\pi \sin(t-s)[q(t)-q(\varnothing)]\,dt .
$$

**If the report law is independent of every schedule, the report carries no information about these times, including absence.** Indeed $h(\pi)=q(\varnothing)$ and $2(h''+h)=q(s)+q(\varnothing)$ almost everywhere by weak differentiation. A constant $h$ forces $q$ to be the same constant, with the atom included. This also proves injectivity for bounded signed responses.

For several slots subtract the constant. Integrate out all but the first time for each choice of the remaining controls. Injectivity makes the result zero almost everywhere in that first time. Use a countable dense set of the remaining settings and continuity in total variation of $K_s$ to take one common full-measure set. Repeat on each section. The result holds almost everywhere for the product of Lebesgue measure plus the atoms, hence for every control. This covers each event of a joint transcript. A finite scan alone cannot enforce the continuum conclusion.

There is a qualification about the **sign**. One final arm itself has a fair law. If a subsequent ideal measurement reads that actual final sign, apply the argument to the joint event of the report and each sign. At fixed times the final sign selects one of two equally likely initial signs by the parity of preceding changes. The report can then depend only on that final sign in conditional law. If instead the report is already committed and a further freely chosen slot precedes the sign reading, its two extreme programs keep or reverse that sign. Causality and joint independence from the choice require the two conditional laws to agree. Under this additional readout assumption even the sign dependence disappears. This argument would fail if the later intervention discarded the actual sign or changed the earlier record.

## Attempts to defeat the conclusion

* Use the [two-sample reader](newturn.md) on whether a change happened in each of two slots. Report the first when different and toss a coin otherwise. Its probability of one is $1/2+(p_s-p_t)/2$. Equal settings completely hide the problem. Opposite endpoint settings give zero or one. The fixed-law guarantee of [74Z](fairmemory.md) does not extend to arbitrary pulse choices.
* Add exchange traffic during the wait. Give each parity an extra rate $\gamma$ times the opposite parity mass. Opposite flows cancel in the continuity equation. At $s=\pi/2,\gamma=2$ the probability of **any** change rises from .50 to .71746 while odd parity stays .50. The timing proof requires its specified dynamics.
* For $n$ equal time bins plus absence, use stop angles $k\pi/n$. Subtract the absence column's contribution using the last row. The time matrix is triangular with diagonal $\sin^2(\pi/(2n))$. At 32 bins the original matrix has condition number about 119,000. With twice as many response bins the code constructs a reader invisible at every tested setting. For four tested intervals a held-out angle sees a .014 difference from a fair answer.
* A real meter starts in zero and toggles conditional on Alice's arm being one immediately before and after her turn of angle $\theta$. Splitting $R(\theta)=\cos(\theta/2)I-i\sin(\theta/2)Y$ into arm-preserving and reversing terms gives orthogonal pointer flags. The flag probability is $\sin^2(\theta/2)$ at every $s$. Tracing the pointer before gate two leaves fidelity $1/2$ against the freely evolved pair. After gate two it gives $\cos^4(\theta/2)+\sin^4(\theta/2)$, including after Bob completes his turn. A full turn restores fidelity one with a certain flag. At $\theta=\pi/2$ the final fidelity is only $1/2$. This is the mechanism in the two-gate comparison cited in the protocol.

The short standard prediction for **any** local instrument, including timestamps, losses and internal memory, follows by commuting the remote operations through it and tracing over Bob's trace-preserving channel. Alice sees the same initial marginal and the same interventions. Passive access to the unmeasured history is an extra postulate. A shared classical random label allowed to flip in synchrony also evades the support argument.

## Check and falsification target

Run the linked program in the replay environment. It compares matrix exponentials, piecewise adaptive DOP853 evolution (absolute $10^{-13}$, relative $10^{-12}$), integrated hazard sampling and an explicit eight-dimensional meter. Seed 75001, 120,000 launches per schedule, largest single-cell frequency error .003281 or less across five schedules and 33 times. The times on one path are dependent. The extra traffic calculation separately integrates the probability and expected counts. The timing matrices use direct quadrature.

For a putative passive change flag take 1,024 independent launches per extreme setting. Include every launch, code a missing flag as zero and also retain times and missingness. Independently bound misreporting by .05 per setting and all additional calibration shifts by .01 each. Check with fixed arms, programmed flips, timing and isolation controls. The sole registered rejection is a wait-minus-follow difference below $.90-.02-\sqrt{\log(1000)/1024}=.79787$ approximately. The one-sided error is bounded by .001 under those assumptions. At the adverse faithful boundary there were zero rejections in 20,000 synthetic experiments. A two-gate pointer with 95% flag survival and no false positives rejected in all 20,000. A setting-independent false flag probability also leaves zero contrast. This does not certify nondisturbance, which is exactly what the two-gate counterexample challenges. Check any apparent remote dependence first for leakage, selection, timing drift and model error.

**Decision.** A sign and a switch time add hidden coordinates and a jump law to a two-angle calculation, with no new verified prediction. Motion by itself gives no passive local action record. Test how much of the contrast survives when each physical change has to exchange an excitation with a finite drive.
