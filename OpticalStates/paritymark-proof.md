# Two sign questions, a dimension threshold and a sharp leakage bound

[Reader](paritymark.md) · [Checks](paritymark-check.md) · [Literature and protocol](paritymark-protocol.md)

Take the [54B link](tworeadings-proof.md). Use initial and first-edit pairs $(0,0),(6,0),(11,1),(5,1)$. In order they give $(p,q,y)=(1,0,0),(-1,0,0),(0,1,0),(0,-1,0)$. Interpret their two signs $(a,b)$ as $(+,+),(-,-),(+,-),(-,+)$ respectively. The suffix pairs (next edit, final tick) are $(0,0)$ and $(1,11)$ with all other interior settings zero. The two signed means are $fa,fb$ where $f=\cos(\pi/12)$. Their **bias** $B$ is the expected chosen sign times the report under uniform independent choice of pair and question. Here $B=f$. For binary reports the success probability is $(1+B)/2$. For ordinary delay addition both questions read $fa$ and $B=f/2$.

The even and odd mixtures are both zero in the proposed convex state set. That equality is stronger than their indistinguishability by the two readers. It is the premise that a quantum simulation will have to give up.

## Arbitrary quantum dimension

For finite-dimensional receiver states $\rho_{ab}$ and two signed observables $A,B'$ bounded between $-I$ and $I$, define

$$
\rho_+=(\rho_{++}+\rho_{--})/2,\quad
\rho_-=(\rho_{+-}+\rho_{-+})/2,\qquad
D=\tfrac12\|\rho_+-\rho_-\|_1 .
$$

Include accessible common side information in this distance. Then

$$
B=\tfrac18\sum_{a,b}\operatorname{tr}\rho_{ab}(aA+bB')
\le\frac1{\sqrt2}+(1-1/\sqrt2)D.
$$

The zero-leakage endpoint is established [parity-oblivious coding](paritymark-protocol.md). To prove the whole bound it suffices to treat reflections $A^2=B'^2=I$. Each Hermitian contraction is a convex mixture of reflections by randomizing signs in its eigenbasis with the required expectations. The states and $D$ are unchanged.

Set $C=(A+B')/2$, $S=(A-B')/2$. Then $C^2+S^2=I$, $CS=-SC$. Both preserve the eigenspaces of $C^2$. In block $k$ write $C^2=c_k^2I$ and $S^2=s_k^2I$ with nonnegative $c_k,s_k$. Let $p_k,q_k$ be the probabilities for these blocks in the two mixtures. Bounding expectations by block norms,

$$
B\le\tfrac12\sum_k(p_k c_k+q_k s_k).
$$

The shared mass $\min(p_k,q_k)$ has coefficient at most $\sqrt2/2$ since $c_k+s_k\le\sqrt2$. The remaining mass gives at most $\mathrm{TV}(p,q)$ after the factor $1/2$. A measurement cannot increase trace distance, so $\mathrm{TV}(p,q)\le D$. This proves the claim. The finite-dimensional inequality extends to trace-class states by approximating the four states on a common increasing sequence of finite-dimensional subspaces, compressing the bounded readers and taking trace-norm limits.

**Sharpness for the two questions.** With weight $1-D$ use a qubit with Bloch vector $(b,0,a)/\sqrt2$, reading $Z$ or $X$. With weight $D$ use a separate orthogonal sector carrying one of four perfectly distinguishable sign pairs. The first sector has identical parity mixtures and the second has orthogonal ones. The achieved means are exactly the two input signs times the bound. This proves sharpness for the eight means, without claiming the minimum leakage for the entire ten-station table.

At $f$, $D\ge(f-1/\sqrt2)/(1-1/\sqrt2)=0.88366349\ldots$. The best equal-prior mixture test succeeds with probability $(1+D)/2$ by projecting on the positive part of $\rho_+-\rho_-$. This excludes any affine quantum representation of the four preparations that identifies their two centers as a single density matrix. Agreement of the original readers alone does not imply that identification.

## Why three quantum levels fail

For a dimension budget, count the transmitted quantum system without entanglement assistance or another input-dependent carrier. Shared classical randomness independent of both choices cannot increase a linear optimum, by conditioning. For fixed projective binary readers the maximizing states independently select top eigenvectors of $C,-C,S,-S$, respectively. The bias is the sum of the spectral diameters of $C$ and $S$ divided by four.

Each block with $0<c_k,s_k<1$ has even dimension since $S/s_k$ exchanges the two eigenspaces of $C/c_k$. The endpoint blocks have commuting readers and split into one-dimensional sign pairs. For dimension two a nontrivial block gives $(c+s)/2\le1/\sqrt2$. If all blocks are singleton sign pairs, a missing pair scores at most zero, giving at most $1/2$ for dimension two and $3/4$ for three.

A noncommuting three-level realization has one two-dimensional block and a singleton. By relabeling, the singleton has $C=1,S=0$. The optimum is

$$
\max_{c^2+s^2=1,\ c,s\ge0}(1+c+2s)/4=(1+\sqrt5)/4=0.80901699\ldots .
$$

Take $C=cZ,S=sX$ on the block with $(c,s)=(1,2)/\sqrt5$ to attain it. Since $f=0.9659258\ldots$, the full table needs at least four levels at this cut under these communication rules.

## Four levels reproduce the full chain

Use one qubit with Bloch coordinates $(y,0,x)$, initialized and rotated to $(\sin t,0,\cos t)$ using the sum of the first two angles. Add a classical two-valued flag in an orthogonal register recording whether the first interior setting was nonzero. This is a four-dimensional direct sum of two qubit spaces. At the next station, if its own setting and the flag are both nonzero, conjugate the qubit by Pauli $X$ to negate $x$ and retain $y$. Apply the prescribed angular increment. The flag can now be discarded. Continue ordinary rotations and read along the final reference. This is precisely the choice of $p+q$ or $p-q$ on all prepared inputs, and it extends to random mixtures by linearity. The flag distinguishes the two parity mixtures perfectly. It is a history-dependent simulation of the observations, not an affine injection from the proposed three-coordinate state body.

Thus the lower and upper dimensions match. This explicit construction uses conventional quantum dynamics, existing state spaces and the probability rule. It derives no energy scale or fixed payment.
