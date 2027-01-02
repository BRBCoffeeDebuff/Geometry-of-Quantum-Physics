# A direct sum defeats even a uniform first-line test

[Reader](weakline.md) · [Checks](weakline-check.md) · [Literature and protocol](weakline-protocol.md)

Fix $n\ge0$. Use the hypotheses of [52J](onearm-proof.md) except for the missing line. For each $k$ take the tensor of $n+k$ defining representations and $k$ complex conjugate representations. Prepare all factors on mode one. This vector is fixed by mixing other modes. It has total order $n$, order $n$ on the first arm and zero elsewhere. Its passive orbit has kernel $z^{n+k}\bar z^k$. Form a Hilbert direct sum with equal squared weights on $k=4^j$, $0\le j<L$. Thus
$$
f_L(z)=z^n L^{-1}\sum_{j=0}^{L-1}|z|^{2\cdot4^j}.
$$
The edge values are exactly $z^n$. For every fixed $|z|<1$ the mean tends to zero. For nonzero interior $z$ this disagrees with $z^n$.

For any passive setting and any selected path let $p$ be that component's single-wave intensity. Conditional on $k$ the measured order has the law of $X-Y$, independent binomials with parameters $(n+k,p)$ and $(k,p)$. This is the Fourier law of the constructed state, not a hypothesis imposed on all waves. Put $x=kp(1-p)$. When $x=0$ the minus-one probability vanishes. Otherwise it obeys
$$
\Pr(X-Y=-1)\le\min(2x,\sqrt\pi/(4\sqrt x)).
$$
For the first estimate pair the first $k$ forward trials with the $k$ backward trials. A negative difference requires a mismatch. For the second, the modulus of the characteristic function on $|t|\le\pi$ is bounded by
$$
(1-4p(1-p)\sin^2(t/2))^k\le \exp(-4xt^2/\pi^2).
$$
Integrate the Gaussian on the real line with measure $dt/(2\pi)$.

At fixed $p$, sum $2x$ over $x\le1/4$. The backward geometric sum is at most $2/3$. The remaining bounds start below $\sqrt\pi/2$ and halve each step. Therefore
$$
\sup_{\text{all settings}}\Pr(Q_i=-1)\le (2/3+\sqrt\pi)/L.
$$
Cauchy–Schwarz for the projection also gives this upper bound on the absolute cross coefficient on **every** overlap circle of [52J](onearm-proof.md). The contour test is exact but fails uniformly in this norm. Dividing a contour integral by its enclosed area would impose a stronger small-radius requirement.

With a fixed finite bandwidth, the conclusion changes. Commuting order support restricted to a fixed finite interval gives bounded trigonometric polynomials on each phase path. Every mode rotation is unitarily conjugate to a diagonal rotation. The operator norm of a rotation minus identity is therefore bounded by the maximum absolute order times the sum of the principal phase magnitudes. This gives uniform continuity at identity for all the representations in the class and equicontinuity of their orbit kernels on the compact group. A convergent subsequence of any hypothetical violating kernels has a continuous positive definite limit with the same boundary and vanishing negative line. The circle proof forces $z^n$, contradicting a fixed uniform discrepancy. This compactness argument gives no numerical stability modulus.
