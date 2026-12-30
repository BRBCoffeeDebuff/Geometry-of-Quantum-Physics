# A phase area can require a transfer error

[Guide](twopay.md) · [Prior work](twopay-protocol.md) · [Numerical audit](twopay-check.md)

## Two observations on different preparations

Use [48G](finitering-proof.md). Write $n=j-J_z$ for the receiver occupation. Pick the mixer $W=U$ or $V$ after preparing the same input state $\rho$. For setting $W$ let $x_W$ be a target increase of $n$ in excitation units. Physical energy is this amount times $\hbar\Omega$ and action at that frequency is the amount times $\hbar$. The generator changes only the distribution of the fixed total.

* **Coherent comparison.** Put the phase $e^{ihn}$ after $W$ on one path and $e^{ih(n+x_W)}$ before $W$ on the other. The dark-port probability is a quarter of the expected squared vector difference. Divide by $h^2/4$ and take $h\to0$ at fixed finite $N$. The result is $\operatorname{Tr}\rho D_W^2$, where $D_W=W^\dagger nW-n-x_W$. This follows by differentiating the two amplitudes at their common value. Averaging the probabilities at opposite $h$ removes the first-order bias in the quotient. No assignment of a probability to an unobserved pair of energies is needed.
* **Two counts.** Measure $n$ at both ends. The expected squared miss is $\operatorname{Tr}\mathcal D_n(\rho) D_W^2$, where $\mathcal D_n$ removes off-diagonal number entries. Expand on each initial number eigenstate to check. This equals the first protocol on number-diagonal inputs. In general the two preparations entering the mixer differ.

Set $x_U=x,x_V=y$ fixed and $\theta=a_j/\sqrt j,\phi=b_j/\sqrt j$ with $a_j\to a,b_j\to b$ finite and nonzero. For arbitrary common inputs including reductions of entangled states,

$$
\boxed{\lim_{j\to\infty}\min_\rho\operatorname{Tr}\rho(D_U^2+D_V^2)=|ab|.}
$$

The quantity is the **sum** of the two conditional scores, not a joint measurement. Multiplying by $(\hbar\Omega)^2$ gives energy squared. The bound is also a lower bound for two counts, whose minimum may be larger.

## 1 · Fixed targets rule out the equatorial escape

Let $B=D_U=\sin\theta J_x+(1-\cos\theta)J_z-x$ and $C=D_V=\sin\phi J_y+(1-\cos\phi)J_z-y$. Suppose $L=\langle B^2+C^2\rangle$ stays bounded. Then $\langle J_x^2+J_y^2\rangle=O(j)$, by the triangle inequality in the state norm, since $(1-\cos\theta)J_z$ is bounded and $|\sin\theta|$ has order $1/\sqrt j$, and likewise for $\phi$. Thus $Z=J_z/j$ has $\langle Z^2\rangle=1-O(1/j)$ by the spin Casimir. A broad superposition near the two poles is still possible, including $\langle Z\rangle=0$. A bound using only the expected commutator could miss everything.

Use $Z$ between the two errors. Since $\|Z\|\le1$, Cauchy–Schwarz gives

$$
L\ge |\langle BZC-CZB\rangle|
\ge |\langle Z[B,C]\rangle|-\sqrt{2L}\,\max(\|[B,Z]\|,\|[C,Z]\|).
$$

The last two norms are $O(j^{-1/2})$. Moreover

$$
[B,C]/i=\sin\theta\sin\phi J_z
-\sin\theta(1-\cos\phi)J_y-(1-\cos\theta)\sin\phi J_x
=ab Z+o(1)
$$

in operator norm. Hence $L\ge |ab|\langle Z^2\rangle-o(1)$. This proves the liminf, by restriction to any bounded subsequence. The extra factor $Z$ prevents opposite poles from cancelling. This is a fixed-target question, distinct from minimizing two variances with centers unconstrained as in [planar squeezing](finitering.md).

## 2 · Sharpness

Near the full store, identify $k=j-J_z$ with oscillator count. On finite number superpositions $B,C$ converge on vectors to

$$
aQ+a^2/2-x,\qquad bP+b^2/2-y,\qquad [Q,P]=i .
$$

This follows from the ladder matrix elements as in [48H](latitude-proof.md). Choose a displaced minimum-uncertainty Gaussian with means $(x-a^2/2)/a,(y-b^2/2)/b$ and variances $|b/a|/2,|a/b|/2$. Its two squared misses add to $|ab|$. Truncating this fixed oscillator state in number approximates both quadrature norms, since it has finite mean excitation. Take a fixed truncation first, then grow the spin, then increase the cutoff. This also bounds the minimum from above. If only one rotation acts, its difference operator is a scaled spin projection shifted by the target, with level spacing $2|\sin(\theta/2)|$ and diverging range. With zero target on the idle path the limiting minimum is then zero.

## 3 · What two actual counts give

For an initial $J_z$ eigenvalue $m$, the $U$ score is exactly

$$
[(1-\cos\theta)m-x]^2+\frac{\sin^2\theta}{2}\,[j(j+1)-m^2],
$$

and analogously for $V$. The sum is a concave quadratic in $m$ for sufficiently large $j$, so a minimum is at a pole. The limiting two-count minimum is

$$
(a^2+b^2)/2+
\min_{\eta=\pm1}\{(\eta a^2/2-x)^2+(\eta b^2/2-y)^2\}.
$$

For $a=b=\sqrt2$ and both targets one, both procedures have minimum tending to two. At the [half-turn settings](turnerase.md) the coherent sum tends to $\pi$, while the least two-count sum tends to $\pi+2(\pi/2-1)^2$. An initial number measurement has a cost here. These lower bounds concern second moments. They cannot by themselves exclude rare arbitrarily large misses concealing a high probability of one exact transfer.

## 4 · A calibration that fails to select a single amount

Take a filled store and $\sin^2(\theta/2)=\sin^2(\phi/2)=1/N$. Either setting transfers one on average at every $N$. The final receiver count has the binomial law with parameters $N,1/N$, so its variance is $1-1/N$ and its probability of exactly one tends to $e^{-1}$. The order phase at the pole encodes the product of the two rotation strengths. For equal strengths its unwrapped magnitude is twice the limiting mean transfer. This relation requires the pole and equal couplings. The uncertainty cost sees the unwrapped area while the [correction condition](latitude.md) sees its phase modulo a turn. Neither supplies a deterministic unit or a reason for the underlying action scale.
