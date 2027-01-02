# Two sharp linear witnesses over all number sectors

[Reader](darkweight.md) · [Checks](darkweight-check.md) · [Literature and protocol](darkweight-protocol.md)

## Marginal click rates

Use [56G's full setup and notation](splitbit-proof.md). Let $F$ denote the Bell fidelity immediately before the final splitter. Define

$$
z=\sqrt{\frac{1-\eta/2}{2-\eta/2}},\qquad
\lambda=\frac{1+z}{1-z}.
$$

For equal $0<\eta\le1$ and independent per-photon loss,

$$
\boxed{\quad F\ge(B-\lambda D)/\eta .\quad}
$$

Here $B,D$ are the unconditional bright and dark click probabilities. This is the **smallest** penalty in this family. One can always replace a negative lower bound by zero. The coefficient runs from $2+\sqrt3$ at perfect detection to a limiting $3+2\sqrt2$ as efficiency tends to zero.

## Why every occupation is covered

Work on the state with the reference restricted to zero or one photon. Total photon number sectors do not interfere in either click observable. For total zero the score vanishes. For total one the operator divided by $\eta$ is the bright projector minus $\lambda$ times the orthogonal dark projector. The first projector is exactly the Bell target.

For total $k\ge2$ use the two-dimensional subspace spanned by $|k,0\rangle,|k-1,1\rangle$. We write $B_k,D_k$ also for the click effects compressed to it. With $h_k=1-(1-\eta)^k$, at least one click has effect $h_k I$ and $B_k+D_k\ge h_k I$. From [56G](splitbit-proof.md),

$$
\|B_k-D_k\|=\eta\sqrt{k}(1-\eta/2)^{k-1}
 \le h_k/\sqrt{k}.
$$

Indeed $h_k/(k\eta)=\int_0^1(1-\eta x)^{k-1}dx\ge(1-\eta/2)^{k-1}$ by convexity. Thus for $k\ge3$ the difference is bounded above by $(B_k+D_k)/\sqrt3$, no greater than $z(B_k+D_k)$.

For $k=2$, direct splitting gives

$$
B_2=\eta\begin{pmatrix}
1-\eta/4 & (1-\eta/2)/\sqrt2\\
(1-\eta/2)/\sqrt2 & 1-\eta/2
\end{pmatrix},\qquad
D_2=\operatorname{diag}(1,-1) B_2\operatorname{diag}(1,-1).
$$

Dividing the off-diagonal coefficient by the geometric mean of the diagonals gives $z$. Equivalently the largest generalized eigenvalue of $(B_2-D_2,B_2+D_2)$ is $z$. Rearranging $B_k-D_k\le z(B_k+D_k)$ gives $B_k\le\lambda D_k$. Sum the blocks. The proof has no tail term.

## A physical equality example and a second choice

Take orthogonal hidden labels $E,G$ and the isometry

$$
\psi=|1,E\rangle,\qquad
\phi=y|2,E\rangle+\sqrt{1-y^2}|0,G\rangle,\qquad
y=\sqrt{(1-\eta/2)/(1-\eta/4)}.
$$

With the protected arm the two-photon component has coordinates proportional to $(y,1)$, exactly the extremal direction. The remaining component is vacuum at both ports. Thus $F=0$, $D>0$ and $B=\lambda D$. Any smaller penalty fails even for a legitimate trace-preserving channel. Classical mixtures with the identity give equality at every fidelity.

If coincidence rates are available, let $A$ be the probability of at least one click, $r=1/\sqrt2$. A second family has the optimal constant

$$
F\ge\frac{B-D-r A}{(1-r)\eta}.
$$

The bound on the difference by $h_k/\sqrt{k}$ already proves this. For $k=1$ the bright eigenvalue is one after normalization and the dark eigenvalue negative. Taking $y=1$ in the example gives equality at fidelity zero, so the coefficient $r$ cannot be smaller. At fixed efficiency either statistic can be stronger. In the first equality example the second inequality is strict for $\eta>0$. In the second example the first is strict. Both inequalities hold at the population level. Two estimates selected after sampling require simultaneous errors.

If the bypass restriction fails, two photons in the bright output are possible with unit probability. They give $B/\eta=2-\eta$ and no dark clicks with zero fidelity to the one-photon state. At exactly zero efficiency no information remains.
