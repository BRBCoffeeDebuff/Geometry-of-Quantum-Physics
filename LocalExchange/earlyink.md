# 85M · What an early answer costs later

[Index](README.md) · [Prior work and test design](earlyink-protocol.md) · [Program](earlyink.py) · [Data](earlyink-data.csv) · [Checks](earlyink-checks.csv) · [Endpoints](earlyink-endpoints.csv) · [Replay](README.md#replay)

A receiver halfway through a pulse can already say something about whether light was sent. Suppose it gives its **best possible early alarm**. It may keep the entire remaining wave in perfect storage. How much can it learn later from that very pulse?

For the [sixteen-port example](oneplace.md) at 60% transmission and mean background .25, the early contrast is .192. Keeping that answer lowers the best late light-versus-blank contrast from **.384 to .30829**. The best late contrast between opposite phase patterns falls from **.400 to .10956**. These are differences in alarm probabilities. The two late objectives are optimized separately.

![A family of possible weak probes, with sharp endpoints and a conservative upper bound near the best early alarm](earlyink.png)

The solid thermal curves show one family of receivers, not a claim of optimality in the interior. The endpoints are optimal for the specified early performance. The dotted blue lines are upper bounds. In vacuum an early count need never hurt the final light-versus-blank answer. It can still erase every trace of the relative phase.

## One joint measurement

Combine the first half of the paths into normalized mode $A$ and the second half into mode $B$. The two wave patterns are $(A+B)/\sqrt2$ and $(A-B)/\sqrt2$. Unused orthogonal modes are identical independent thermal states in all preparations, so can be averaged into the effects. At the first deadline only $A$ is available. The receiver emits a binary classical alarm which remains accessible. It may retain any additional record or quantum memory. At the second deadline $B$ is available too. Pull back the joint distribution to effects on $A,B$. The early yes effect must be $E\otimes I$ for $0\le E\le I$. This is the same receiver for all inputs, including vacuum. The [compatibility principle](earlyink-protocol.md) is established prior work.

Let $0<\mu<1$ and $0<\eta<1$. The best early contrast between wave and blank is $d=\eta/[2(1+\mu)^2]$. Both waves have identical early statistics. The difference in early probabilities at occupation $j$ is
$\eta p_j(j-\mu)/[2\mu(1+\mu)]$ with $p_j=\mu^j/(1+\mu)^{j+1}$. Only the vacuum has negative difference. All eigenvalues are nonzero. Hence the unique maximizing effect is $P=I-|0\rangle\langle0|$. Positivity of $E$ and $I-E$ forces off-diagonals to vanish once their diagonals are fixed at zero or one.

For any late yes effect $F$, write $F=F_1+F_0$ by early answer. At this optimum $0\le F_1\le P\otimes I$ and $0\le F_0\le(I-P)\otimes I$. Each must be supported on the corresponding subspace. For a late state difference $\Delta$, the exact best contrast is therefore

$$
 \tfrac12\|P\Delta P+(I-P)\Delta(I-P)\|_1
$$

with identities on $B$ understood. It is attained by measuring just whether $A$ is empty, preserving the state in each answer subspace, then performing the positive-eigenspace test in that subspace. The early report eliminates only the coherence between empty and occupied. A fully resolving early counter can destroy more.

## Calculation and robustness

At fixed total occupation $m$ use basis $|j,m-j\rangle$, $0\le j\le m$. Let $X$ be symmetric tridiagonal with zero diagonal and entries $\sqrt{(j+1)(m-j)}$ between $j$ and $j+1$. By the [returned one-photon operator](oneplace.md) the two differences in this block are

$$
 \Delta_{\rm light}=w_m[(m/2-\mu)I+X/2],\qquad
 \Delta_{\rm phase}=w_m X,\qquad
 w_m=\frac{\eta}{\mu(1+\mu)^3}\left(\frac{\mu}{1+\mu}\right)^m .
$$

For the best early alarm delete the entries between $j=0$ and $1$ in every block, then sum positive eigenvalues. In contrast, deleting every off-diagonal gives zero phase information. For the pictured probes of strength $s\in[0,1]$, use early effect $(1-s)I/2+sP$ and apply the positive square roots of the effect and complement in the two branches. The early contrast is $sd$. Optimize the late decision in each branch independently.

**A robust restriction on every receiver.** Let $d_{\rm obs}$ be the true early contrast. Put

$$
 c=\frac{1-\mu}{1+\mu},\qquad
 R=\min\left(1,\sqrt{(1-d_{\rm obs}/d)(1+1/c)}\right),
 \qquad w=w_1=\frac{\eta}{(1+\mu)^4}.
$$

The late contrasts obey

$$
 D_{\rm phase}\le\frac{\eta}{1+2\mu}-w(1-R),\qquad
 D_{\rm light}\le 2d-w\left[\min(\mu,1-\mu)-R/2\right]_+ .
$$

To prove this, keep only the $j=0,1$ contributions to the early deficit. With $e_j=\langle j|E|j\rangle$,
$e_0+c(1-e_1)\le1-d_{\rm obs}/d$.
Now restrict the joint effects to the $m=1$ sector. The early yes effect is diagonal there because the occupations in $B$ differ. For either early answer with diagonal masses $a,b$, the associated late yes effect lies between zero and $\operatorname{diag}(a,b)$. Conjugate by the inverse square root on its support. A two-dimensional positive contraction has off-diagonal magnitude at most one half, so undoing the conjugation gives at most $\sqrt{ab}/2$. Thus

$$
 2|F_{01}|\le\sqrt{e_0 e_1}+\sqrt{(1-e_0)(1-e_1)}
 \le \min(1,\sqrt{e_0}+\sqrt{1-e_1})\le R .
$$

In this sector the phase contribution is at most $wR$ instead of $w$. For light the diagonal contribution is at most $w(1-2\mu)_+$ and the off-diagonal contribution at most $wR/2$, versus an unrestricted $w(1-\mu)$. Leave every other sector unrestricted. This proves both bounds even for non-diagonal early strategies. They weaken near $\mu=1$, where one early occupation becomes a tie.

**Vacuum check.** At $\mu=0$ use only the empty and one-photon sectors. The early fraction $s=d_{\rm obs}/(\eta/2)=e_1-e_0$ and the displayed sum of square roots is at most $\sqrt{1-s^2}$ by Cauchy–Schwarz applied to the differences and sums of square roots of the two binary probability vectors. Equality holds for $e_1=1-e_0=(1+s)/2$. The pictured probes therefore attain the exact phase limit $\eta\sqrt{1-s^2}$. The final light test can just check total number and retain contrast $\eta$. This is the familiar visibility tradeoff in a different measurement schedule.

## Reproduction and test

Run **earlyink.py** per the index. [Checks](earlyink-checks.csv) compare the tridiagonal formula with exponentiating the passive mode rotation and compare the two branch computation with direct projection. The two thermal cutoffs 22 and 37 give omitted positive trace contributions below $2\times10^{-13}$ by size bias of the two-mode thermal count as in [85L](oneplace.md). Deterministic checks pass $10^{-8}$. [Endpoints](earlyink-endpoints.csv) include the fully number-resolving control. The intermediate thermal frontier remains open.

In one fixed device randomize blank, plus and minus launches independently. Register the early light alarm and a later phase bit for every launch, without discarding failures or changing the device when the preparation changes. Use the difference between plus and blank probabilities for the early alarm and between plus and reversed-phase probabilities for the late bit. At $\mu=.25,\eta=.6$, if the true early contrast is at least .182, the robust late phase ceiling is .24584 rounded upward. With 200,000 independent launches per preparation subtract .00617 from each observed difference for two simultaneous one-sided lower limits by Hoeffding and union bound at .001. Using plus shots for both does not require independence between limits. Reject only if the late lower limit clears the worst compatible ceiling using the early lower limit and independent calibration intervals. Bound phase leakage into the early port, source mixing, thermal covariance, unresolved counts and the actual time the bit becomes available. A joint measurement delayed until after both modes arrive can violate the assumed early locality. An apparent excess first challenges that schedule. This is an ordinary quantum measurement prediction, not a derivation of irreversible recording.
