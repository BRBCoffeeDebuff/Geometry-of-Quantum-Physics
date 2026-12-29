# 41K · Exact selection and a fidelity threshold

[Reader](whichwave.md) · [Literature](whichwave-protocol.md) · [Checks](whichwave-check.md)

## 1. The state equation

Use finitely many fixed streams on the open line, a filled negative-frequency reference and density oscillators at positive angular frequency $k$. Allow arbitrary number-conserving implementable one-body unitaries, including nonlocal operations. Their pure outputs are Slater determinants in the filled representation. We seek the **entire** normalized state of one neutral quantum with amplitudes $g_a(k)$, $\sum_a\int |g_a(k)|^2dk=1$, on the reference. There are no later measurements of discarded streams in this definition.

In particle and vacancy coordinates $l,r>0$ this wave is the one-pair state
$$
 K_{ab}(l,r)=\delta_{ab}\frac{g_a(l+r)}{\sqrt{l+r}} .
$$
Indeed the current creation operator at $k$ raises a particle across the edge with every possible division $0<l<k$, and the normalization is $1/\sqrt k$. Changing variables shows $\|K\|_F=1$. This is the isometry used in [41B](wavecount-proof.md).

In any exact one-pair state the off-diagonal block of the one-body occupation matrix vanishes. Such a matrix element changes the particle count above the edge. Its positive-frequency block is $KK^\dagger$. For a Slater state the one-body occupation matrix is a projection, so $KK^\dagger$ must itself be a projection of trace one. Hence $K$ has rank one. Conversely a rank-one normalized kernel is a single replacement. Swapping that occupied orbital with the corresponding empty orbital prepares the exact state.

## 2. What rank one means on a time line

The direct sum over streams can have just one nonzero block. Within it write $g(l+r)/\sqrt{l+r}=f(l)h(r)$ with unit factors. Shifting either argument by any $s\ge0$ has the same effect. Thus in $L^2$ the left translations satisfy
$$
 (T_s f)\otimes h=f\otimes(T_s h),\qquad T_s f(x)=f(x+s).
$$
Taking partial inner products forces both translations to be the original factors times a common scalar $c(s)$. The continuous semigroup law with $c(0)=1$ gives $c(s)=e^{-\lambda s}$, including nonvanishing by subdivision. Square-integrability forces $\Re\lambda>0$. Equivalently the weak derivatives satisfy $f'=-\lambda f$ and $h'=-\lambda h$. Therefore in exactly one channel
$$
 \boxed{g(k)=e^{i\phi}\,2\tau\sqrt k\,e^{-(\tau-it_0)k},\qquad
 \tau>0,\quad t_0\in\mathbb R.}
$$
The normalized orbital intensity in time is $\tau/[\pi((t-t_0)^2+\tau^2)]$. The mean wave energy is $\hbar/\tau$. Both follow from elementary exponential integrals. This is the rank-one case of the [classical Hankel classification](whichwave-protocol.md). It does not use a minimum of harmonic extension energy. It uses an exactly pure one-wave output and a number-conserving free preparation.

A channel frame is part of the definition of a density. Arbitrary superposition of two distinct diagonal channel densities gives at least two nonzero blocks. An off-diagonal fermion current obtained by changing the definition of the measured density is a different observable.

## 3. Which projection is being optimized?

Let $\sigma_j$ be the singular values of $K$ in decreasing order, with $\sum\sigma_j^2=1$. The best fidelity, meaning squared overlap, of a single replacement is $\sigma_1^2$. General Slater states can also contain vacuum and several replacements.

Use canonical occupied-empty rotations as in [40Z](quiet-proof.md). For zero total charge their replacement angles are $\theta_j\in[0,\pi/2]$. Full swaps are allowed and $\sum\sin^2\theta_j<\infty$. This decomposition follows by diagonalizing the compact positive-frequency occupation block of the Slater projector. For each eigenvalue strictly between zero and one the off-diagonal block supplies its normalized occupied partner by the projector equation. Fully occupied added modes pair with empty original modes by zero charge. Nonzero total charge is orthogonal to this target.

The one-replacement component of this state has singular coefficients
$$
 u_j=\sin\theta_j\prod_{k\ne j}\cos\theta_k .
$$
Each term chooses the replacement in just one rotation. The singular-value trace inequality bounds its overlap with $K$ by the sum of the paired products in decreasing order. Alignment of the two orbital frames saturates this bound, including the phases. Thus the supremum is
$$
 F_{\rm free}=\sup_{\theta}\left(\sum_j\sigma_j u_j\right)^2.
$$
Reordering the angles allows arbitrary pairing. One can take finite rotations and then a limit, since the tails of the replacement probabilities are summable and the target is Hilbert–Schmidt. For finite-rank targets, rotations outside the target can only multiply useful terms by cosines. This is precisely the known weighted W-state product overlap problem after the singular directions are chosen.

## 4. A useful dividing line

For every normalized target,
$$
 \sigma_1^2\le F_{\rm free}\le\max\{\sigma_1^2,1/2\}.
$$
For the upper bound first separate an index $i$ and write $a=\prod_{k\ne i}\cos\theta_k$. Then $u_i=a\sin\theta_i$ and $\sum_{j\ne i}u_j^2\le(1-a^2)\cos^2\theta_i$. The latter keeps only single replacements among all nonempty events in the other slots. Cauchy–Schwarz bounds the squared overlap by
$$
 \sigma_i^2 a^2+(1-\sigma_i^2)(1-a^2).
$$
This proves the result when $\sigma_1^2\ge1/2$. If all weights are at most $1/2$ in square, consider two cases.

* Some $u_i^2$ exceeds half $\sum u_j^2$. The scalar bound $\sigma_i u_i+\sqrt{1-\sigma_i^2}\sqrt{\sum_{j\ne i}u_j^2}$ is maximal on $0\le\sigma_i\le1/\sqrt2$ at $1/\sqrt2$. The preceding estimate at that weight gives squared overlap at most $1/2$.
* Otherwise let $t_i=\tan^2\theta_i$ and $T=\sum t_i$. No $t_i$ exceeds $T/2$. Then $\sum u_i^2=T/\prod(1+t_i)\le T/(1+T/2)^2\le1/2$. For the product bound, concentrate the mass in two entries of size $T/2$ by concavity of $\log(1+t)$. Zero or full swaps follow by continuity.

Thus above half fidelity, unrestricted free control cannot improve on one replacement. This agrees with the [weighted W-state classification](whichwave-protocol.md). A general target of several bosons would require another calculation.

## 5. A family with a visible failure of single-replacement optimality

At a fixed width $\tau$ consider
$$
 g_n(k)=2\tau\sqrt{k/n}\,e^{-\tau k} L_{n-1}^{(1)}(2\tau k),\qquad n\ge1 .
$$
Use orthonormal functions $e_j(l)=\sqrt{2\tau}e^{-\tau l}L_j(2\tau l)$. Multiplying the ordinary Laguerre generating functions gives
$L_{n-1}^{(1)}(x+y)=\sum_{j=0}^{n-1} L_j(x)L_{n-1-j}(y)$.
Hence $K_n=n^{-1/2}\sum_{j=0}^{n-1} e_j\otimes e_{n-1-j}$. Every index $n$ describes one quantum with a different shape. The singular weights are exactly equal. A common translation multiplies both factors by unit phases, preserving them.

One replacement reaches $1/n$. For $n\ge2$ the optimized fidelity is
$$
 F_{\rm free}=(1-1/n)^{n-1}.
$$
For completeness set $x_i=\tan\theta_i$. The overlap amplitude is $\sum x_i/\sqrt{n\prod(1+x_i^2)}$. At an interior maximum each positive $x_i$ satisfies $x_i+1/x_i=\sum x_j$. Two distinct values would be reciprocal. Taking one of each already accounts for the full sum, impossible for $n>2$. Thus $x_i=1/\sqrt{n-1}$, realized by replacing with probability $1/n$ in each slot. At a zero angle away from a full swap increasing that angle improves the overlap to first order. A full swap gives at most $1/n$ fidelity. At $n=2$ Cauchy–Schwarz gives $1/2$, at $n=1$ use the exact swap. This recovers [Zhang and Mauser's Eq. (62)](https://arxiv.org/pdf/1510.05634#page=7) at $n=3$.

The gain at large $n$ is substantial but stops at a limit $1/e$. Every target here is a single bosonic number state. It is the restricted source that misses it. No cost or bandwidth bound on that source was used.
