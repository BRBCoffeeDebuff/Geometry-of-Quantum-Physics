# 38X · Energy distance, calibration margin and an extra resonance

[Picture](simplex.md) · [Screen](simplex-protocol.md) · [Tests and solver](simplex-check.md)

## Which distance is minimized?

Keep the exchange, time and energy units of [38W](rings-proof.md). Let $m\ge2$, $G=G^t>0$, $G_{ii}=1$. For signed integer steps $k$, total $\ell=\mathbf1^t k$ and initial photon number $n$, require $\ell\le n$. The energy change with exchange switched off is
$$
D_G(k)=k^tGk-\ell=\|k-c\|_G^2-\|c\|_G^2,\qquad
c=\tfrac12G^{-1}\mathbf1,\qquad \|x\|_G^2=x^tGx .
$$
All entries are dimensionless in the calibrated units. Rest and the positive unit vectors lie on the sphere centered at $c$ through zero. If every other integer point is strictly outside, these are precisely the minima for $n\ge1$. A point on the sphere is a free resonance even if some other point is inside. In the latter case a lowest-energy rule and a resonance rule disagree. This is the [known empty-sphere condition](simplex-protocol.md) for the simplex with vertices $0,e_1,\ldots,e_m$. With continuous momenta the unrestricted minimum is instead at $c$. The positive integer gap is an assumption-dependent feature.

Define the *signed* gap $\Delta(G)$ to be the minimum of $D_G$ on all integer points outside this prescribed list, with no upper limit on $\ell$. This certifies the apparatus at every initial number. For fixed small $n$ discard configurations with $\ell>n$. Positivity gives a lower bound on the energy of any error and the [38W control estimate](rings-proof.md) applies unchanged with this $\Delta$. Indeed $-\ell\le D_G$ and the oscillator matrix elements are unchanged. Zero or negative gap removes that particular inference.

## A largest margin and the pair condition

On coordinates $i,j$ consider $e_i+e_j$ and $e_i-e_j$. Their mismatches are $2G_{ij}$ and $2(1-G_{ij})$. Thus $\Delta(G)\le1$. Equality requires every off-diagonal entry $1/2$. Conversely set $G_*=(I+\mathbf1\mathbf1^t)/2$. Then
$$
D_*(k)=\tfrac12\left(q+(\ell-1)^2-1\right),
\qquad q=\sum_i k_i^2 .
$$
Equivalently this is half of $\sum_i k_i(k_i-1)+\ell(\ell-1)$. It is a nonnegative integer, zero only at the prescribed list. Thus $G_*$ uniquely attains gap one. All edges between vertices of this simplex have unit length in its metric.

Every two-site restriction passes the positive gap test exactly when $0<G_{ij}<1$. Necessity follows from the two displayed configurations, sufficiency from [38W](rings-proof.md) with $\eta=G_{ij}$. The two configurations attain the pair gap $2\min(G_{ij},1-G_{ij})$.

## How much independent cross error is safe?

Let $h$ be the largest odd integer at most $m$. Keep the self energies and frequency fixed. For arbitrary symmetric off-diagonal errors $|G_{ij}-1/2|\le\delta$,
$$
D_G(k)\ \ge\ (1-2h\delta)D_*(k).
$$
Hence $\delta<1/(2h)$ suffices. No larger radius guarantees positive gap, even among positive definite matrices. The inequality is a lower bound on the gap away from the threshold, without a claim of sharpness at every intermediate $\delta$.

**Proof.** Set $A=\sum |k_i|$. The error is bounded below by $-\delta(A^2-q)$. It suffices to prove $A^2-q\le h(q+(\ell-1)^2-1)$. If $\ell\ne1$, Cauchy–Schwarz gives $A^2-q\le(m-1)q\le hq$. Suppose $\ell=1$.

* For odd $m$ and $q\ge m$, use $(m-1)q\le m(q-1)$. For $q<m$, use $A\le q$ by integrality, so $A^2-q\le q(q-1)\le m(q-1)$.
* For even $m$, $A$ is odd. The absolute values cannot all equal one another. Then $mq-A^2=\sum_{i<j}(|k_i|-|k_j|)^2\ge m-1$. To see the last inequality, split the indices into those at minimum and the remainder. Each crossing contributes at least one. Rearranging gives $A^2-q\le(m-1)(q-1)$.

For sharpness when $m\ge3$, choose $s$ supported on $h$ sites with entries $\pm1$ summing to one. Use $G=G_*+\delta(\operatorname{diag}(s_i^2)-ss^t)$. The perturbation has minimum eigenvalue $-(h-1)\delta$, so $G$ is positive definite even at $\delta=1/(2h)$. At $k=s$ one finds $D_G=(h-1)(1/2-h\delta)$. Every pair passes at equality while the full gap vanishes. When $m=2$, the additive matrix gives a tie at error $1/2$. The opposite direction there makes $G$ singular, as in [the total-only model](rings.md). The theorem does not assume a specified passive realization of $G$.

## Three sites

Take $G_{12}=1/2-t$ and $G_{13}=G_{23}=1/2+t$. Then $w=(1,1,-1)$ has $D_G(w)=1-6t$. The worst pair gap for $0\le t<1/2$ is $1-2t$. At $t=1/6$ the only new equality is $w$. Indeed for $\ell\ne1$ the error bound above is strict outside the original list since $m-1<h$. At $\ell=1$ an additional equality requires $q=3$ and the signs of every nonzero product matching the worst perturbation. These conditions give exactly $w$. For $t=1/5$ the matrix remains positive definite by the perturbation bound, but $D_G(w)=-1/5$. Even at $n=1$ the original resonances then fail to minimize.

The [drawing](simplex.png) is an isometry on the affine plane $\ell=1$. Put the first two unit marks at $(\mp x,0)$, the third at $(0,-y)$, with $x^2=(1-G_{12})/2$, $y^2=2(1-G_{13})-x^2$. Then $w$ maps to $(0,y)$. At $t=1/6$ we have $x=y$. The center shown is the center of the planar section of the sphere.

## Why the extra point is almost absent after one pulse

This coefficient was investigated **after** the first simulations. It is an application of [second-order virtual transitions](simplex-protocol.md). Set $n=1$, $t=1/6$, equal links $1/\sqrt3$, and scaled time $s=g\,t_{\rm lab}$ with $0\le s\le\alpha$ fixed. Remove the common energy 1. The state satisfies
$$
i\psi'=(D_G/g-B)\psi,\qquad \psi(0)=|0\rangle
$$
in the momentum basis where the remaining photon number is implicit. All energies are multiples of $1/3$ or finer integer fractions with a fixed denominator. Outside the five zero-energy configurations there is a positive gap. The [projection estimate](rings-proof.md) therefore gives a uniform $O(g)$ error on this finite scaled interval relative to the projected evolution. In that evolution the three single amplitudes are $i\sin(s)/\sqrt3$ and the blank amplitude is $\cos s$. The fourth occupied configuration $w$ has no direct resonant neighbor, so its projected amplitude is zero.

For a neighbor $j$ of $w$, write $\psi_j=(g/D_j)(i\psi_j'+(B\psi)_j)$. All such neighbors are off resonance. Integrate $\psi_w'=i\sum_j B_{wj}\psi_j$ from 0 to $\alpha$. The derivative terms give boundary values of order $g^2$ after multiplication by $g$. In the remaining finite sums, replacing $\psi$ by the projected trajectory changes the result by $O(g^2)$, since each row has only finitely many entries. Only the paths
$$
e_1\to(1,0,-1)\to w,\qquad e_2\to(0,1,-1)\to w
$$
contribute at leading order. A path through $(1,1,0)$ is forbidden because the light has only one excitation. Both allowed intermediate states cost $2/3$ and have one photon. Each product of two matrix elements is $1/3$. Thus
$$
\psi_w(\alpha)=-\frac{g}{\sqrt3}(1-\cos\alpha)+O(g^2),\qquad
\Pr(w;\alpha=\pi/2)=g^2/3+O(g^3).
$$
No inference follows at scaled times growing like $1/g$ or longer. Removing the third coupling conserves its initial zero momentum exactly and makes $w$ inaccessible, without removing the energy tie. This separates a geometric resonance from a transition or a stable event.
