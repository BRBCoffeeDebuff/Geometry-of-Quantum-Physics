# Reconstructing a chain without assuming a round state space

[Reader](tworeadings.md) · [Checks](tworeadings-check.md) · [Literature and protocol](tworeadings-protocol.md)

Let $n=8$ interior stations lie between an initial setting $i$ and a final setting $j$. Every tick represents $\delta=2\pi/12$, $\phi=23\pi/12$. The target mean for string $s$ is $\cos(\delta\sum s-\phi)$. Compare arbitrary convex sets of normalized affine dimension at most two, station-specific affine operations between them and affine readers bounded in $[-1,1]$. Only the current state crosses each cut. Hidden common variables capable of correlating devices beyond this description count as memory. Different settings are tested on fresh trials.

### The design

1. With every interior tick zero, measure $j=0,9$ for all twelve $i$. Also measure the other ten $j$ for $i=0,4,8$.
2. For each single nonzero interior setting, leave the other stations at zero and measure the three selected $i$ against both selected $j$.

This is $24+30+8\cdot11\cdot6=582$ means. Affine interpolation and inner and outer state sets are established tools. See the [main literature screen](tworeadings-protocol.md) and the [additional count screen](tworeadings-minimum.md).

### Exact reconstruction

Use as coordinates at **each** link the two signed means obtained by completing every later interior step at zero, then choosing reader 0 or 9. At the three selected initial ticks and zero prefix steps, these coordinates give the trine $z(i\delta-\phi)$ where $z(t)=(\cos t,\sin t)^T$. They are noncollinear. Each chart is affine and injective on its two-dimensional hull. A smaller dimension fails. The three points have the same coordinates at every cut. Each zero-setting map is the identity in these charts by their definition, even if it physically changes the implementation.

The full list of preparations follows from the two readings. On the three anchors a single edit to tick $k$ gives the rotated points $R_{k\delta}z(i\delta-\phi)$. Three noncollinear images fix an affine map. It is exactly $R_{k\delta}$. The final reader $j$ is the projection on $z(-j\delta)$ by the same interpolation. Composition proves the entire table. Nearby data with invertible anchor matrix instead give general affine rules by solving the same three linear equations per output coordinate. This recovers the rules on their affine hulls, not every microscopic realization.

### How round?

Each cut contains all twelve prepared points after zero steps and hence their convex hull $P$. Each state there must give legal readings after the remaining zeros. Therefore it belongs to

$$
Q=\{x: |z(-j\delta)^T x|\le1\text{ for every }j\}.
$$

At this reference the normals bisect consecutive preparation directions. Thus $Q=\sec(\pi/12)P$. Both endpoints are possible for the entire chain because both are invariant under all tick rotations. The inner inradius is $\cos(\pi/12)$ and the outer circumradius is $\sec(\pi/12)$. Exact full phase tables on a continuum force the disk by the same reasoning with all directions available. A finite experiment does not.

### Why the count cannot generally be reduced

This addresses fixed individual scalar means that recover **every table in an open family near the ideal one**. In the measured coordinates allow all twelve initial points, ten other affine readers and eleven nonzero affine maps at each interior station to vary freely. Keep readers 0, 9 as the two coordinate functions and every zero interior map the identity. The apparent $24+30+6\cdot11n$ parameters are genuine.

To see why the inequalities allow this, choose the $n+1$ cut sets $\lambda_i P$ with $1<\lambda_1<\cdots<\lambda_{n+1}<\sec(\pi/12)$. At the ideal rules every preparation is strictly inside, every vertex at each step maps strictly inside the next polygon and every terminal mean is strictly between the two limits. All finitely many strict inequalities persist on an open neighborhood. Checking vertices suffices by convexity. The coordinate equations are invertible there. Thus different parameter tuples give different full tables, and the 582 calibration entries themselves vary on an open set by the explicit continuous inverse.

A smaller fixed set of means that identified all these tables would give a continuous injection from an open subset of $\mathbb R^{582}$ into a lower-dimensional Euclidean space. Padding by zeros contradicts Brouwer's invariance of domain. This is a local statement about parameter identification. It does not say that one needs 582 settings to falsify the ideal law or to compare two specified candidates.

### Stability for true mean errors

Suppose every design mean differs from its ideal value by at most $\epsilon<1/2$. Write $r=\sqrt2\epsilon$ and $L=\sqrt5/(1-2\epsilon)$. The measured trine points $q_i$ are within $r$ of the ideal $p_i$ at every cut. For any real coefficients $\lambda_i$ with sum one the exact trine satisfies

$$
3\sum\lambda_i^2=1+2\|\sum\lambda_i p_i\|^2 .
$$

For coefficients summing to zero the constant on the right is zero. Hence no nonzero zero-sum relation can kill the perturbed points, since $\|\lambda\|_1\le\sqrt2 r\|\lambda\|_1$ would follow. For any physical chart point $x=\sum\lambda_i q_i$, bounded readings give $\|x\|\le\sqrt2$. The identity and triangle inequality give $\|\lambda\|_1\le\sqrt5+\sqrt2r\|\lambda\|_1$, so $\|\lambda\|_1\le L$.

At each anchor the actual gate output differs from rotation of that actual anchor by at most $2r$, including the incoming error. The reader differs from the ideal projection there by at most $\epsilon+r$. Interpolating gives uniform errors $2rL$ and $(\epsilon+r)L$ on the respective physical sets. Compare the actual sequence against successive ideal rotations, which preserve distance. For $k$ nonzero interior steps the full prediction error is bounded by

$$
r+2krL+(\epsilon+r)L.
$$

This controls errors relative to the target for physically consistent true means. Direct inversion of noisy sample means alone need not give a physical model.

### Failure with one extra coordinate

Start with the usual unit disk and unshifted phase coordinates. At the first interior station rotate as usual to $(x,y)$. Send $(p,q,y)=(x,0,y)$ for zero setting, otherwise $(0,x,y)$. The allowed link set is the convex body

$$
(|p|+|q|)^2+y^2\le1.
$$

The next station uses $(p+q,y)$ for its zero setting and $(p-q,y)$ otherwise, then performs its usual rotation. Both projections are contractions into the disk. The maps for each setting are linear, mixtures are legal and no external history is used. The rest of the device is ideal.

With at most one nonzero interior the difference is invisible. For $(11,1,1,0,0,0,0,0,0,11)$ the intermediate arrow first points along positive $x$. The second gate reverses it before rotating, changing the final mean from $\cos(\pi/12)$ to $-\cos(\pi/12)$. This is an absence of information in the sparse test when affine dimension is unbounded, not an optical prediction.
