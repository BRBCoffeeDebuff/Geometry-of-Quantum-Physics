# 60U · What the six corners count

[Index](README.md) · [Prior work and test design](octahedron-protocol.md) · [Program](octahedron.py) · [Data](octahedron-data.csv) · [Checks](octahedron-tests.csv) · [Replay](README.md#replay)

The same six directions can answer two different questions. They point to the corners of an octahedron on the sphere of two-mode states. Reverse one sign when adding the three correlations and a high score demands a contribution from **exactly one photon on each side**. Preserve all signs and a score above the ordinary two-qubit ceiling demands some pulses with **at least three photons in one lab**.

![Maximum correlation sums at fixed photon totals in each lab, using both conventions](octahedron.png)

Read the first square at bottom left. With one photon per side a matched Bell pair can score three in the left panel. No other sector can exceed two there. In the right panel no state with at most two photons each can exceed one. Neither test tells which pulse carried which number.

## Two inequalities

Use the [60T](handed.md) apparatus, recording every pump. Define $S_\pm=T_{xx}\pm T_{yy}+T_{zz}$, and $P$ as the probability that both labs have activity, including local doubles. First take ideal counters. Write $F_{11}$ for the **unconditional** weight on the Bell vector $(|10;10\rangle+|01;01\rangle)/\sqrt2$ in the one-each sector, and $p_{11}$ for that sector's probability. Let $h$ be the probability of nonvacuum on both sides with at least three photons on either side. Then

$$
F_{11}\ge S_--2P,\qquad h\ge 2(S_+-P).
$$

Use zero when the right hand side is negative. For example $S_-=0.26$ and $P=0.10$ guarantee a Bell projection of at least 0.06 per trial. In fact $2F_{11}-p_{11}\ge S_--2P$, so a positive score certifies entanglement even within that sector. The two excesses are computed from unconditional averages, not from ratios on successful detections.

## Geometric proof

Write $P_{i\pm}=(I\pm\sigma_i)/2$ for the six single-photon directions. For $n\ge1$ photons the two-output difference satisfies
$|D_i^{(n)}|=(D_i^{(n)})^2=P_{i+}^{\otimes n}+P_{i-}^{\otimes n}$.
The six directions satisfy the [known third-moment identity](octahedron-protocol.md)

$$
\sum_{i,\pm}P_{i\pm}^{\otimes3}=\tfrac32\Pi_{\mathrm{sym},3}.
$$

To see it, expand the powers. Odd Pauli products cancel. Each pair of slots contributes $\sum_i\sigma_i\otimes\sigma_i=2\,\mathrm{Swap}-I$, equal to identity on symmetric vectors. The total on the symmetric subspace is $(3+3)/4$ and each term vanishes on its orthogonal complement.

For $n\ge3$ drop the last $n-3$ factors of each projector by upper-bounding them by identity. Hence $\sum_i|D_i^{(n)}|\le(3/2)I$. Any partner observables $B_i$ of norm at most one satisfy

$$
-\tfrac32 I\le\sum_i D_i^{(n)}\otimes B_i\le\tfrac32 I .
$$

This covers arbitrarily many photons on the other side and either sign. Even orthogonal recombinations on the other side are contractions by the three-axis ball in 60T. It recovers the [known one-qubit ceiling](octahedron-protocol.md) by a short moment calculation.

For $n=1,2$, $D_i^{(n)}=2J_i/n$ for spin $n/2$ in units of $\hbar$. For the preserved orientation $4\mathbf J_A\cdot\mathbf J_B/(nm)$ has maximum one. Reversing the middle sign is equivalent to negating the dot product and rotating B by $\pi$ about $y$. From $2\mathbf J_A\cdot\mathbf J_B=J_{\rm tot}^2-J_A^2-J_B^2$ its new maximum is $1+2/\max(n,m)$. Vacuum scores zero. In the one-each sector the reversed operator is exactly $4|\Phi^+\rangle\langle\Phi^+|-I$.

Average these sector bounds. We obtain $S_+\le P+h/2$ and

$$
S_--2P\le 4F_{11}-3p_{11}\le 2F_{11}-p_{11}\le F_{11}.
$$

All quoted broad ceilings are sharp. The matched Bell state scores three. Minimum total spin with an appropriate B rotation in sector $(2,1)$ scores two. The three-plus-one state in 60T scores 1.5 with preserved orientation. Mixing with a matched single-axis product scoring one attains the second lower bound continuously. Mixing Bell and score-two sectors gives equality in the first. Vacuum dilutes all these examples linearly.

## What loss changes

The proof applies to the state after common local attenuation, before dark events. Matched independent dark events only weaken positive scores. A detected one-each event by itself need not come from one emitted pair. With two photons and one photon emitted, a single loss can leave exactly one on each side.

There is nevertheless a stronger result for **mode-independent binomial attenuation** of efficiencies $a,b$. For any original sector with two or more photons on one side, condition on exactly one surviving photon per side. The surviving density is the reduced state of one slot on each side, since the loss is blind to the mode. It has a symmetric extension to a second slot on the originally larger side. Its reversed score equals that of the average over those two slots paired with the other photon. That average is precisely the $(2,1)$ operator above, hence at most two. Other surviving sectors also score at most twice their activity. Consequently

$$
S_--2P\le ab(4F_{11}^{\rm in}-3p_{11}^{\rm in})\le ab F_{11}^{\rm in}.
$$

This uses the input at the calibrated attenuation plane. Unknown filtering or extra modes invalidate that inference. Passive loss cannot create high occupations, so the lower bound on $h$ also applies before loss. Never divide by a fitted efficiency without propagating its error.

## Checks and falsification

[Independent checks](octahedron-tests.csv) construct coherent boson projectors directly and use explicit loss matrices. They test sectors through $(8,8)$, additional sectors up to $(49,1)$, random rotations with seed 6186, and verify that sector $(2,1)$ can still touch the score-two ceiling after loss. Tolerance $10^{-9}$. The image shows the actual extrema for the indicated signs. The proof supplies the infinite tail.

For two possible experiments use 300,000 independent pumps per preparation. Use the [60T axis calibration](handed.md), randomly interleave the three axes, and average $3s_iD_i^AD_i^B-c\,1_{\rm both\ active}$ with $c=2$ for the Bell test or $c=1$ for high occupation. A 15% matched Bell component plus vacuum at 80% efficiencies predicts 0.096 for the first test. A 20% three-plus-one component of the specified phase plus vacuum with ideal counters predicts 0.10 for the second. Reject the respective zero-contribution null above 0.035 with total upward bias at most 0.01, including missing gates. Both score ranges have length six. The family error is at most $2\exp[-2(300000)(0.025)^2/36]<0.000061$ conditional on calibration. Mode-dependent drift and saturation across gates need independent controls.

Here the octahedron replaces an unlimited list of photon sectors by the first three tensor powers. The counting law and the meaning of a photon entered at the start. The argument cannot establish the elementary size of an action deposit.
