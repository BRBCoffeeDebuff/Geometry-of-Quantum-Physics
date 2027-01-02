# A finite energy window constrains every prefix

[Reader](energywalk.md) · [Checks](energywalk-check.md) · [Literature and protocol](energywalk-protocol.md)

### Hypotheses

There are $m$ distinguishable arrival slots. In each, one known input excitation at the carrier becomes one outgoing excitation with tone change $j$ in units $\hbar\Omega$ and internal label $u$. Use the same prescribed unit amplitude vector $x_{ju}$ and $p_j=\sum_u|x_{ju}|^2$ at each slot. These discrete units, quantum amplitudes and Born readout are premises. The ideal train is $x^{\otimes m}$ averaged over a **single** common uniform phase linear in frequency. This keeps all coherence between histories with equal total shift. A fresh time randomization per slot would be different.

The only available store has consecutive levels $0,\ldots,J+H$, initially $J$. Slots interact in order, previously emitted pulses never return, each interaction conserves energy, and other accessible memory has zero energy. No hidden source of energy, loss port or bypass. Include the carrier among the physically available modes, allowing the input to pass unchanged. We optimize over sector unitaries which can depend on the slot index. A counter with $m+1$ degenerate states implements this by one repeated unitary controlled by the counter followed by its cyclic advance. This uses advance knowledge of the duration and memory, and says nothing about reset. We also give a single rule needing neither.

### The path boundary

Let $S_i$ be the sum of the first $i$ tone changes. Conservation forces the store level to be $J-S_i$. The projection $G$ on histories with $-H\le S_i\le J$ **at every step** supports every feasible output, regardless of other internal memory. This follows by expanding the slot isometries in the energy basis. The same argument holds for coherent superpositions. A prefix with a forbidden sum has zero amplitude.

For the ideal state $\rho$, let $a_k$ and $b_k$ be the probabilities to end at total $k$ with all prefixes allowed or with some prefix forbidden respectively. Include forbidden endpoints in $b$. Write $p^{(m)}_k=a_k+b_k$, $s=\sum a_k$. Compute $a$ by starting at zero and applying the substochastic matrix $K_{ij}=p_{j-i}$ on $[-H,J]$. Compute the unbounded law separately by convolution. Then $s=\operatorname{Tr}G\rho$. Nonzero probability for any nonzero step implies $s\to0$ at fixed finite edges. A sufficiently long run of that step always exits, and disjoint groups of ideal steps are independent.

### A construction that keeps all trials

For any desired endpoint masses $q_k$ supported on $a_k>0$ with sum one, use $h_0(k)=q_k/a_k$ there, zero elsewhere. Set $h_t=K h_{t-1}$. With $t$ slots left and current sum $i$, apply the normalized amplitudes
$$x_{ju}\sqrt{\frac{h_{t-1}(i+j)}{h_t(i)}}$$
on allowed steps and change the store to $J-i-j$. Use identity on unused source vectors with zero denominator. The norm is one by recursion. The distinct source levels lie in orthogonal energy sectors, so each column extends to a unitary. On the arrival slot the new photon is at the original carrier before this map. The product telescopes because $h_m(0)=1$. Tracing the final store leaves in each occupied sector the normalized projection of the ideal sector wave onto $G$ with weight $q_k$. This is a direct sequential preparation, with no rejected realizations. It is a discrete version of the [endpoint change of measure](energywalk-protocol.md).

### What the best meter can tell apart

1. **Complete frequency history.** Minimum total variation is $1-s$. This is the probability of the forbidden event. The preparation with $q=a/s$ attains it. Even a single fixed interaction works simultaneously for every length. At sum $i$ multiply every allowed amplitude by $1/\sqrt{\sum_l K_{il}}$. Use unchanged input on a zero row. Each ideal allowed path now has at least its original probability, proving equality. No duration information is used. Comparing only the final energy misses the returned mass $\sum_{-H\le k\le J}b_k$. For the nine tones every in-range reachable endpoint admits an entirely allowed path by using steps toward it and waits. Thus the endpoint-only floor is the probability outside the interval, also attainable by a suitable endpoint law.
2. **Squared fidelity** $F=(\operatorname{Tr}\sqrt{\sqrt\rho\,\sigma\sqrt\rho})^2$. Its maximum is $s$. Measuring $G$ gives the upper bound by monotonicity of fidelity. The projected preparation with $q=a/s$ gives $(\sum_k\sqrt{a_k q_k})^2=s$.
3. **Trace distance.** For the optimum over all outputs $\sigma$, write $D=\tfrac12\|\rho-\sigma\|_1$. Then
$$
D_{\min}=\tfrac12\min_q\sum_k\sqrt{(q_k-a_k+b_k)^2+4a_kb_k}.
$$
This is the greatest acceptance difference available to a fully coherent train measurement against the closest model. To see the reduction, average over total energy, leaving the target invariant. In sector $k$ the ideal vector has components of lengths $\sqrt{a_k},\sqrt{b_k}$ in the allowed and forbidden spaces. Pinch onto their span and its complement. The target is unchanged. The feasible state can occupy only the first of the two directions inside the span. Write its mass there as $q_k$. The trace norm of the difference on the span is the displayed radical by the two eigenvalues, with remaining comparison mass contributing its trace. Move that remaining mass to any occupied good direction. This costs at most the mass moved by the triangle inequality. Therefore we can use $q$ as in the construction, which also proves achievability. This proof needs no restriction on internal labels. The distinguishing projector can itself commute with total energy.

When some $a_k b_k>0$, the minimizer has
$$q_k=\max(0,a_k-b_k+z\sqrt{a_k b_k}),\qquad \sum_k q_k=1.$$
A nonnegative finite $z$ exists since the sum starts below one and diverges. For positive mixed blocks the common derivative of the radical is $z/\sqrt{z^2+4}$, the derivative at a clipped zero is at least this value, and $b=0$ gives the kink at $q=a$. These are the sufficient convex optimality conditions. When every product vanishes use $q=a/s$. For $s=0$ all errors are maximal and all fidelities zero. The constant zero-shift preparation has no obstruction.

### A two-slot failure

Use probabilities $(1,2,1)/4$ for $-1,0,1$ with $(J,H)=(0,1)$. The endpoint masses on $-1,0$ are $a=(4,5)/16$ and $b=(0,1)/16$ within the window. The path $(+1,-1)$ returns illegally. The ordinary frequency distance is $7/16$, with squared fidelity at most $9/16$. Normalized projection uses $q=(4,5)/9$. Trace distance instead prefers $q=(1,3)/4$, lowering the error from .49178 to .47391. A meter coherent across equal-total histories can detect a mismatch that no frequency list identifies. Supplying an extra store or allowing earlier photons to return invalidates the prefix premise.
