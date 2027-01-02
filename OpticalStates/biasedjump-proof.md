# 59C · Minimum share variance at prescribed overlap

[Reader](biasedjump.md) · [Checks](biasedjump-check.md) · [Literature and protocol](biasedjump-protocol.md)

### Single deadline

Exchange labels to take $1/2\le p<1$, $b=1-p$, $s=\sqrt{b/p}$. For the positive diagonal probes of [59A](jumpcost-proof.md), let $P$ be the reported posterior share of path 1. At relative coherence $0\le C\le1$ require

$$
EP=p,\qquad E\sqrt{P(1-P)}=C\sqrt{pb}.
$$

The minimum of $E(P-p)^2$ is
$$
pb-C\sqrt{pb\,u(1-u)},\qquad
u=\max\{1/2,pC^2/(b+pC^2)\}.
$$
The optimal posterior is unique as a probability law, up to irrelevant subdivision of reports. This is also the minimum leading recording coefficient before the common factor $H^2/\pi$ for a history with a fixed smooth decreasing coherence curve starting at 1. Use a centered share recording and fixed initial $p$.

To minimize the variance maximize $EP(1-P)$. Tilt the probability law by $(1-P)/b$, losing any mass at 1. Under this law write $t=\sqrt{P/(1-P)}$. Then
$$
E_*t=C/s,\qquad EP(1-P)=b E_*[t^2/(1+t^2)].
$$
A concave majorant on $[0,\infty)$ is $t/2$ through 1, followed by $t^2/(1+t^2)$. The excess on the first interval is $t(t-1)^2/[2(1+t^2)]$, the slopes agree at 1 and the second part is strictly concave. Jensen proves the bound. For $C>s$ equality forces $t=C/s$ almost surely after tilting. For $C\le s$ equality forces $t$ to be 0 or 1. The mean and normalization restore the missing mass uniquely. At equality $C=s$ these descriptions coincide.

### A physical realization across deadlines

Let $f_i$ be the probability of remaining unresolved conditional on a definite input in path $i$. Choose
$$
(f_0,f_1)=
\begin{cases}
(1,C^2), & C\ge s,\\
(C/s,Cs), & C\le s.
\end{cases}
$$
The unresolved outcome has diagonal amplitudes $\sqrt{f_i}$, and the other two outcomes separately select path $i$ with amplitude $\sqrt{1-f_i}$. The overlap is $\sqrt{f_0f_1}=C$ and the unresolved posterior $pf_1/(bf_0+pf_1)$ is $u$ whenever this report occurs. This is the known unambiguous receiver. Minimizing $bf_0+pf_1$ at product $C^2$ also gives this rule, by balancing the two terms if permitted, else saturating $f_0=1$. The proof above allows arbitrary inconclusive posteriors as competitors.

Both failures are monotone along the chosen schedule. Use their successive ratios as the new conditional failure probabilities. The step multiplier on coherence is the ratio of successive $C$ values. Conclusive branches absorb. This realizes all the minimizing marginals on one process. No phase changes are needed. For fixed $p$ the mean squared increments are bounded by a constant times the per-step coherence drop, by strong concavity as in 59A. At $C=0$ there is complete revelation, at $C=1$ no change. At a pure input the cost is zero and a relative fringe ratio cannot be calibrated. For $p<1/2$ reverse the paths.

### The meter designed before the input

Now fix a single likelihood system $a_{si}$ across all $p$, so changing the input only changes the report weights and posterior. At $p=1/2$ the lower bound is $(1-C)/4$. The ordinary reveal with probability $1-C$ has cost $p(1-p)(1-C)$, attaining that worst-case bound. Any minimax system must saturate the balanced bound. By 59A every nonempty report is supported only on one path or has equal likelihoods on the two paths. Normalization and overlap force the common mass to be $C$ and each path-specific mass to be $1-C$. Thus the fixed terminal experiment is unique up to splitting equivalent reports. This argument uses positivity and an input-independent probe including any feedback policy. Its priced display can still be computed afterwards using $p$. A meter with no way to obtain $p$ cannot in general write a numerical posterior.

For biased input and $0<C<1$ the common report leaves $P=p$, distinct from the optimal unresolved value. Thus no fixed positive probe minimizes pointwise for all preparations. A minimax requirement at one deadline still allows the earlier detours of 59A. A requirement at all deadlines forces no changes until a conclusive report.
