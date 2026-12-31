# A three-dimensional averaging bound and a uniform path estimate

[Reader](almostalone.md) · [Checks](almostalone-check.md) · [Literature and protocol](almostalone-protocol.md)

### Statement

Use [53I](isolatedport-proof.md) for $m\ge3$ with Borel measurable setting probabilities. Allow a miss outcome of mass at most $\ell$ for every setting. Include all missing records in the mean failure $e$ of two settings routing input one to two different labels. For each $i$ let $\epsilon_i$ bound the absolute change in $q_i$ between **any** two settings with the same complex row $i$. Write $\omega=\sum_i\epsilon_i$ and $z=e+\ell+\omega$. For the entire record law $q$ and ideal column law $p_i=|g_{i1}|^2$ with zero misses,
$$\boxed{\quad\sup_g\|q(g)-p(g)\|_{\rm TV}\le
\min\{1,\ 23z+\sqrt{20z(1+13z)}\}.\quad}$$
Constants are sufficient. The square-root dependence cannot be replaced by a uniformly smaller order. The summed budget can grow with the number of paths. Use 53I for the sharper bound when isolation and completeness are exact.

### 1. An elementary estimate in complex dimension three

Let $F$ be a bounded measurable real function of a ray and let the sum of its values on each orthonormal triple belong to a fixed interval of width $D$. With uniform ray measure $\mu$, put
$$T=\int F(y)(12yy^*-3I)\,d\mu(y).$$
This is the [usual moment inversion](almostalone-protocol.md) on quadratic functions. For **every** unit $x$, including exceptional points of measure zero,
$$|x^*Tx-F(x)|\le2D.$$

To see this, let $b(t)$ be the average around $x$ at squared overlap $t$, defined by uniform rotation of a representative under the stabilizer of the ray. Use $b(1)=F(x)$ and $b(0)$ the uniform perpendicular average. Consider three mean triple sums in the same interval.
* $S_0=b(1)+2b(0)$ holds one vector fixed at $x$.
* $S_1=\int_0^1 6t(1-t)[b(t)+b(1-t)+b(0)]\,dt$ rotates $x$ with a uniform perpendicular vector into a pair with the two indicated overlaps. Random relative phase and a uniform choice of complement give the required marginals.
* $S_*=3\int F\,d\mu$ averages a uniform triple.

For a uniform complex unit vector, $t$ has density $2(1-t)$, by normalizing three independent exponential squared coordinates. Thus $x^*Tx=24\int t(1-t)b(t)\,dt-S_*$. It follows exactly that
$$x^*Tx-F(x)=2S_1-S_0-S_*.$$
The interval bound proves the claim. This short reconstruction uses only three directions at once. It does not postulate a positive operator for the reader.

### 2. Recover an approximate common function

For a fixed complex unit vector $x=g^*e_i$, let $f_i(x)$ be the average of $q_i$ over settings with that row, using the compact subgroup that fixes the output. These are bounded Borel functions (one may choose local continuous sections and use Haar measure). Then $|q_i-f_i(x)|\le\epsilon_i$. The sum of the $f_i$ over any oriented frame lies in
$$[1-\ell-\omega,\,1+\omega],\qquad D=\ell+2\omega.$$

Let $F_i$ be the average of $f_i$ over the phase of its vector. In an oriented frame, first average over row phases of total zero with phase $i$ held at zero. Every other phase is marginally uniform since $m\ge3$. Next average without the restriction. Both sums are in the same interval, so $|f_i(x)-F_i([x])|\le D$. In particular the sum of the $F_i$ lies in that interval on any frame, as any determinant phase can be adjusted. Averaging also over permutations gives a common $F=m^{-1}\sum_i F_i$ with the same sum bounds.

For any $y\perp e_1$ and label $i$, choose one of the calibration settings whose intended label $a$ is different from $i$. Keep its exact row $a$ and set row $i$ to $y$ with any phase. Complete with determinant one. The probability left for $i$ is at most $2e+\epsilon_a$. Thus $0\le F_i(y)\le B=2e+2\omega$. For any $x$, choose $y$ perpendicular to $x$ and $e_1$. Swapping $x,y$ in positions $i,j$ changes the sum by at most $D$, so $|F_i(x)-F_j(x)|\le B+D$. Consequently
$$|q_i(g)-F([g^*e_i])|\le L=2e+3\omega+2D,\qquad
F(e_1)\ge1-e-L.$$
The second estimate uses the better calibration.

### 3. From one port to any event

Use any complex three-space containing $x=g^*e_i$ and $e_1$. Fix the same orthonormal completion outside that space. Its triple sums for $F$ vary by at most $D$ and are at most $1+\omega$ since $F\ge0$. Apply Step 1 on that space. The matrix $S=T+2DI$ is positive and satisfies
$$F(x)\le x^*Sx,\quad \mathrm{tr}\,S\le 1+M,\quad S_{11}\ge1-e-L,\qquad M=\omega+6D,$$
where the first basis vector is $e_1$. The trace uses $\mathrm{tr}\,T=3\int F$. By the pure-versus-mixed estimate of [53I](isolatedport-proof.md) applied after normalizing $S$,
$$q_i(g)\le p_i(g)+L+M+\sqrt{(1+M)(M+e+L)}.$$
Indeed the mass outside the first coordinate of $S$ is at most $M+e+L$. If the trace is zero the bound is immediate. No one matrix needs to fit all three-spaces.

For a nonempty proper subset $A$ of labels, mix its outputs to put the projected first column into one position $i\in A$. If the better calibration label $a$ lies in $A$, choose $i=a$. The other rows in $A$ are now perpendicular to $e_1$. A determinant-one rotation inside $A$ suffices, with no action for a singleton. Complementary probabilities change by at most $\omega$ in sum and the miss rate by at most $\ell$. Hence $q(A)$ increases by at most $\omega+\ell$ when comparing its original value to its rotated value.

Keep the exact rows of $A\setminus\{i\}$ in another frame with row $a$ equal to that of the better calibration. These requirements are compatible, with at least one spare row. This bounds the sum of the rotated residual probabilities by $e+2\omega$ using the calibration and row drifts. Apply the single-position estimate to $i$, whose ideal probability now equals $p(A)$. Add at most $\ell$ if the event also contains misses. Empty and full path subsets obey the resulting bound immediately.

The total positive discrepancy for any event is therefore at most
$$e+3\omega+2\ell+L+M+\sqrt{(1+M)(M+e+L)}.$$
Here $L=2e+7\omega+2\ell$, $M=13\omega+6\ell$. The linear part is at most $23z$, and $M+e+L\le20z$. Taking the maximum proves the statement.

### 4. Necessity of a square root and of uniform control

Tilt the ideal pure input to $(\sqrt{1-u},\sqrt u,0,\ldots)$ for small $u>0$. Restore the ideal answer just at identity and a determinant-corrected swap of paths one and two. The two calibrated errors vanish. Only readers one and two need drift at most $u$ each for fixed rows, since the deviations at the two repairs have magnitudes $u$ and different fixed rows. The original tilted input reaches variation $\sqrt u$ at a different setting. The construction is Borel. For the continuous concentrated failure with small **average** drift, see the [checks](almostalone-check.md).
