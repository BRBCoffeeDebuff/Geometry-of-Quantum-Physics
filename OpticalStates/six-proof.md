# 41M · An unconditional test in four frames

[Picture](six.md) · [Originality screen](six-protocol.md) · [Checks](six-check.md)

## Register and target

Use the three orthonormal particle orbitals and three vacancy orbitals of [41K](whichwave-proof.md). Reverse one ordering and absorb the known phases to diagonalize the third Laguerre wave. Denote lower and upper annihilators by $h_i,p_i$. The reference $|R\rangle$ fills all three lower orbitals and empties the uppers. The nine orthonormal states $p_i^\dagger h_j|R\rangle$ span the sector with one upper and two lower particles. Write their amplitudes as a matrix $K$ with particle row and vacancy column. The target is

$$
 |W\rangle=3^{-1/2}\sum_i p_i^\dagger h_i|R\rangle,\qquad K_W=I/\sqrt3.
$$

Trace out everything else. Compress the resulting density operator to the nine-dimensional sector **without normalizing**, obtaining $X$. Put $L=\mathrm{tr}\,X$ and $F=\langle W|X|W\rangle$. A source in our null class is a mixture of number-conserving Slater preparations from a filled reference, with auxiliary modes allowed. Restricted to the register, each component obeys Wick's rule with correlation matrix $0\le C\le I$. Diagonalize $C$. The occupation products in its eigenbasis factor, and matrix elements between different occupations vanish by Wick's rule. Thus the reduced state is a mixture of local determinants with independent Bernoulli occupations in that basis. This is the [free subsystem construction](six-protocol.md). The argument also holds for a filled sea specified by its finite correlations. Anomalous pairing and an initially correlated resource lie outside this null.

## Geometry of the settings

Use $I$ and three frames

$$
 U^{(b)}_{j\ell}=3^{-1/2}\omega^{b j^2+j\ell},\qquad
 \omega=e^{2\pi i/3},\qquad b,j,\ell=0,1,2.
$$

Within a frame orthogonality follows by summing characters. Between two distinct quadratic frames, square the modulus of the unnormalized overlap and put $j=j'+d$. The sum over $j'$ vanishes unless $2(b-b')d=0\bmod 3$, leaving only $d=0$ with total three. Hence every interframe squared overlap is $1/3$, also true with the identity.

Apply $U^\dagger$ to **both particle triples**, lower and upper, before counting. The vacancy carries the conjugate representation, so up to a common phase $K\mapsto U^\dagger K U$. The successful subspace has projector $P_U$ onto the three vectorized matrices $u_i u_i^\dagger$, for columns $u_i$ of $U$. It contains $W$. Traceless parts in distinct frames are orthogonal since their generator inner products are $|u_i^\dagger v_j|^2-1/3=0$. With $P=|W\rangle\langle W|$, their rank-two projectors $P_U-P$ therefore sum to at most $I_9-P$, with equality for four frames by dimension. For $k$ distinct equally likely frames,

$$
 S_k=\frac1k\sum_U\mathrm{tr}(P_U X)\le\frac{L+(k-1)F}{k},
 \qquad S_4=\frac{L+3F}{4}.
$$

This part is standard two-qutrit verification. In particular $F=(4S_4-L)/3$ is **local** and holds for arbitrary inputs. The sector projection of a free input can itself be entangled, so a product-state bound on the normalized sector alone cannot be used.

## Sharp extension to the free source class

By linearity consider one local determinant. Only total occupation three contributes. Diagonalize the Gram matrix of the lower block of its three occupied columns by a change of occupied basis. The upper Gram matrix is its complement. The columns are thus $\cos\theta_i$ times orthonormal lowers plus $\sin\theta_i$ times orthonormal uppers, in independently chosen frames, $0\le\theta_i\le\pi/2$. Exterior expansion with one replacement gives the singular values of $K$,

$$
 u_i=\sin\theta_i\prod_{j\ne i}\cos\theta_j,\quad
 L=\sum_i u_i^2,\quad 3F=|\mathrm{tr}\,K|^2\le(\sum_i u_i)^2.
$$

In particular the known maximum $F=4/9$ for this determinant problem applies locally ([Zhang and Mauser](six-protocol.md)). A separate bound on $F$ is insufficient to give the sharp score. Set $x_i=\tan\theta_i$ and $D=\prod_i(1+x_i^2)$, so $u_i=x_i/\sqrt D$ away from the endpoints. Substitution shows $S_k\le(k+2)/(3k)$ follows if

$$
 \frac{2(k-1)}{k+2}\sum_{i<j}x_i x_j
 \le 1+\sum_{i<j}(x_i x_j)^2+(x_1x_2x_3)^2.
$$

The coefficient is at most one for $1\le k\le4$. Each of the three products $z=x_ix_j$ satisfies $z-z^2\le1/4$. This proves the inequality, with endpoints by continuity. A single swap aligned with any one tested frame attains it. The four sharp ceilings are $1,2/3,5/9,1/2$.

For the three equal rotations with $\sin^2\theta_i=x$, the one-promotion matrix is proportional to $I$, with $L=F=S_4=3x(1-x)^2$. Its conditional score is exactly one whenever $0<x<1$. At either endpoint the conditional score is undefined. A tensor product with an unobserved orthogonal excitation leaves every local statistic invariant, so even $F=1$ cannot establish whole-wave fidelity.
