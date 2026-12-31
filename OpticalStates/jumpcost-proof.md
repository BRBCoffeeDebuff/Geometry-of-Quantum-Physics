# 59A · The optical cost of fair shares and of a rotated coordinate

[Reader](jumpcost.md) · [Checks](jumpcost-check.md) · [Literature and protocol](jumpcost-protocol.md)

### Which wave and which observation

Use $n+1$ equal bins indexed from 0 through $n$. One efficient diagonal measurement per update has nonnegative entries $\sqrt{a_{si}}$ with $\sum_s a_{si}=1$ for each path $i$. The matrices may depend on previous reports. From input share $P$ in path 1, report $s$ has probability $b_s=(1-P)a_{s0}+Pa_{s1}$ and changes the share to $Pa_{s1}/b_s$. Ignore branches of zero weight. Thus $P$ is a martingale in the recorded history. Every finite split into posteriors with this mean has such a realization by reversing the formula. This uses ordinary quantum probabilities or equivalently Bayesian updating on a binary variable. It assumes no hidden flow of the signal.

Start at $P_0=1/2$. Aligned positive amplitudes give visibility $V=2\sqrt{P(1-P)}$. Require $E V_i=C_i=e^{-\lambda i/n}$ for fixed $\lambda>0$. This fixes the unconditional coherence curve. It need not fix the conditional loss after each report.

### A recording lemma

Following [58S](recordedge-proof.md), use a separate signed field $f'$ whose primitive has bin means $HY_i$. Here $H$ has units of square root of action, $Y$ is bounded, $Y_0=0$, tails are free and the primitive may overshoot. Use bin lengths as units since the surface action is scale invariant. Suppose for each difference $d_j=Y_j-Y_{j-1}$,

$$
E d_j^2\le K/n,\qquad |E[d_j\mid\mathcal F_{j-1}]|\le K/n .
$$

With $Q_n=\sum_j E d_j^2$, over all traces writing these means,

$$
\inf E\mathcal A/H^2=(Q_n/\pi)\log n+O(1).
$$

The offset is bounded in terms of $K$ and the uniform bound on $Y$. The upper construction is causal given each new value at the start of its bin.

Indeed put $D_r=\sum_{i=0}^{n-r}E(Y_{i+r}-Y_i)^2$. Subtract the conditional means to get orthogonal differences. Each appears $r$ times except within $r$ steps of a boundary. Missing terms cost $O(r^2/n)$ and the squared means removed cost $O(r/n)$. The accumulated drift contributes at most $O(r^2/n)$ in squared norm over all windows. Cauchy–Schwarz on the cross term gives

$$
D_r=rQ_n+O(r^2/n+r^{3/2}/\sqrt n).
$$

Jensen on bin pairs gives $E\mathcal A/H^2\ge\sum_{r=1}^n D_r/[\pi(r+1)^2]$, proving the lower half.

For the upper half set $H=1$, $L=n+1$. At time $j$ start a pulse of size $d_j$. In its own first bin interpolate linearly through heights $0,3/2,1$ at offsets $0,1/2,1$, then stay at 1 up to offset $L$, then fall linearly to 0 over length $L$. The mean in its first bin is 1. Summing gives the required means. The ending slopes sum over contiguous indices, so by telescoping the outer tail is bounded with slope $O(1/n)$ and starts at $Y_n$. The mean integrated squared derivative is $O(1)$, the mean squared norm is $O(n)$.

Use $\pi\mathcal A=\int_0^\infty \|f(\cdot+r)-f\|_2^2\,dr/r^2$. Below one bin use the derivative bound and above $n$ use the norm bound. For $1\le r\le n$ restrict first to pairs inside the bins. The step trace with values $Y_i$ has squared difference there given by linear interpolation of adjacent integer lag sums. The actual trace differs from this step trace **inside** by expected squared norm $O(Q_n)$, adding at most $O(1+\sqrt r)$ to the upper estimate. For pairs spanning an endpoint, the step value differs from the endpoint by mean square $O(r/n)$ by the same drift estimate on one window. The strips have length $r$, with at most $O(1)$ total extra cost for the ramps using the squared triangle bound. Outside both endpoints the tail slopes contribute $O(r^2/n)$. Thus after integrating only $rQ_n$ contributes a growing term. For a martingale the construction even has exact mean cost $Q_n$ times the action of one unit pulse, by orthogonality.

### Sharp share minimum

With $Y=P-1/2$, the drift vanishes and $V''\le-4$ gives $2E d_j^2\le C_{j-1}-C_j$ by strong concavity, extending by absorption at the poles. Orthogonality and $0\le V\le1$ give

$$
(1-C_n)/4\le Q_n=\operatorname{Var}(P_n)=(1-EV_n^2)/4\le(1-C_n^2)/4.
$$

The lower equality requires $P_n$ in $\{0,1/2,1\}$ almost surely. The upper equality requires fixed terminal $V$ and is attained for a single terminal comparison by a symmetric two-valued posterior. The lower bound holds at every deadline. Simultaneous equality forces a single jump from balance to one pole, if any. Poles absorb, each destination has half of each conditional exit probability by fairness, and survival is $C_i$. A fresh projective probe with probability $1-e^{-\lambda/n}$ realizes the law. If only the last coherence is controlled, a final-bin change can instead use a compact triangular pulse of mean one with bounded action for all $n$. This breaks the uniform step bound. If phases can change, random sign flips with probability $(1-e^{-\lambda/n})/2$ per step reproduce the curve at zero share cost.

### Why an optimal final score still permits a detour

Set $q=1-e^{-\lambda}$, $y=\sqrt{1-q^2}$, $C(t)=e^{-\lambda t}$. Draw independent times with distribution functions

$$
F_1(t)=\min\{1,(1-C(t))/(1-y)\},\quad
F_2(t)=\max\{0,(y-C(t))/(q+y-1)\}.
$$

Their supports meet at $t_*=-\log(y)/\lambda$. With a fair sign first go to $(1\pm q)/2$. Later go to that pole with probability $q$, otherwise return to balance. Both updates preserve the conditional mean. The average visibility $1-F_1+y(F_1-F_2)+(1-q)F_2$ is exactly $C(t)$. At $t_*$ variance is $q^2/4$ instead of $(1-y)/4$. Both reach $q/4$ at the end. Sampling this process at the bin times gives the same leading whole-record minimum. The counterexample uses history-dependent probes.

### Reversal on a second scale

Let $\gamma=e^{-\lambda/n}$, $c=\sqrt{1-\gamma^2}$ and $u=\operatorname{atanh}c$. A weak sign has probabilities $(1\pm c)/2$ for a positive report in the two paths. The half log odds $h$ update by $\pm u$, $2P-1=\tanh h$ and $V=\operatorname{sech}h$. Relative to fair signs the mixture weight after $i$ updates is $\gamma^i\cosh(uK_i)$ with $K_i$ the sum of signs. Thus $EV_i=\gamma^i$ and $EV_i^2=\gamma^i E_{\rm fair}\operatorname{sech}(uK_i)$. Since $nu^2\to2\lambda$, the central limit theorem gives the share limit

$$
[1-e^{-\lambda} E\operatorname{sech}(\sqrt{2\lambda}G)]/4>J=(1-e^{-\lambda})/4
$$

for standard normal $G$. For $Y=\arcsin(\tanh h)/\pi$ the derivative is $\operatorname{sech}(h)/\pi$ and the second derivative is bounded. The conditional sign mean $c\tanh h$ gives drift $O(1/n)$ and the squared increments are $O(1/n)$. Taylor expansion costs $O(nu^3)$ in the sum. Bounded convergence of the step functions of time gives

$$
Q_n\to\frac{2\lambda}{\pi^2}\int_0^1 e^{-\lambda t}
E\operatorname{sech}(\sqrt{2\lambda t}G)\,dt
\le\frac{8}{\pi^2}J<J .
$$

A jump has the same cost $J$ in both coordinates. This angle is twice the change in orientation of the positive amplitude pair divided by $\pi$. It is distinct from optical phase. No absolute action unit or irreversible record has been obtained.
