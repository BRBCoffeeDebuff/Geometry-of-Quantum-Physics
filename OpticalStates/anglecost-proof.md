# 40G · Exact reserve for a phase-averaged displacement

[Reader](anglecost.md) · [Prior work](anglecost-protocol.md) · [Finite witness](anglecost-check.md)

## 1. Cost and comparison

Keep the independent, nonnegative integer controller stock $B$, conservation of $N+B$, fresh apparatus and unrestricted neutral memory of [40F](reserve-proof.md). Require the following channel on the input span of $|0\rangle,|1\rangle$, with no truncation at the output,
$$
\Phi_t(\rho)=\int_0^{2\pi}D(\sqrt t\,e^{i\theta})\rho D(\sqrt t\,e^{i\theta})^\dagger
\,\frac{d\theta}{2\pi}.
$$
The drive angle is unavailable, and does not appear in any output flag. Equality on all superpositions is equivalent by polarization to equality of the channel on this code, including when entangled with a reference. Use dimensionless squared radius $0<t\le1$. At $t=0$ both tasks cost zero. Put $u_+=\max(u,0)$. Then the minimum initial mean stock for the channel and for its two number histograms are respectively
$$
\boxed{\displaystyle
C(t)= t+\frac{e^{-t}}{2-t}\left[1+\left(1-(2-t)^2/2\right)_+\right],
\qquad H(t)=t+t e^{-t}.}
$$
In particular $C(1)=1+3/(2e)$ versus $H(1)=1+1/e$. The model prices available quanta, with no separate charge for information storage or reset. Exact implementations at positive $t$ require unbounded support by the Poisson law on vacuum.

## 2. A rank-one condition within each change of number

Averaging over angle retains terms with equal number change $k$ on the two sides. Thus $\Phi_t(\rho)=\sum_{k=-1}^\infty A_k\rho A_k^\dagger$ with $A_k|n\rangle=a_{nk}|n+k\rangle$. An invalid output means zero amplitude. Expansion of the displacement on vacuum and application of $a^\dagger-\sqrt t$ for input one give
$$
a_{0,-1}=0,\quad a_{1,-1}=-\sqrt t\,e^{-t/2},\quad
a_{0k}=e^{-t/2}\frac{t^{k/2}}{\sqrt{k!}},\quad
a_{1k}=a_{0k}\frac{k+1-t}{\sqrt{k+1}},\quad k\ge0 .
$$
Write $p_k=|a_{0k}|^2$, $q_k=|a_{1k}|^2$. At every positive threshold $k$, the difference of the two tails for input one minus input zero is $(k-t)p_k\ge0$. Indeed $q_k-p_k=(k-t)p_k-(k+1-t)p_{k+1}$. The [histogram theorem](reserve-proof.md#1-the-stock-needed-for-any-menu-of-number-transitions) gives $H=\sum k_+ q_k=t+q_{-1}$ because only the change $-1$ is negative.

The target commutes with phase rotations in the channel sense. Rotating the initial controller by $e^{i\phi B}$ conjugates its reduced channel by the corresponding input and output rotations, by conservation. Average over $\phi$. This dephases the initial stock, preserves the mean and still realizes the target. Therefore a coherent supply cannot lower the optimum. Keep all degeneracies within the stock blocks.

For starting stock $b$, each shift $k$ leaves stock $b-k$. Conditional on $b$, tracing the apparatus gives a positive matrix of transition inner products in each $k$ block. Include the initial probability of $b$ in that matrix. For fixed $k$ their sum is the rank-one matrix $(a_{nk}\bar a_{mk})_{n,m=0,1}$. A sum of positive matrices with rank one has every summand supported on the same ray, by testing on its kernel. This is the [known coherence saturation condition](anglecost-protocol.md). Hence for each $k$ there are nonnegative $w_{bk}$ with
$$
w_{bk}=0\ (k>b),\qquad \sum_b w_{bk}=1,\qquad
P_b=\Pr(B=b)=\sum_k w_{bk}p_k=\sum_k w_{bk}q_k .
$$
The row equalities express independence of the supply from the input. They would be lost by using a different controller on the two preparations.

Conversely every such array works. In row $b$ of positive mass use an isometry
$$
|n,b,{\rm ready}\rangle\longmapsto
\sum_k\sqrt{w_{bk}/P_b}\,a_{nk}
|n+k,b-k,{\rm tag}(b,k)\rangle .
$$
The tag is the **same** for the two alternatives with the same shift and starting stock. Distinct pairs of stock and shift have distinct tags. Completeness follows from the row equalities, and orthogonality follows from the tags and signal numbers. Complete in each sector as in 40F. The weighted sum of the reduced channels gives exactly $\Phi_t$.

## 3. Solve the allocation

Put $d_j=p_j-q_j$, so
$$
d_0=p_0 t(2-t)>0,\quad
d_1=t e^{-t}[1-(2-t)^2/2],\quad
d_j<0\quad(j\ge2).
$$
The last inequality uses $(j+1-t)^2/(j+1)\ge j^2/(j+1)>1$. Let $g=p_0/d_0=1/[t(2-t)]$. Start with input zero. Its mean output is $t$, so the excess of starting mean over $t$ is
$$
\sum_{b,k\ge0}(b-k)w_{bk}p_k .
$$
All terms are nonnegative. In row $b$, balance gives
$$
d_0 w_{b0}=q_{-1}w_{b,-1}-d_1w_{b1}
+\sum_{k\ge2}(q_k-p_k)w_{bk}.
$$

If $d_1\le0$, retain just the $k=0$ cost and substitute balance. Since $b\ge k$ on every used entry this costs at least $g\sum_{k\ge1} k(q_k-p_k)=gq_{-1}$ in excess. Equality is achieved by placing each $k\ge1$ entirely at $b=k$, the negative shift at $b=0$, and allocating the zero shift by the displayed balance. Its column sums to one because the total difference vanishes.

If $d_1>0$, discard rows zero and one for the excess bound. In rows $b\ge2$ retain the $k=0,1$ terms. Substitution leaves a coefficient $(b-1)p_1-bg d_1$ on $w_{b1}$. It is nonnegative since $2g d_1\le p_1$, equivalent to $t\le1$. Thus the excess is at least
$$
g\sum_{k\ge2}k(q_k-p_k)=g(q_{-1}+d_1).
$$
Again put every positive shift at its own stock $b=k$. Use the fraction $d_1/q_{-1}\le1$ of shift $-1$ in row one and its remainder in row zero. Fill the zero shift by balance, with no zero-shift mass needed in row one. Every term dropped in the bound now vanishes. This proves both branches of the claimed formula, including $t=2-\sqrt2$ by the first construction. Nonnegative sums justify the inequalities also for infinite starting mean.

At $t=1$, for example, $P_0=1/(2e)$, $P_1=1/e$ and $P_b=q_b$ for $b\ge2$. The zero and one probabilities sum with the rest to one. The histogram minimum would only require the positive-gain distribution of input one with all losses moved to zero. The channel uses more weight at stock one to keep the two alternatives coherent.

## 4. The jump is a statement about exactness

As $t\downarrow0$, $H(t)\sim2t$ while $C(t)\to1/2$. In the no-change sector the difference between probabilities on the two inputs is $d_0\sim2t$. It has to balance small but nonzero upward shifts while preserving a rank-one block. The ratio $g$ therefore grows as $1/(2t)$. At zero push the constraint degenerates and the identity works.

The identity also approximates $\Phi_t$ at any fixed positive tolerance once $t$ is sufficiently small. For any pure input with reference the overlap of the target output with that input is at least the squared contribution of $A_0=e^{-t/2}\operatorname{diag}(1,1-t)$, hence at least $e^{-t}(1-t)^2$. Purification and trace-distance contraction bound the worst trace distance by $\sqrt{1-e^{-t}(1-t)^2}$. A sharper elementary bound uses the triangle inequality between $|\psi\rangle\langle\psi|$ and $|A_0\psi\rangle\langle A_0\psi|$ and adds the positive remainder. Half the trace norm of their difference is at most $\|I-A_0\|$, while half the remainder mass is at most $\|I-A_0\|$. This gives distance at most $2[1-(1-t)e^{-t/2}]\le3t$. A claim of a nonzero minimum at fixed finite tolerance near zero is therefore false. The optimal cost as tolerance and strength vanish together is a separate question.
