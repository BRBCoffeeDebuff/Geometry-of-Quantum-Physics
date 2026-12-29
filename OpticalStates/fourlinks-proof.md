# 41R · Why one promotion can be too cheap

[Picture](fourlinks.md) · [Protocol](fourlinks-protocol.md) · [Checks](fourlinks-check.md)

## Statement

Take $r\ge 2$ matched lower and upper fermion orbital pairs. With reference $R$ and promotions $E_i=p_i^\dagger h_i$ as in [41Q](oneangle-proof.md), let

$$
 X=E_1 R,\quad Y=\frac1{\sqrt{r-1}}\sum_{i=2}^r E_i R,\qquad
 W_\theta=X\cos\theta+Y\sin\theta,\qquad 0<\theta<\pi/4 .
$$

Include any finite number of auxiliary orbitals. Keep a fixed global particle number permitting the target. Start at any global Slater determinant. Require only the local target and charge integrated spectral half-width divided by $\hbar$ on the **whole** number sector. Controls may vary in time and contain arbitrary one- and two-body terms preserving particle number. Define

$$
 c_r=\sqrt{\frac{r-1}{\lfloor r^2/4\rfloor}},\qquad
 \lim_{\theta\downarrow0}\frac{T_{\min}(\theta)}{\theta}=\frac1{c_r}.
$$

Here $T_{\min}$ can be read as an infimum. For $r=4$ the ratio tends to $2/\sqrt3$. The lower bound below gives a strict gap also at $\theta=.20$.

## 1. Why every driver sees the same extra links

Use the cost clock of [41O](detour-proof.md) so that the centered instantaneous generator $K$ has norm at most one. Fix any normalized auxiliary vector $\xi$ in the required number sector. Append it to every displayed local state below. For $j=1,\ldots,r-1$ define two normalized states with $j$ promotions. $U_j$ is uniform over configurations with the first pair promoted, $V_j$ uniform over configurations with the first unpromoted. In particular $U_1=X$, $V_1=Y$.

Between these two sets, the only allowed nonzero matrix elements exchange the first promotion with a single other pair. A different change would require more than two substitutions. Let $k_i$ denote the matrix element for exchanging with pair $i$. By the double-substitution rule each $k_i$ is independent of the other occupied pairs. In the orbital order $h_1,p_1,h_2,p_2,\ldots$ the even operators $E_i$ act with positive sign on the encoded configurations. Both substitutions are local, so no auxiliary operator is available in such a term. The identity holds even for correlated $\xi$.

Write $n=r-1$. Each $k_i$ occurs $\binom{n-1}{j-1}$ times between the two uniform sums. Therefore

$$
 \langle V_j|K|U_j\rangle=
 \frac{\binom{n-1}{j-1}\sum_{i>1} k_i}
 {\sqrt{\binom n{j-1}\binom n j}}
 =\sqrt{\frac{j(r-j)}{r-1}}\ \langle Y|K|X\rangle .
$$

Even a driver that immediately leaves these subspaces must obey this identity. Taking $j$ nearest $r/2$ proves $|\langle Y|K|X\rangle|\le c_r$. Extra diagonal energies or couplings cannot reduce the norm below this particular matrix element between orthogonal vectors.

## 2. A route costing $\theta/c_r$

Use the generator $i\sum_{i>1}(E_iE_1^\dagger-E_1E_i^\dagger)/\sqrt{r-1}$. It rotates $X$ directly toward $Y$ at unit angular rate before charging for spectral width. With all pairs singly occupied, the block from first promoted to first unpromoted has $r-j$ equal-magnitude nonzeros per column and $j$ per row. The norm bound by the geometric mean of maximum row and column sums is attained by the two uniform vectors, giving $\sqrt{j(r-j)/(r-1)}$. The Hermitian exchange has both signs of each singular value. Empty and double pairs can only remove active sites. If the center is absent the block vanishes, otherwise the same formula uses fewer sites in the numerator and the same normalization. Additional auxiliary states merely replicate blocks. The spectral half-width is exactly $1/c_r$. This is the familiar collective spin enhancement in [the prior work](fourlinks-protocol.md).

## 3. Why starting elsewhere cannot avoid the leading penalty

Append the same $\xi$ to $X$ and $Y$. Let $A,B$ be the absolute overlaps of the initial determinant $D$ with these two states. Then $A+B\le1$. Indeed, choose the relative phase in $(X+e^{i\alpha}Y)/\sqrt2$ to add the two overlaps. This target's largest singular amplitude is $1/\sqrt2$. [41K §4](whichwave-proof.md) bounds every determinant's squared overlap by $1/2$, and [the local decomposition](six-proof.md) extends it to a marginal of any global determinant. Projecting onto the specific auxiliary vector only reduces this probability.

Write $m=\cos\theta$, $s=\sin\theta$ and $c=c_r$. For a pure final state let $\eta$ be its ray angle from its normalized projection onto the local target. Choose $\xi$ from that projection, which is $W_\theta\otimes\xi$. Zero success needs no upper bound. Assume $0\le\eta<\theta$ and $T+\eta<\pi/2$. The initial angle to this projected vector is at most $T+\eta$, so

$$
 \cos(T+\eta)\le mA+sB\le m-(m-s)B.
$$

In particular $T+\eta\ge\theta$. Thus even a freely chosen input has $B\le[m-\cos(T+\eta)]/(m-s)$.

During the run put $b(t)=|\langle Y|\psi(t)\rangle|$ and let $q(t)$ be the norm outside the two fixed directions $X,Y$ with appended $\xi$. At time $t$ the angle to the target is at most $T-t+\eta$. Therefore $q(t)\le\sin(T-t+\eta)$. Put $k=|\langle Y|K(t)|X\rangle|\le c$. The diagonal term changes only phase. The remaining part of that row has norm at most $\sqrt{1-k^2}$. Consequently almost everywhere

$$
 |b'|\le k+\sqrt{1-k^2}\,q\qquad\text{and}\qquad |b'|\le1.
$$

Together these imply $|b'|\le c+\sqrt{1-c^2}\,q$. Indeed for $q\le\sqrt{1-c^2}/c$ the first right side is increasing up to $c$, while for larger $q$ the claimed bound is at least one. Since $b(T)\ge\sin(\theta-\eta)$ by the triangle inequality to $Y$, integration gives the necessary inequality

$$
 \boxed{\displaystyle
 \sin(\theta-\eta)\le cT+
 \sqrt{1-c^2}\,[\cos\eta-\cos(T+\eta)]
 +\frac{m-\cos(T+\eta)}{m-s}.}
$$

## 4. Limits and finite misses

For exact success $\eta=0$. We only need consider $T\le\theta/c$ by the explicit route. As $\theta\to0$ at fixed $r$, the last two terms are $O_r(\theta^2)$. Hence $T\ge\theta/c-O_r(\theta^2)$, proving the claimed limit. No exchange of large-$r$ and small-angle limits is justified. At $r=2,3$ the unit-speed direct route attains the ordinary lower bound $\theta$.

For $r=4$ and $\theta=.20$, the right side for $\eta=0$ increases with $T$ on the interval in question. Equality occurs at $T=.2125936575\ldots$. The explicit upper bound is $.2309401077\ldots$. Holding $T=.20$ instead, the right side increases and the left side decreases up to $\eta=\theta$. The root is $.0115485021\ldots$, bounding local fidelity by $.9998666381$. Larger misses already satisfy the bound. Mixtures inherit this ceiling by linearity.

Cutting the exchange down to just the one-promotion block gives unit cost per radian. It violates the matrix-element identity in Part 1. That shortcut changes either the allowed generator or the physically costed sector. Neither the exact optimum at nonzero angle for four pairs nor a universal formula for arbitrary four-pair weights follows here.
