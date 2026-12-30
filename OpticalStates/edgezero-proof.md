# Reversal symmetry and a strictly positive error bound

[Reader](edgezero.md) · [Checks](edgezero-check.md) · [Literature and protocol](edgezero-protocol.md)

Take $k\ge1$ identical photons in the [51A direction](tilted-protocol.md). Write $\theta_i$ for $2k$ distinct lines modulo $\pi$, prior $\pi_i>0$, and fair signs. Refine a receiver to amplitude rows with classical sign lists. Write $c$ for one row's angular coefficients indexed from $-k$ to $k$ and $p_j=\sum_{\rm rows}|c_j|^2$ for the available weights. Orthogonality of the different number differences and completeness give this identity and $\sum p_j=1$.

### Exact case

Each nonzero perfect amplitude, multiplied by $z^k$, has $2k$ distinct roots of unit modulus. Its degree is exactly $2k$. For $P$ of that degree the reversed conjugate $z^{2k}\overline{P(1/\bar z)}$ has precisely the same roots. It is proportional to $P$ by a phase, so $|c_j|=|c_{-j}|$. The extreme weights $p_{\pm k}=((1\pm h)/4)^k$ must agree. Hence $h=0$, which suffices by the [pair construction](howmany-proof.md). This step uses [ordinary polynomial reversal](edgezero-protocol.md).

### Stability

For every possible sign list let $t_i$ be its wrong endpoint on line $i$. Write
$$M_{ij}=\sqrt{\pi_i/2}\,e^{ijt_i},\qquad -k\le j\le k,$$
and $\lambda$ for the minimum over the lists of the smallest eigenvalue of $MM^\dagger$. It is strictly positive by the rectangular Vandermonde rank and finiteness. For a row $c$, project it to $c'$ in the kernel of its list's matrix. Total error $e=\sum\|Mc\|^2$ bounds $\sum\|c-c'\|^2\le e/\lambda$. Each projected row has symmetric coefficient magnitudes.

Let $r_j$ be the Euclidean norm of column $j$ across the projected rows and $q_j=\sqrt{p_j}$. The reverse triangle inequality on each column gives $\|q-r\|\le\sqrt{e/\lambda}$. With $J$ here denoting **index reversal only**, $Jr=r$ and $\|q-Jq\|\le2\sqrt{e/\lambda}$. Thus
$$e\ge\frac{\lambda}{2}\left(1-\sum_j\sqrt{p_j p_{-j}}\right).$$

The weights are the $k$-fold convolution of a step with probabilities $(1-h)/4,1/2,(1+h)/4$ on $-1,0,1$. For $|h|<1$ every path ending at $j$ has the same likelihood ratio $((1+h)/(1-h))^j$ to its reflected path. Grouping paths by endpoint preserves the sum of geometric means, so the affinity is $[(1+\sqrt{1-h^2})/2]^k$. Continuity covers the endpoints.

### The order of the bound is sharp

Use the $h=0$ measurement, extended to the entire input space, with the actual source. Any wrong effect annihilates the corresponding balanced input and is bounded by identity. Its probability is at most one minus the squared overlap with that input. Therefore
$$\frac{\lambda}{2}\left[1-\left(\frac{1+\sqrt{1-h^2}}2\right)^k\right]\le e_{\rm best}\le
1-\left(\tfrac12+\tfrac14(\sqrt{1+h}+\sqrt{1-h})\right)^{2k}.$$
For fixed distinct lines these bounds start at $\lambda k h^2/8$ and $k h^2/8$ respectively. This is a quadratic error law up to constants. The lower constant can vanish as questions collide. It is not uniform over lists.
