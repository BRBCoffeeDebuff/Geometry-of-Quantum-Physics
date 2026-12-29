# 34C · Exact weak reconstruction from a basis

[Reader explanation](basis.md) · [Prior work and fixed controls](basis-protocol.md) · [Code](basis.py)

## 1. Hypotheses and claim

On the closed unit ball of $\mathbb C^m$ for finite $m$, let $P_z$ be pure rays with $P_0$ the projection onto a unit vacuum $\Omega$. Assume
$$
d(P_x,P_y)=\sqrt{1-\operatorname{Tr}(P_xP_y)}\le\|x-y\|,\quad
P_{e^{-it}z}=e^{-itH}P_z e^{itH},\quad H\ge0,\quad H\Omega=0.
$$
In units of the common angular frequency, impose only the $m$ mean energy equalities $E(e_j)=1$ at the standard basis labels. The first two hypotheses still cover the full ball. No regularity beyond the stated distance bound is imposed.

Then a complex linear isometry $T:\mathbb C^m\to\ker(H-I)$ exists such that in the local vacuum-positive gauge
$$
\psi_z=\Omega+Tz+O_m(\|z\|^2).
$$
Thus a projection onto energy one, if it preserves superpositions, gives a state tending to $Th$ at input $rh$ for each unit direction $h$. Its rate is asymptotic to $r^2$. There may be unrelated energy-one vectors outside this image. No apparatus identifying these vectors with individual ports is assumed.

## 2. A contraction extracted from projectors

Let $\Pi$ be the spectral projector of $H$ at exactly 1. Define $V(z)=\Pi P_z\Omega$. There is no need to choose vector phases for this map. In the vacuum/orthogonal-complement block decomposition of $P_x-P_y$, the two off-diagonal blocks have equal Hilbert–Schmidt norms. Thus
$$
\|V(x)-V(y)\|\le\|P_x-P_y\|_{\rm HS}/\sqrt2=d(P_x,P_y)\le\|x-y\|.
\tag{1}
$$

For $e_j$ the [33U clock and smoothing bounds](../ActionScale/height-proof.md) follow along $e^{-u}e_j$. The mean calibration saturates the boundary value. [33V](../ActionScale/spectrum-proof.md#2-derivation) gives the Poisson law of mean one. Under normalized depth filtering the occupied energies are tilted by $e^{-2un}$, and time advancement contributes $e^{-itn}$. The energy zero component is entirely along $\Omega$ by the vacuum probability theorem. Consequently for every complex $|a|\le1$,
$$
V(ae_j)=a e^{-|a|^2}b_j,\qquad b_j\in\ker(H-I),\quad\|b_j\|=1,
\tag{2}
$$
where $b_j$ is the direction of the first excited component in the vacuum-positive representative of $P_{e_j}$. This also handles degeneracies.

Compare $re_i$ and $re^{i\theta}e_j$ in (1) for distinct indices and send $r$ to zero. For every $\theta$, $\|b_i-e^{i\theta}b_j\|\le\sqrt2$. Therefore $\langle b_i,b_j\rangle=0$. Set $Te_j=b_j$ and extend complex linearly. A pre-existing orthogonal set for the output ports has not been assumed.

## 3. Interpolate before taking the limit

For unit $h$, put $L=\sum_j|h_j|\le\sqrt m$. Omit zero components. Take $r>0$ with $rL\le1$, weights $w_j=|h_j|/L$ and anchors
$$
z_j=rL\,\frac{h_j}{|h_j|}e_j,\qquad \sum_jw_jz_j=rh.
$$
All anchors have squared norm $q=r^2L^2$, so $V(z_j)=e^{-q}Tz_j$. In the target Hilbert space expand the weighted sum of squared distances to $V(rh)$ about the centroid. By (1),
$$
\begin{aligned}
\|V(rh)-e^{-q}rTh\|^2
&=\sum_jw_j\|V(rh)-V(z_j)\|^2-e^{-2q}\sum_jw_j\|rh-z_j\|^2\\
&\le (1-e^{-2q})r^2(L^2-1).
\end{aligned}
\tag{3}
$$
Write $d_*=\sqrt{(1-e^{-2q})(L^2-1)}$. This is $O_m(r)$. Thus $V(rh)=rTh+O_m(r^2)$.

For the entire ray, repeat this centroid argument in the real space of self-adjoint Hilbert–Schmidt operators for $M(z)=(P_z-P_0)/\sqrt2$. The map is distance-bounded and its anchor dispersion is at least that of $V$ by the first inequality of (1) on each anchor pair. Hence
$$
\left\|M(rh)-\sum_j w_j M(z_j)\right\|_{\rm HS}\le r d_* .
$$
The axial Poisson law and smoothing give $\psi_{ae_j}=\Omega+a b_j+O(|a|^2)$, since the total probability above one is $O(|a|^4)$. Expand the anchor projectors. It follows that $P_{rh}=P_0+r(|Th\rangle\langle\Omega|+|\Omega\rangle\langle Th|)+O_m(r^2)$. Use $\psi_z=P_z\Omega/\sqrt{\langle\Omega,P_z\Omega\rangle}$ near zero to prove the claimed derivative. No vector subtraction is treated as a physical operation.

## 4. Bounds for a coherent energy flag

Let $p_1=\|\Pi\psi_{rh}\|^2$ and, when positive, let $F_1$ be the squared overlap of the normalized projection with $Th$. Then
$$
r^2(e^{-q}-d_*)_+^2\le p_1\le r^2,\qquad
F_1\ge\max\{0,1-(e^{2q}-1)(L^2-1)\}
\tag{4}
$$
for $rL\le1$. The lower probability uses $\|V\|\le\sqrt{p_1}$, the upper uses $1-p_0\le r^2$. For the fidelity, when $d_*<e^{-q}$ the vector $V$ is nonzero and parallel to the projected ket. Project $e^{-q}rTh$ off that line in (3). Its orthogonal remainder has squared norm $e^{-2q}r^2(1-F_1)$. This gives (4). In the other case the fidelity bound is trivial. The flag is assumed to apply the projection without resolving or decohering the paths. A channel that reads the port and discards it need not obey this conditional fidelity formula.

For a balanced direction $L=\sqrt m$, choose $r^2=\log(1+\epsilon/(m-1))/(2m)$ for $m\ge2$. The lower fidelity is $1-\epsilon$. With the probability lower bound $p_*$, $\lceil\log(.01)/\log(1-p_*)\rceil$ independent attempts suffice for at least .99 chance of one success. [Examples](basis-precision.csv) concern ideal equipment. This is the probability of preparing at least one flagged state, not a confidence interval on its measured fidelity.

## 5. Limits and independent checks

Omit an axis and the orthogonal projection deleting that component followed by ordinary coherent preparation passes every remaining calibration. The corresponding direction has disappeared. Keep every axis but project the classical label onto $\sum_j |z_j|\le1$ before coherent preparation. This closed convex projection is nonexpanding, preserves each calibrated axis and commutes with the common complex rotation. The usual positive number generator then fulfills every stated hypothesis.

At radius one the 70/30 label $(\sqrt{.7},i\sqrt{.3})$ loses the same positive quantity $(\sqrt{.7}+\sqrt{.3}-1)/2$ from each magnitude. Its squared length falls to .541742. The first component then has conditional one-unit share .766674. The calibrated axes alone cannot impose a bright-input coherent law. For $r\le1/L$ the projection is the identity in this particular model. The universal bounds in (4) do not assert this identity for arbitrary models.

[Checks](basis-data.csv) compare a sorted threshold projection with direct one-dimensional minimization in the two-mode case to $10^{-8}$. [Truncated number expansions](basis-cutoff.csv) check vacuum, one-unit weight and fidelity to $10^{-8}$ by 24 levels per mode. This control uses a standard coherent state of the altered label. There is no claim of an ordinary beam splitter performing a nonlinear projection on unknown quantum states.
