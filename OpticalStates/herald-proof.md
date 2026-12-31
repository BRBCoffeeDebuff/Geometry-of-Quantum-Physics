# 37Q · Approaching the reference by a heralded preparation

[Reader account](herald.md) · [Comparison](herald-check.md) · [Prior work](herald-protocol.md)

## 1. What is physically assumed

Use the [probability Gram geometry of 37P](quarter-proof.md). A wave $W(z)$ has unit norm and its matched tests against waves $W(w)$ give $e^{-\|z-w\|^2}$. The vacuum is $\Omega=W(0)$. The one-event direction $E_v$ for a unit wave shape $v$ was constructed from wave differences. We do **not** initially assume that any physical source produces it.

Send in wave strength $t$ with shape $v$ and a specified global phase distribution. An actual binary instrument flags before a separately chosen comparison. Its success probability is $p>0$. Assume the conditional output has a representation $S$ of norm **at most one** in the same real geometry, possibly with a component orthogonal to all waves. Comparisons with calibrated probes are inner products. This assumption is satisfied by convex mixtures of unit matched preparations and by quantum density operators with the Hilbert–Schmidt norm. A generic response table need not satisfy it. In particular a flag-dependent modification of the tester invalidates this assumption. No projection rule for the device is used in §§1–4.

For the routing interpretation we also need the independently calibrated final tests of [37P §4](quarter-proof.md#4-from-reference-probabilities-to-exclusive-reports), including the physical meaning of their amounts. Without them a bound on an inner product is just that.

## 2. Direct check with five wave probes

Use the vacuum and four waves $\sqrt{s}\,i^jv$ for $j=0,1,2,3$, with $s>0$ specified independently of $t$. Denote the mean of their four vectors by $G_4(s)$. Compute **joint** probabilities $A_s$ of success and a subsequent match averaged over the four settings, and $A_0$ of success and a subsequent vacuum match. The settings must be independent of the announced success. Let

$$
Z_s=\frac{e^sG_4(s)-\Omega}{s},\quad
m=\frac{e^s A_s-A_0}{sp}=\langle S,Z_s\rangle,\quad
q=\|Z_s\|^2=\left(\frac{\sinh s}{s}\right)^2.
$$

The four-wave average cancels the linear term for **any** output, even one with vacuum content. The degree-two part is precisely $E_v$. Thus $\langle E_v,Z_s\rangle=1$ and $\|Z_s-E_v\|=\sqrt{q-1}$. The projection argument of [37P §6](quarter-proof.md#6-a-finite-bound-without-splitting) works for a subunit vector too. For a nonnegative lower bound $m_0\le m$,

$$
\langle S,E_v\rangle\ge
L=\frac{m_0-\sqrt{(q-1)(q-m_0^2)}}{q},\qquad
\|S-E_v\|\le\sqrt{2(1-L)}. \tag{1}
$$

An observed lower bound above $\sqrt q$ falsifies the assumptions. If no nonnegative lower bound is justified, one may use the trivial norm bound instead. Every unit test has probability error at most this distance relative to $E_v$. If the output tests are the disjoint single-payment references $E_{u_i}$, each probability approaches $|u_i^\dagger v|^2$. At fixed finite port count and complete basis, the probability of all other events then tends to zero. The limit concerns a sequence of prepared ensembles. It is not a sure preparation at a finite setting.

An unobserved component of $S$ can survive finite tests. A lower bound $L>0$ limits the length of the entire component perpendicular to $E_v$ to $\sqrt{1-L^2}$. Dropping the norm bound would permit attaching an arbitrary invisible vector and retaining the same five comparisons.

## 3. What if we test the instrument with its flag ignored?

Write $B_s$ for the all-launch average match and $C_s$ for the joint failure-and-match probability, so $A_s=B_s-C_s$. Use the same definitions at zero. A vacuum failure output gives $e^s C_s-C_0=0$ exactly. A separately measured upper bound on this combination suffices. No assumption about failure is needed if the joint success statistics are measured directly.

With **no instrument** compare the input to the same five probes. At input phase $\phi$ the scaled difference $e^s B_s^{\rm in}-B_0^{\rm in}$ is

$$
e^{-t}\left[\frac{\cosh(2\sqrt{ts}\cos\phi)+\cosh(2\sqrt{ts}\sin\phi)}2-1\right]
=e^{-t}\big[ts+O((ts)^2)\big].
$$

This is at least $e^{-t}ts$ for every phase. For continuous uniform phase the expression becomes $e^{-t}[I_0(2\sqrt{ts})-1]$. Suppose the ignored scaled difference changes by at most $\Delta$, and the failure contribution is bounded above by $\gamma$. Then

$$
m\ \ge\ \frac{e^{-t}ts-\Delta-\gamma}{sp}.
$$

In particular $s,t\to0$, $p/t\to1$, $\Delta+\gamma=o(st)$ force $S\to E_v$ in norm by (1). If the errors are estimated separately for each probability the subtraction can be expensive. An undifferentiated statement that disturbance tends to zero is insufficient. Destroying every input and emitting vacuum on all flags gives the correct success rate if separately programmed, disturbance tending to zero in unscaled probabilities, and $m=0$.

## 4. A stronger disturbance claim fails

Now impose exact agreement **against all wave probes**, exact vacuum failure and $p=1-e^{-t}$. For $k$ equally spaced phases let $G_k(t)$ be the mean of the incoming wave vectors. Agreement determines the entire visible projection of $S$ as $[G_k(t)-e^{-t}\Omega]/p$. Its squared norm must be at most one, but equals

$$
\frac{k^{-1}\sum_{j=0}^{k-1}\exp(2t\cos(2\pi j/k))-1}{(e^t-1)^2}.
$$

For a fixed phase this is $(e^t+1)/(e^t-1)>1$. For two opposite phases it tends to 2. An all-probe undisturbed switch is impossible in those cases at weak strength. With continuous uniform randomization the numerator is $I_0(2t)-1$. By the [radial expansion](symbol-proof.md#3-what-the-gaussian-comparison-adds) the visible part then has coefficients $\pi_n(t)/p$ for $n\ge1$ in the corresponding shape. Its overlap with $E_v$ is $t/(e^t-1)$ and tends to one. This does not require a subsequent weak probe limit when the entire family of exact comparisons is available.

For three or four phases the norm obstruction disappears at small $t$ but feasibility does not follow. A conventional vacuum projection loses coherences between vacuum and multiples of $k$ still present in a discrete average. On a fixed aligned probe of strength $s$ the removed term is

$$
2e^{-t-s}\operatorname{Re}\left[\frac1k\sum_{j=0}^{k-1}
(\exp(\sqrt{ts}\,e^{2\pi ij/k})-1)\right].
$$

The first survivor is of order $(ts)^{k/2}$ at fixed $k$. A full phase average removes all these terms. Thus demanding exact nondisturbance of a fixed-phase input is too strong. The weaker measured combination in §3 has a different cost because averaging the four **test** angles also cancels the lower harmonics.

## 5. A direct bound for ordinary random waves

Even without a Gram model of the flag, test whether each successful output could just be a random ordinary wave with the calibrated Gaussian response. This is an instance of the usual [convex bound on optical measurement statistics](herald-protocol.md#additional-screen-before-evaluating-the-random-wave-control).

For one label $z$ with $v^\dagger z=a+ib$, its value of $m$ is

$$
e^{-\|z\|^2}\frac{\cosh(2\sqrt s\,a)+\cosh(2\sqrt s\,b)-2}{2s}.
$$

At fixed $a^2+b^2=r$ the largest value is attained on an axis, by the positive series and $a^{2n}+b^{2n}\le r^n$ for $n\ge1$. Orthogonal amplitude only lowers it. Therefore every mixture, even after selection by a preceding flag, obeys

$$
m\le M(s)=\max_{r\ge0}e^{-r}\frac{\sinh^2\sqrt{sr}}s
=e^{-x^2/s}\frac{\sinh^2 x}{s},\qquad x\tanh x=s .
$$

The maximum is attained by that aligned wave. The derivative vanishes at the stated equation, whose positive left side increases from zero to infinity. The test choice must be hidden from the source until after the flag. Otherwise a source could supply a different mixture for each probe. The **unconditional** inequality is $e^s A_s-A_0-spM(s)\le0$. At $s\to0$ the bound approaches the familiar $1/e$. This excludes only mixtures of the specified signals and responses, not all classical mechanisms. Violation is consistent with ordinary quantum optics and does not by itself establish proximity to $E_v$.

## 6. Physical and resource limits

In ordinary quantum mechanics a uniformly phase-randomized coherent input has the Poisson mixture of the number states in shape $v$. A nondestructive projection onto vacuum versus its complement gives exactly the distribution with its zero term deleted after success. Suppressing vacuum is prior work. Independent attempts have mean cost $1/p$, no success probability $(1-p)^n$ by attempt $n$ and zero eventual failure for fixed $p>0$. At $t\to0$ the mean attempt count diverges like $1/t$. At $t=0$ the ideal source never succeeds. With equal calibrated pulse action $ta$ per attempt the expected input action per success approaches $a$ while the time cost diverges at a fixed repetition period. This omits filter work, external controls and storage losses. A fixed false acceptance on vacuum spoils the limit.

The geometry identifies the direction from measured comparisons. It does not supply the physical projection, demonstrate the existence of a lossless switch, or describe which individual attempt will be successful.
