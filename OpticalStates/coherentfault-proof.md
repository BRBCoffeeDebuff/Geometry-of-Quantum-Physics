# From optical verification to every coherent input

[Picture](coherentfault.md) · [Precedents](coherentfault-protocol.md) · [Checks and data](coherentfault-check.md)

## 1. Uniform claim

Use the [46N quantum model](arcaddress-proof.md) and the [46O pooled Choi failure](crowding-proof.md) $e=(e_0+\mathbb E_r e_r)/2$. Here $\mathbb E_r$ averages active rows. Use binary delays, with at least $bd$ zeros and $bd$ ones among named paths in **each** row, $b>0$. Each pair of labels including spill differs on at least a fraction $\rho>0$ of rows. These are classical array checks.

On the simplex including spill use distance $\|x-y\|_1/2$. Let $\eta$ be the supremum, over input states, of the transport distance with this cost between the joint spectral law of the energy fractions at storage and the ideal law supported on the named vertices with weights the input path populations. By the usual Kantorovich–Rubinstein duality on a compact metric space,
$$
 \eta=\sup_f\|B-B_*\|,\qquad
 F=f(X),\quad B=V^\dagger F V,\quad B_*=\mathrm{diag}(f(e_j)).
$$
Take real 1-Lipschitz $f$ with $0\le f\le1$, possible by subtracting a constant. Here $e_j$ in the argument of $f$ denotes a simplex vertex. Elsewhere $e_r$ is a failure. The norm without subscript is the operator norm.

**Result.** $\eta\le K\sqrt{de}$ with $K$ bounded independently of $d$ for fixed $b,\rho$. The order cannot improve for this trial. This controls all input energy distributions. It does not certify exact support, state update, phase inside energy degeneracies or a channel norm with ancillary inputs.

Such arrays need only $O(\log d)$ rows. Independently permute $\lfloor d/2\rfloor$ ones and the remaining zeros each row. Every bit has probability at least $1/3$ of separating a label from spill and a pair of distinct named labels differs with probability at least $1/2$. A Hoeffding bound and union bound give failure probability at most $\binom{d+1}2\exp(-m/18)$ for minimum distance below $1/6$ in $m$ rows. The logarithm is necessary for distinct columns. The numerical arrays have their own checked distances.

## 2. A compression identity

Purify all records as in 46N. Write $A=WV$, $A_r=WU_r V$, $D=D_r$. The corresponding ideal optical isometries are $J_0|j\rangle=|j\rangle f_0$ and $J_r|j\rangle=D|j\rangle f_r$ for unit environment vectors chosen by Choi success projection. Write $a_r=\sqrt{2 e_r}$, $t_r=\sqrt d(a_0+a_r)$. With subscript F denoting Frobenius norm, the projection estimate gives
$$
 \|A-J_0\|_{\rm F}\le\sqrt d a_0,\quad
 \|A_r-J_r\|_{\rm F}\le\sqrt d a_r,\quad
 A^\dagger A_r=gD+E,\quad \|E\|_{\rm F}\le t_r,
$$
where $g=\langle f_0|f_r\rangle$. Each endpoint group contains a diagonal entry of $E$ of modulus at most $t_r/\sqrt{bd}$. Since $\Re z+\Im z\ge1$ for each diagonal entry $z$ of $A^\dagger A_r$, the two endpoint inequalities imply
$$
 |1-g|\le 1-\Re g+|\Im g|\le u_r=\sqrt{2/b}(a_0+a_r).
$$
Thus $C_r=A_r-AD$ is a sum of a matrix of Frobenius norm at most $t_r$ and $J_r-J_0D$ of operator norm at most $\sqrt{2u_r}$. **Keeping these errors separate matters.** The environment can move identically on many paths.

Put $M=W F W^\dagger$. Since the actual phase commutes with all fractions,
$$
 A^\dagger M A=A_r^\dagger M A_r=B,\qquad K_i=M A_i-A_i B,\quad A_0=A.
$$
We have $\|K_i\|\le1$ by orthogonal projection. More usefully
$$
 \|K_i\|^2=\|V^\dagger F^2 V-B^2\|\le 4\eta .
$$
Indeed $f^2$ is 2-Lipschitz and $\|B^2-B_*^2\|\le2\eta$. This is the compression noise estimate related to [earlier commutator bounds](coherentfault-protocol.md).

Expand $H_r=B-D^\dagger B D=C_r^\dagger M A_r+D^\dagger A^\dagger M C_r$. Substitute $M A_i=A_i B+K_i$. The result is the exact identity
$$
 gH_r=C_r^\dagger K_r+D^\dagger K_0^\dagger C_r+D^\dagger(BE-EB). \tag{1}
$$
No division by $g$ is required. Add $(1-g)H_r$ to both sides and use $\|H_r\|\le1$. It follows that $H_r$ is a sum of two errors with respective bounds
$$
 \text{Frobenius}\ \le4t_r,\qquad
 \text{operator}\ \le u_r+4\sqrt{2u_r\eta}. \tag{2}
$$
For the first, use $\|K_i\|\le1$ on the two small Frobenius terms and $\|B\|\le1$ on the commutator. For the second use $\|K_i\|\le2\sqrt\eta$ on the common environment term.

## 3. Removing the off-diagonal entries

Let $S_r$ be diagonal with signs $(-1)^{c_{rj}}$. Define $T(Z)=\mathbb E_r(Z+S_r Z S_r)/2$. This is operator-norm contractive. It multiplies entry $ij$ by one minus the relative Hamming distance of those two columns. It fixes the diagonal. Because $D$ has phases 1 and $i$,
$$
 (I-T)B=\tfrac12\mathbb E_r(H_r-D H_r D^\dagger).
$$
Hence (2) holds for this left side with $t_r,u_r$ replaced by the bounds $\bar t=2\sqrt{2de}$ and $\bar u=4\sqrt{e/b}$ on their averages. Use concavity of the square root.

Write $P$ for removal of the diagonal. In $PB=\sum_{n\ge0}T^n P(I-T)B$ the Frobenius error sums with factor $1/\rho$. For a term measured only in operator norm, $\|T^n P Z\|\le\min(2,\sqrt d(1-\rho)^n)\|Z\|$ by contractivity and then Frobenius contraction. So the second sum costs at most
$$
 L=2\left\lceil\frac{\log\sqrt d}{-\log(1-\rho)}\right\rceil+1/\rho .
$$
For $\rho=1$ use $L=2$. These are analytical powers of a matrix average. No extra delay is applied.

The diagonal error is at most $\sqrt{8(1+\sqrt2)^2de}/\rho$ by [46O](crowding-proof.md) and the Lipschitz bound on each path. Consequently, with $s=\sqrt{de}$, $u=4/\sqrt{bd}$,
$$
 \eta\le a s+h\sqrt{s\eta},\qquad
 a=\frac{\sqrt8(1+\sqrt2)+8\sqrt2}{\rho}+Lu,\qquad h=4L\sqrt{2u}.
$$
The supremum defining $\eta$ also bounds the right side of (2), so no maximizer is assumed. Solving the quadratic gives
$$
 K=\left(\frac{h+\sqrt{h^2+4a}}{2}\right)^2 .
$$
At $e=0$ the inequality directly gives $\eta=0$. At fixed balance and separation both $L/\sqrt d$ and $L/d^{1/4}$ are bounded. This is why the logarithm from sparse phase averaging does not survive in the asymptotic trial cost.

## 4. Two adversaries

A single deterministic split of fraction $w$ into spill on path 1, keeping orthogonal tags, has $\eta=w$ and failure at most $\pi^2 w^2/(8d)$ by the one-component formula. This suffices for the matching order.

Here is a purely coherent fault. For even $d$ take the normalized uniform waves $a_1,a_2$ on the first and second halves. Rotate that plane by angle $\theta\in[0,\pi/2]$ and act as identity elsewhere, obtaining a real matrix $R$. Use capture $V=R$ into whole named energy eigenstates and retrieval $R^T$. Each path has mean wrong fraction
$$
 1-\left(1-\frac{2(1-\cos\theta)}d\right)^2.
$$
Yet $\eta=\sin\theta$. Both laws are supported on vertices, so transport equals total variation. Grouping the first half gives the lower bound from the norm of the difference of the corresponding rank-one projections on the rotated plane. For any pure input $\psi$, the real part of $\langle\psi|R|\psi\rangle$ is at least $\cos\theta$. The trace distance between these pure states is at most $\sin\theta$, bounding every measurement and, by convexity, mixed inputs too. At $\theta=\pi/2$ the input $a_1$ is sent entirely to the second half despite arbitrarily small path errors as $d$ grows. A phase-blind return is exact. This is why the worst-case claim needed a separate argument.
