# Stationary flows with coherent labels

[Reader](levelcycle.md) · [Checks](levelcycle-check.md) · [Literature and protocol](levelcycle-protocol.md)

Use the [54O transfer task](thirds-proof.md) with total shared energy six ticks. The resource is pure, with Schmidt labels on the two sides at complementary energies $k,6-k$. One label at each end, two at every interior level, equal weights within each level. A two-tick source and a one-photon energy of three allow vacuum moves $k\to k+2$ and photon moves $k\to k-1$. No other moves in this construction.

### Stationary diagonal data

Let $v_k$ be the vacuum weight leaving $k$, zero outside the active range. Across the cut below $k$ the only downward move starts at $k$, whereas upward moves start at $k-1,k-2$. The downward photon weight is therefore $f_k=v_{k-1}+v_{k-2}$. Both initial and final source mass equal $p_k=v_k+f_k$. In units of $1/18$ take

$$
v=(1,1,2,1,1,0,0),\qquad f=(0,1,2,3,3,2,1),\qquad p=(1,2,4,4,4,2,1).
$$

If the occupied ranks are $g_k$, the [two rank bounds](thirds-proof.md) are $2v_k g_k\le p_k g_{k+2}$ and $2v_k g_{k+2}\le p_{k+2}g_k$. They use uniform weights within levels. A single state at every energy fails at the bottom, where $v_0=p_0>0$. More generally, no photon can be emitted there, so the receiving source level must contain room for the original lowest block times the entire logical dimension. Multiplicity two is minimal for this qubit scheme in the sense of maximum multiplicity. The size of the full reserve is a separate objective.

### Coherent completion

Use the [two product marginal criterion](commonstore-proof.md). Write a real amplitude array with indices $i,a,b,m$ for the Bell reference, final source index, receiver label paired with the initial source, and field mode. In this section square amplitudes are still in units of $1/18$. Sum the following arrays and divide all entries by $\sqrt{18}$.

For vacuum at $k=0$ put amplitude $1/\sqrt2$ on $a=i$ and the unique $b$. Use the transpose at $k=4$. At $k=1,2,3$ use amplitude $\sqrt{v_k/2}$ when $a=b=i$. Indices are local to their energy. Each pair reduction is diagonal apart from the two end moves, where a Bell projector appears on the larger side.

For photons take $m=0,1,2$ within the one-photon sector. At $k=1$ use $b=1-i,m=i$, the unique $a$, amplitude $1/\sqrt2$. At $k=2$ use $b=1-i$, both $a$, $m=i\oplus a$, amplitude $1/\sqrt2$. At $k=3$ use the matrices with rows $b$ and columns $m$ given by

$$
Z_{01}=\begin{pmatrix}0&0&1/2\\ \sqrt3/2&0&0\end{pmatrix},\quad
Z_{10}=\begin{pmatrix}0&\sqrt3/2&0\\0&0&1/2\end{pmatrix},\quad
Z_{00}=-Z_{11}=\tfrac12\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}.
$$

For $k=4,5,6$ transpose the $a,b$ labels of the $k=3,2,1$ photon moves respectively, reflecting the levels about the center.

Check the difficult $k=3$ move. The Gram matrix over $(i,a)$ is $I-|\Phi\rangle\langle\Phi|$ with $\Phi=(|00\rangle+|11\rangle)/\sqrt2$. This adds to the vacuum arrival from zero to give $I$. The Gram matrix over $(i,b)$ is diagonal with entries $(1/2,1,1,1/2)$ since $Z_{00} Z_{10}^{T}+Z_{01}Z_{11}^{T}=0$. The outgoing vacuum adds the missing halves. At $k=1,2$ the outgoing photon fills the opposite $b$ and incoming photon reductions on the lower level are uniform by the two mode labels. Reflection gives the other half. Different edges in the same field sector cannot cause cross terms since each has a different initial and final energy. Both full pair marginals are the required products.

As in [54N](smallerstep-proof.md), dividing the input and output columns by their Schmidt amplitudes and multiplying by $\sqrt2$ constructs the two energy-preserving maps. Their contraction returns the original pure shared state and the logical qubit on every input. The argument composes, with fresh two-tick supplies and receipt registers per use. It does not supply those stores or derive a click law.

### An energy-blind failure

Reverse the sign on $Z_{11}$ to positive. The pair Gram matrix now adds its off-diagonal terms to the Bell projector instead of cancelling. The normalized product test fails by $1/18$, while all absolute energies and paths agree. This altered array is a failed candidate for the required maps. A physical phase intervention on the intact device is described in the checks.
