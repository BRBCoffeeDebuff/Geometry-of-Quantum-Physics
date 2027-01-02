# The complete binary record from a matched count and a vacuum table

[Reader](vacuumvote.md) · [Checks](vacuumvote-check.md) · [Literature and protocol](vacuumvote-protocol.md)

### Exact result

Take the assumptions of [54Y](weakarm-proof.md) with one binary record per site. For a one-excitation signal let $x_i$ be its mode population. For site $i$ let $d_i$ be its firing probability in vacuum and $e_i$ that with the excitation certainly there. Let $d=\sum_i d_i$. The reduced local input has occupation weights $1-x_i,x_i$ because the other modes are orthogonal in the two cases. With independent preparation, arbitrary shared apparatus and fixed local operations this gives the **standard** detector identity

$$
m_i(x)=P(i\text{ fires})=d_i+(e_i-d_i)x_i.
$$

Assume a coherent reference with all $p_i>0$ and $m\ge3$ has exactly one report almost surely. By 54Y this holds on every one-excitation input, so the $m_i$ are the exclusive report probabilities. Applying the sum rule to each definite arm $i$ yields $e_i-d_i=1-d$.

Why must $d\le1$? For any two sites an excitation can be sent to a third. The first two then have their joint vacuum input and cannot both fire. Thus on vacuum at most one report occurs, and $1-d$ is precisely the vacuum silence probability. We have proved

$$
P(\text{only }i\mid x)=d_i+(1-d)x_i,\qquad
P(\text{no or multiple reports}\mid x)=0 .
$$

Every nonnegative $d_i$ with $d\le1$ is possible. A shared instruction, independent of the signal, selects a preset port $i$ with probability $d_i$ or ordinary local occupation measurement with the remaining probability. It needs no contact between sites after preparation. It prescribes a record only, with no implication about action. Matching reference rates $m_i(p)=p_i$ further require $d_i=dp_i$. This gives the same **rates** as [54X](thirdport-proof.md) with $b=d$ but says nothing about the outgoing coherence. Without a vacuum run, every such $d$ is compatible with the reference table.

### Imperfect reference

Let $V=E_{\rm vac}[(N-1)_+]$, $\epsilon=E_\psi[(N-1)^2]$, and $k=(2/\mu-1)/\min p_i$ from 54Y. Let $W_x$ keep all nonblank vacuum records, even multiples, and put the vacuum blank mass $v_0$ on singletons according to $x$. Then for the full observed pattern $P_x$,

$$
\operatorname{TV}(P_x,W_x)\le\min(1,\,2k\epsilon+2V).
$$

Indeed $R_i=d+e_i-d_i-1$ is the mean total minus one at input arm $i$. It satisfies $|R_i|\le k\epsilon$ by the integer score. Since $d=1-v_0+V$, the difference of site marginals is $x_i(R_i-V)$, with summed absolute value at most $k\epsilon+V$. To turn marginal discrepancies into pattern discrepancies, account for vacuum and multiple records separately. Each distribution adds at most its silence probability plus $E[(N+1)\mathbf1_{N\ge2}]$ to the summed absolute difference. For $P_x$ this is at most $3k\epsilon$ by 54Y. For $W_x$ it is at most $3V$. Divide by two. In addition, $V\le(2/\mu-1)\epsilon/s$ with $s=\min_{i\ne j}(1-p_i-p_j)>0$. Each vacuum pair coincidence occurs with the same probability on every definite input outside that pair. Sum the pair probabilities with those input weights, use $\binom N2\le(N-1)^2$ on integers, and apply the 54Y incoherent bound. Direct observation of $V$ is often easier.

### A simpler special case

If the vacuum is exactly silent, a definite arm can trigger only its own site. Every multiple-report effect therefore has zero diagonal on the one-excitation subspace and vanishes there by positivity. This works even for two arms. The singleton probabilities are $e_i x_i$, silence is the remainder, and the worst total variation from ideal occupation measurement is $\max_i(1-e_i)\le\epsilon/\min p_i$. A dead weakest site attains the ratio. With vacuum activity the unrestricted two-site result fails by [54W](armexchange.md). A globally coordinated reader can also preserve the reference, remain silent on vacuum and give a false report on another input.

[53I](isolatedport-proof.md) uses a different route with a complete mixing-matrix description and exhaustive outputs across settings. Here we assume the one-excitation quantum model, derive exhaustiveness on other probes from a single calibration, and use a true empty input to identify the offset. Neither calculation derives the quantum norm rule from dynamics.
