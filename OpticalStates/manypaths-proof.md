# A common fractional part, a Gaussian perturbation and a sharp finite bound

[Reader](manypaths.md) · [Checks](manypaths-check.md) · [Literature and protocol](manypaths-protocol.md)

For each finite number $m$ assume the [relative loop identity](emptyarm-proof.md) from passive rotations on the covering group. The commuting phase generators $Q_i$ have a joint spectral law, possibly signed in their values, with $Q_i-Q_j$ integral almost surely. The distribution of $Q_1$ on the input is unchanged when the array grows. We need neither an infinite-dimensional group action nor exact blank arms.

Apply mutually independent centered Gaussian angles of variance $c^2/m$ inside one branch of a controlled comparison. The angles are independent of the preparation. The average real overlap follows from the scalar Gaussian characteristic function and bounded integration,
$$H_m=1-2P_{\rm dark}=\mathbb E\exp\left[-\frac{c^2}{2m}\sum_{i=1}^m Q_i^2\right].$$
For $D=\operatorname{dist}(Q_1,\mathbb Z)$, every $|Q_i|\ge D$. Therefore
$$\Pr(D\ge d)\le\frac{1-H_m}{1-e^{-c^2d^2/2}},\quad 0<d\le\tfrac12.$$
This is sharp. Mix zero with the lifted determinant character of order $d$ in each arm. If $H_m\to1$ for just one fixed $c>0$, then $D=0$ almost surely by taking a countable sequence $d\downarrow0$. Relative closure extends this to every arm. Centrality extends closure to the cyclic orbit of the preparation. An asymptotically unchanged first distribution in the weak sense gives the same integral support for its limit by bounded continuity of $1-\exp(-c^2D^2/2)$.

The stability premise is equivalent to $\sum_i Q_i^2/m\to0$ in probability. Use the displayed estimate with this variable in place of $D^2$ for necessity and bounded convergence in probability for sufficiency. A uniform bound in probability on $\sum_i |Q_i|$ suffices by squaring. Even though the maximum applied angle goes to zero in probability by a Gaussian union bound, total expected squared angle remains $c^2$. This is a physical response assumption, not a consequence of continuity at any one fixed dimension.

## Sharp failures

* The determinant character with order one is integral but $H_m=e^{-c^2/2}$ for every $m$. A balanced array of equal positive and negative integer input weights can have zero total and the same failure. Such weights occur, for example, in tensor products of fundamental and conjugate factors. A finite mean of the signed total is insufficient.
* Scaling the rms as $c/m$ makes even a fixed fractional character pass asymptotically. Likewise, subtracting the sample mean from the angles gives exact unit overlap for every common character. Conjugating the density operator by a scalar also gives perfect agreement. The control must retain the absolute phase.
* A changing order $1/m$ on each path passes in the limit without being integral at any finite $m$. Consistency cannot be silently dropped.
* A classical linear wave confined to path one has normalized score $e^{-c^2/(2m)}$. The ordinary pair gives $e^{-2c^2/m}$. Both pass the stability test. Neither conclusion selects the pair, or explains why an apparatus must obey the assumed phase representation.
