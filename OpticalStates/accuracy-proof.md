# 40H · Sharp transition in the accuracy required of a conserving controller

[Reader](accuracy.md) · [Literature](accuracy-protocol.md) · [Checks](accuracy-check.md)

## 1. The result

On the input span of vacuum and one photon, keep the uniformly random-angle displacement $\Phi_t$ of [40G](anglecost-proof.md). The drive radius is $\sqrt t$. Time does not enter this dimensionless parameter. Let $C_\epsilon(t)$ be the infimum of $\mathbb E B$ over fresh independent apparatus states and unitaries preserving $N+B$. The supply $B$ has nonnegative integer spectrum, with arbitrary neutral degeneracy. No other source of this charge is available. Require the output trace distance to the target, maximized over inputs entangled with a reference, to be at most $\epsilon$. This is half the diamond distance on the specified two-dimensional input, with unrestricted output. Write $s=\Pr(B\ge1)\le\mathbb E B$.

For $t\downarrow0$ and $\epsilon/t^2\to\lambda\in[0,\infty]$,
$$
\boxed{\lim C_\epsilon(t)=
F(\lambda)=\tfrac12\left(1-\sqrt{\frac{4\lambda}{1+4\lambda}}\right),\qquad F(\infty)=0.}
$$
If $t^2\ll\epsilon\ll t$, the more informative equivalent is
$$
C_\epsilon(t)\sim\frac{t^2}{16\epsilon}.
$$
The finite upper and lower bounds below need not coincide. At $\epsilon=0$ use the [exact cost](anglecost-proof.md#3-solve-the-allocation).

## 2. Four measurements suffice for the lower bound

An incident zero or one gives the following three probabilities, in terms of output number $m$,
$$
P=\Pr(m\ge1|0),\qquad U=\Pr(m\ge2|1),\qquad L=\Pr(m=0|1).
$$
The ideal values, by [40G §2](anglecost-proof.md#2-a-rank-one-condition-within-each-change-of-number), are
$$
P_t=1-e^{-t},\quad L_t=te^{-t},\quad U_t=P_t+(1-t)L_t .
$$
For the fourth probability prepare $|+\rangle=(|0,1\rangle+|1,0\rangle)/\sqrt2$ on the signal and reference. Measure the probability $D$ of $|-\rangle=(|0,1\rangle-|1,0\rangle)/\sqrt2$ after the signal channel. This projector stays in a single total-number sector and tests just the zero-shift block. Its ideal probability is
$$
D_t=\tfrac14(\sqrt{1-P_t}-\sqrt{1-U_t-L_t})^2=\tfrac14t^2e^{-t}
$$
for $0<t\le1$. All four observed probabilities must be within $\epsilon$ of the ideal ones, even if the actual channel lacks rotational symmetry.

For a proof, dephase the starting supply. Conjugating it by a phase rotation and using total conservation gives conjugate rotations before and after the channel. These preserve the number statistics and the no-change matrix element $\langle0|\Phi(|0\rangle\langle1|)|1\rangle$, hence also $D$. Averaging preserves the four data and the mean stock. Alternatively the zero-shift projection groups amplitudes ending with distinct initial charges into orthogonal subspaces. This step does not assume a classical controller.

Let $a$ be the joint probability of a downward change and a stocked start on input one. It is nonnegative. The squared lengths of the no-change environment vectors are

|Starting charge|Input zero|Input one|
|---|---:|---:|
|Empty|$1-s$|$1-s-L+a$|
|Stocked|$s-P$|$s-U-a$|

This uses the impossibility of increasing $N$ from an empty supply. Purification can keep all neutral labels and unused systems. The dark probability is one quarter the squared norm of the difference of the two vectors before dropping any labels. By the reverse triangle inequality in each row,
$$
4D\ \ge\ (\sqrt{1-s}-\sqrt{1-s-L+a})^2+
(\sqrt{s-P}-\sqrt{s-U-a})^2 .
$$

Suppose $P\le p$, $U\ge u>p$, $L\ge l>0$, $u+l<1$. Let $d=u-p$ and
$$
s_* = p+(1-p)\frac{d}{d+l},\qquad
G(s;p,u,l)=\tfrac14\left[
(\sqrt{1-s}-\sqrt{1-s-l})^2+
(\sqrt{s-p}-\sqrt{s-u})^2\right].
$$
Then $s\ge u$ and, on $u\le s\le s_*$, **$D\ge G(s;p,u,l)$**. To check the endpoints, $u<s_*<1-l$ follows from $u+l<1$. In the first term of the preceding inequality use $(l-a)_+$ in place of $L-a$. In the second term use $p,u$ in place of $P,U$. Both substitutions reduce the lower bound. The function $A(X,y)=(\sqrt X-\sqrt{X-y})^2$ is convex increasing in $0\le y\le X$, with derivative $(1-y/X)^{-1/2}-1$. The new sum is $A(1-s,(l-a)_+)+A(s-p,d+a)$. Its right derivative at zero is nonnegative precisely on this branch, since $d/(s-p)\ge l/(1-s)$. Thus allowing losses on stocked starts cannot improve the bound. For $s=u$ only $a=0$ is possible. This also proves the endpoint by continuity.

The function $G$ decreases up to $s_*$. For fixed $y$ the partial derivative $A_X=2-(2-y/X)/\sqrt{1-y/X}$ decreases as $y/X$ increases. Apply this to the two terms with opposite signs for $dX/ds$. Thus one can invert a scalar decreasing function. In particular choose
$$
p=P_t+\epsilon,\quad u=U_t-\epsilon,\quad l=L_t-\epsilon,
\qquad D\le D_t+\epsilon.
$$
If the branch hypotheses fail, the supply inequality $s\ge\max(0,u)$ remains true. Otherwise use the smallest $s\in[u,s_*]$ with $G\le D_t+\epsilon$ as a lower bound, or $s_*$ if there is none. This explicitly allows errors in the three population measurements. Using the ideal populations in this lower bound without a margin would silently impose extra calibration.

## 3. A matching family

Use the exact probabilities $P=P_t,U=U_t,L=L_t$ and $\Delta=U-P$. Take $0<t<2-\sqrt2$, so $q_k>p_k$ for $k\ge1$, where $p_k,q_k$ are the number-change probabilities of [40G](anglecost-proof.md). Let $U\le s\le s_*$ computed with these exact data. Put
$$
h=(s-P)/\Delta\ge1,\qquad
\pi_0=1-s,\qquad \pi_k=p_k+h(q_k-p_k),\ k\ge1.
$$
These are valid stock probabilities since $\sum_{k\ge1}p_k=P$ and $\sum_{k\ge1}q_k=U$. The mean is
$$
m(s)=\sum k\pi_k=t+h L=t+\frac{s-P}{1-t}.
$$
Here the signed mean change on input one is $t$ and its only negative shift has mass $L$.

In stock row $k\ge1$ implement the exact two transition amplitudes for shift $k$, divided by $\sqrt{\pi_k}$. Use the remaining probabilities for zero change, with positive real amplitudes. In row zero implement the whole downward amplitude divided by $\sqrt{\pi_0}$ and again fill by no change. Tag each stock and shift as in [40G §2](anglecost-proof.md#2-a-rank-one-condition-within-each-change-of-number), sharing the tag between the two input alternatives. Squared weights are feasible since $\pi_k\ge q_k$ and $1-s\ge L$. Orthogonal completion within each total-charge sector gives an allowed unitary.

Every number probability and every nonzero-shift coherence is exact. For zero shift the stocked amplitudes are proportional to $\sqrt{q_k-p_k}$ on both inputs. Thus both row-wise triangle inequalities in §2 are equalities. The new coherence is
$$
c_s=\sqrt{(1-s)(1-s-L)}+\sqrt{(s-P)(s-U)}.
$$
The only channel error is a loss $\delta=\sqrt{(1-P)(1-U-L)}-c_s\ge0$ in that off-diagonal entry. For any normalized pure input $|0\rangle|r\rangle+|1\rangle|v\rangle$, the trace distance is $\delta\|r\|\|v\|$ by the two singular values of the off-diagonal block pair. Mixed inputs cannot increase the maximum. Equal input weights attain it, so the **full** worst error is
$$
\delta/2=G(s;P,U,L)-D_t .
$$
The dark probability alone attains this difference. At $s=s_*$ it is zero error, with mean agreeing with 40G. At $s=U$ the mean is the number-only optimum $t+L$. This construction still transfers the nonzero-shift coherences at that endpoint.

## 4. Invert the weak limit

For any fixed $0<s<1/2$ and $\epsilon=O(t^2)$, in both §2 with margins and §3 without them, $s_*\to1/2$, $u-p=t+O(t^2)$, $l=t+O(t^2)$ and $p=O(t)$. Rationalizing each square-root difference gives
$$
\frac{G(s;p,u,l)-D_t}{t^2}\longrightarrow
f(s)=\frac1{16s(1-s)}-\frac14 .
$$
This decreases from infinity to zero. For $\lambda>0$ finite, test any fixed $s$ below its inverse. The lower bound excludes that or smaller mean eventually. Any fixed $s$ above the inverse but below $1/2$ gives a feasible upper price tending to $s$. Solving $f(s)=\lambda$ gives the result. At zero ratio use the exact upper and any $s<1/2$ for the lower. At infinite ratio any fixed positive $s<1/2$ works eventually, so the infimum tends to zero.

For $t^2\ll\epsilon\ll t$ put $s=c t^2/\epsilon$ with fixed $c>0$. Then $t\ll s\ll1$. In both comparisons the stocked term dominates and $G\sim t^2/(16s)=\epsilon/(16c)$, with $D_t=o(\epsilon)$. Also $m(s)\sim s$. Taking $c$ on either side of $1/16$ gives the equivalent. This last formula cannot be used for $\epsilon$ comparable to $t$, where $s$ can be comparable to the probability of any upward shift. No new fundamental action scale follows from a changing mean of the assumed integer supply.
