# 69A · A fresh outlet and four protected interior pulses

[Index](README.md) · [Prior work and test design](outlet-protocol.md) · [Program](outlet.py) · [Data](outlet-data.csv) · [Errors](outlet-checks.csv) · [Guards](outlet-guards.csv) · [Markers](outlet-marks.csv) · [Trials](outlet-trials.csv) · [Replay](README.md#replay)

**The fixed interaction can have another outlet.** Allow the device to send out an unseen system every time it produces a visible pulse. If the carried memory has settled into a stationary state and every XZX product is positive, the hidden two-dimensional part from [68Z](onecorrelation.md) is still forced. All the extra output can come from a separate part of the device. It cannot carry information about the visible train in the stationary state.

There is also a test that needs **no model of the source**. Take eight coherent binary emissions. Choose one of the six neighboring triples at random, recombine the two outside pulses (X), read the middle route (Z) and multiply the signs. If negative products have probability at most .0015, an observer given any separate private record can guess the four middle routes, all together, with probability at most **15.74%**. Random guessing gives 6.25%. Keep the two buffer pulses on each end away from the observer. This statement assumes the specified binary systems and trusted measurements.

![A fresh path marker causes negative triples in a two-level example. The interval bound also applies to sources without a known memory model](outlet.png)

These are different conclusions. The exact statement identifies part of a particular generator. The finite bound tests the accessible state jointly with outside information. It does not certify the dimension, construction or stationarity of a real device.

## Why a fresh outlet cannot help the active part

Let $V:M\to Q\otimes M\otimes E$ be the same isometry at each use, Q the emitted qubit, M the only memory carried forward and E an unrestricted fresh private output. Include a purification of any fresh independent input in E. Let $\rho$ be stationary on M when both outputs are ignored. Restrict M to its support. This is legitimate since the mean power leaving that support is zero and all contributions are nonnegative.

For Hermitian B on Q and C on M put
$$
 F_B(C)=V^\dagger(B\otimes C\otimes I_E)V.
$$
Set $S=F_X(I)$, $R=F_Z(S)$ and $D=F_X(R)$. These are self-adjoint contractions. The conventional prediction for the triple is $\operatorname{tr}(\rho D)$. If it equals one then $D=I$ on the support. To see what else must be exact, use the compression inequality
$$
 F_B(C)^2\le F_I(C^2),\qquad B^2=I .
$$
The difference is the square of the rejected part $(I-VV^\dagger)(B\otimes C\otimes I)V$. Taking stationary expectations gives
$$
 1=\operatorname{tr}\rho D^2\le\operatorname{tr}\rho R^2
 \le\operatorname{tr}\rho S^2\le1 .
$$
Consequently $R^2=S^2=I$ and all rejected parts vanish on the support. This is the [multiplicative domain equality](outlet-protocol.md) in elementary form. Suppressing the private identities,
$$
 (X\otimes I)V=VS,\quad (Z\otimes S)V=VR,\quad (X\otimes R)V=V .
$$
The first two left actions anticommute, hence $RS=-SR$. Choose paired bases as in [68Z](onecorrelation.md) with $S=Z\otimes I$, $R=X\otimes I$ on the memory.

Write $V_i$ for the part of V emitting label i. The identities give $V_1=V_0 S$, $R V_0=V_1$, $S V_0=V_0 R$, with output R and S acting only on M. Thus $(H\otimes I)V_0$ intertwines both X and Z without exchanging them. Its off-diagonal blocks vanish and its two diagonal blocks coincide. Normalization gives
$$
 V_0=H\otimes W/\sqrt2,\qquad
 V_1=HZ\otimes W/\sqrt2,\qquad W^\dagger W=I .
$$
W now maps the residual memory to itself **and** E. It can have arbitrarily complicated dynamics. Two uses when the emitted systems are ignored depolarize the active component by [68Z](onecorrelation.md). Stationarity therefore puts the active part in $I/2$ independently of the residual part. The visible train factors from all the fresh private emissions, including the residual final memory. The final **active** memory can be correlated with the edge. An external purification of the initial active cell may also hold information about the edge.

**Why restrict to the stationary support?** Add a third input direction to the ideal pair. On that direction emit exactly what the first active basis state would emit but attach an orthogonal private flag. All three inputs enter the two-dimensional active output. Even a faithful three-dimensional initial state passes the first XZX test. There is no two-dimensional factor of the whole three-dimensional input. The flag writes once and the transient direction is never occupied again. The code verifies the isometry and perfect triple.

## A local test that works for an arbitrary source

Consider an arbitrary state of $L=m+4$ visible qubits and an external system E. There is no independence assumption within a train. E can include all inaccessible systems outside that train. Write $G_i=X_iZ_{i+1}X_{i+2}$, $i=1,\ldots,L-2$. Let $\epsilon$ be the mean probability of a negative result when i is drawn uniformly and independently. Let B denote the middle m qubits. The comparison is with the state of B and E **before** analyzing the pulses.

There exists an outside state $\tau_E$ such that, for $T(\alpha,\beta)=\|\alpha-\beta\|_1/2$,
$$
 T(\rho_{BE},\omega_m\otimes\tau_E)
 \le\min\{1,\sqrt{(m+2)\epsilon}\}.
$$
Here $\omega_m$ is the ideal stationary train from [68Z](onecorrelation.md), with $\omega_1=I/2$. To replace $\tau_E$ by the actual $\rho_E$, one can add $(m+2)\epsilon$ to the bound. This refinement is unnecessary for predicting a guess.

1. The sign operators commute. Their joint positive projector P has probability at least $1-(m+2)\epsilon$ by a union bound. When this is positive, project a purification and normalize. The squared overlap is the success probability. The trace distance to the original purification is at most the square root of the failure probability. Tracing out systems cannot increase it. After tracing the whole visible chain the original outside state is a mixture of the successful and failed outside states with those same weights. This proves the stated correction.
2. To understand every state within P, apply H to all visible sites, then a controlled sign on every neighboring pair. The sign gate multiplies $|11\rangle$ by minus one. It changes an interior X into ZXZ. In the transformed basis each interior site is therefore fixed in $|+\rangle$. The two endpoints may still have arbitrary joint information with E.
3. Undoing the transformation cannot bring that endpoint information farther than one site. The sign gates commute and can be ordered with the two gates touching the endpoints last. Those last gates act entirely on the four buffer sites and disappear on tracing them out. What remains on B is the interior of an ideal cluster train, independent of E. The neighboring discarded plus states dephase the ends of B. The final H rotations return to the stated XZX convention. With only one buffer site at an end this can fail. Choosing that outermost bit to be 0 or 1 in the transformed basis can make the nearer retained states perfectly distinguishable. The [control](outlet-guards.csv) gives distances one and zero for one and two buffer sites.

The computational route word on $\omega_m$ is uniform. For $m\ge3$ every nonidentity product of its internal stabilizers has an X at the leftmost covered site, so it contributes zero to the route diagonal. For smaller m use the uniform state. A reader of E alone thus gets the whole word with probability at most
$$
 2^{-m}+\sqrt{(m+2)\epsilon},
$$
capped at one, by applying the same guessing measurement to the two states. For four interior bits and $\epsilon=.0015$ the right side is .1573684.

## Experimental and numerical checks

One proposed test uses 18,000 independent identically prepared eight-emission blocks. Choose one of six triples independently after preparation. Count a missing product as negative. At eight or fewer negatives certify the bound on the underlying source with one-sided false certification below .000066, assuming absolute score bias at most .0001. This follows from $\Pr[\operatorname{Bin}(18000,.0014)\le8]$. With perfect signs and adverse .0001 error the chance of missing certification is below .000110. The required efficiency makes this a stringent test. Check phase conventions, mode counts, erasure, stray signals and independence of the choices from the apparatus. A failure is inconclusive. The count does not reveal a private record directly.

As a control let each emitted route write a private vector $(\cos t,\pm\sin t)$. The two outer X readings each lose a factor $\cos(2t)$, so the negative probability is $(1-\cos^2(2t))/2$. This is a particular independent marker model. It is not used in the interval bound.

The code reconstructs the active pair using the three compressions in 100 examples with arbitrary private isometries on the residual factor. It compares to direct emission and an independent five-site cluster calculation. Maximum error below $5\times10^{-15}$. A separate eight-site simulation constructs arbitrary correlated boundaries with a three-dimensional outside record and tests 240 perturbed states including coherent errors. Algebra $10^{-9}$ with $10^{-7}$ allowance after taking a square root at zero. Seed 69001, 30,000 simulated batches per case, five standard errors on mean frequencies. These results concern coherent systems and information already carried outside. They leave the source of a fixed detector payment open.
