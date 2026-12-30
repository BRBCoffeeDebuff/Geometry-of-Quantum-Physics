# Uniform separation for signed two-path representations

[Reader](signedbit.md) · [Checks](signedbit-check.md) · [Literature and protocol](signedbit-protocol.md)

Let $\rho$ have support on $Q_b=0$ and use [52N's calibrated control](returnarm-proof.md). Take $V=\mathrm{diag}(e^{i\theta},1)R(\beta)$ with real splitter $\cos(\beta/2)=\sqrt t$. For a continuous unitary representation of $U(2)$ use its orthogonal decomposition into irreducibles. Twice-spin $N\ge0$ and total integer $n$ obey $N\equiv n\bmod2$. The representation is $\det^{(n-N)/2}\otimes\mathrm{Sym}^N$. Indeed the scalar center supplies the total character and the special unitary part has spin $N/2$. The two descriptions agree at $-I$ precisely for this parity.

In such a block a blank input exists only at magnetic weight $m=n/2$, hence $|n|\le N$. It is a single line per copy. With $k=(N-|n|)/2$, exchanging equal numbers in the two directions gives the real amplitude
$$d_{Nn}(t)=t^{N/2}\sum_{l=0}^k(-1)^l{ k\choose l}{N-k\choose l}[(1-t)/t]^l.$$
The determinant factor restores the actual phase order. The score $2P_+-1$ is a convex average of $s_{Nn}=d_{Nn}\cos(n\theta+\phi)$, even for coherent superpositions, by block diagonality. With $t=3/4,\theta=\pi/3,\phi=-2\pi/3$ the target $(N,n)=(2,2)$ scores $3/4$. If its weight is $w$, then
$$2P_+-1\le \tfrac34 w+\tfrac9{16}(1-w).$$
The bound is attained using $(4,-4)$ for all remaining weight. We prove it uniformly below. The conventional two-photon calculation just squares $V_{11}$ and needs no spin bounds.

## All large rotations

Write $x=2t-1$ and $P_l$ for ordinary Legendre polynomials. By [Meckler's expansion](signedbit-protocol.md),
$$d_{Nn}^2=\sum_{l=0}^N a_l P_l(x),\qquad a_l\ge0,\quad\sum_l a_l=1,\quad a_l\le\frac{2l+1}{N+1}.$$
To see the last estimate, take the unit vector $u=|j,m\rangle$ with $j=N/2$. The pair $u\otimes\bar u$ has magnetic weight zero under spin tensored with its conjugate. Each spin $l$ from zero to $N$ occurs once. The squared projection onto it gives $a_l$ and its normalized zero-weight element is $P_l(x)$. The partial trace of the spin-$l$ projector over the second factor commutes with the irreducible first spin, so it is $(2l+1)I/(N+1)$ by its trace. The expectation at a single second-factor vector cannot exceed that sum.

Throughout $t\in[.749,.751]$ and $l\ge10$, Bernstein's bound gives
$$|P_l(x)|\le\sqrt{4/(\pi(2l+1)\sqrt{1-x^2})}<.267.$$
For $l<10$, [exact interval arithmetic](signedbit-legendre.csv) gives the same **upper** bound except $P_0=1,P_1\le.502,P_6\le.33$. To verify, start with coefficients $(-1)^{l-i}{l\choose i}$ in the degree-$l$ Bernstein basis in $t$, subdivide at .751 and restrict that left piece to $t\ge.749$ by subdivision at $.749/.751$. Subdivision is repeated convex interpolation. Consequently for $N\ge50$,
$$d_{Nn}^2\le .267+\frac{.733+3(.235)+13(.063)}{N+1}\le.311255<(9/16)^2.$$
This part works for arbitrary phases.

## Remaining 1,275 pairs, including small calibration errors

[Finite certificate](signedbit-data.csv) and [exact routine](signedbit.py). At the nominal setting multiply the rational sum by $\sqrt{3^N}/2^N$ and the exact cosine in $\{1,1/2,-1/2,-1\}$. Bound the radical by the integer square root after scaling by $10^{32}$, plus one for its upper endpoint, then rescale by $10^{-16}$. Reverse endpoints for negative factors. The table shows decimals, while all comparisons in the routine use rationals.

The variation in splitter angle is bounded by $.001/\sqrt{.751(1-.751)}$ since $|d\beta/dt|=1/\sqrt{t(1-t)}$. The generator norm is $N/2$. Adding $.00116N+.002(1+|n|)|d_{Nn}(.75)|$ to each nominal upper score therefore covers the entire error box. Outside the two named pairs every such upper bound is below .489. The named pairs are bounded by $t$ and $t^2$ directly. This proves the nominal claim and the calibrated extension with $.751,.751^2$.

A twist by $\det^6$ adds six to each path order. It leaves the real splitter untouched and multiplies this particular return by one. Thus no conclusion about the absolute order follows from this test with an untrusted blank.
