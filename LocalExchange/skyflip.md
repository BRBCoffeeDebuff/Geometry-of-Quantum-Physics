# 69W · What a change of handedness rules out

[Index](README.md) · [Prior work and test design](skyflip-protocol.md) · [Program](skyflip.py) · [Data](skyflip-data.csv) · [Random matrices](skyflip-random.csv) · [Aperture](skyflip-cap.csv) · [Trials](skyflip-trials.csv) · [Replay](README.md#replay)

**Send circular light from all directions. For each direction, count how often it comes out turning the other way.** If the outgoing beam continues straight ahead, a reversed fraction of 30% means that at least **10%** of the squared response escapes every fixed matrix acting on the three electric components. This conclusion survives any number of hidden outputs and needs no phase comparison between different directions.

One important catch is already visible. Even ordinary optics can project a fixed dipole onto the plane perpendicular to the beam. That projection depends on direction. We must test that explanation separately.

![The blue triangle shows the fractions possible for a fixed matrix with hidden outputs. The forward transverse case lies on the orange axis](skyflip.png)

## What the instrument sees

With handedness defined looking along the same propagation direction n at input and output, use incident circular unit vector u and analyze successes in the orthonormal frame $(u,n,\bar u)$. A three-axis internal receiver can have an axial component. For a free forward plane wave it vanishes. Resolve both circular outputs and account independently for any axial leakage, missing events, dark reports and collection geometry. Vary n uniformly. Average each **unconditional** rate first, then divide by the total mean gain G. Denote the fractions by $x=(s,l,q)$ for same, axial and reversed.

The complete success field $y(n)$ takes values in three visible components times an arbitrary common hidden space. It follows the local input phase. Use the [69U](skydraw.md) squared linear fraction $p=\|Py\|^2/\|y\|^2$ with uniform mean-square norm. A fixed linear coupling has rows grouped into complex matrices $A_h$ producing $A_h u$ in hidden mode h. The same description covers classical modes added in intensity and a quantum operation with unobserved outputs. No extension to superpositions of distinct input directions is measured. A bound applies to **every** completion consistent with those intensities. This does not test linearity in the incident field at one fixed direction.

## A sharp comparison

Let K be the triangle with vertices
$$
(1,0,0),\quad(1/2,1/2,0),\quad(1/10,3/10,3/5).
$$
Then
$$
\boxed{\displaystyle p_{\max}(x)=\max_{v\in K}\left(\sum_{j=1}^3\sqrt{x_j v_j}\right)^2.}
$$
The maximum is over all hidden implementations with just the stated averages. It is attainable even with constant gain. The unconstrained $3/5$ reversal limit for $p=1$ is [prior work](skyflip-protocol.md). Here the measured axial fraction and the size of the residual are explicit.

**Why a triangle?** Split each A into its scalar, antisymmetric and symmetric traceless parts under real rotations. The dimensions are 1, 3 and 5. Their mean total intensities are each the squared Frobenius norm divided by three. A same-hand amplitude is the matrix inner product with $uu^\dagger$. Its three pieces have squared norms $1/3,1/2,1/6$ from the real transverse projector divided by two and the imaginary cross product divided by two. A reversed amplitude is $u^t A u$, whose testing matrix has only a unit symmetric traceless part since $u^t u=0$. For either test the uniform orbit average has no cross terms and is scalar on each piece by rotational irreducibility. The scalar equals squared testing norm divided by dimension by taking a trace. Divide by total intensity and obtain the vertices, with axial fraction by subtraction. Sum all hidden rows with their actual weights. No rotational symmetry of the device was imposed.

**Upper bound.** Normalize y in mean square. Its largest overlap in absolute value with any unit linear response b is $\sqrt p$. Split both fields by the three pointwise projectors $Q_j$. Cauchy–Schwarz bounds that overlap by the displayed sum for the fractions v of b.

**Sharpness.** For each vertex use a whole Frobenius-orthonormal basis of its matrices in distinct hidden labels, scaled by $\sqrt{3/\mathrm{dimension}}$. Each has constant total intensity when summed over that basis. Each analyzer fraction is constant as well, by rotation invariance. Combine these blocks in disjoint labels with square roots of the barycentric weights of a maximizing v. Set
$$
y(n)=\sum_{j:v_j>0}\sqrt{x_j/v_j}\,Q_j(n)b(n).
$$
If $x_j>0$ a maximizing $v_j$ cannot vanish. Mixing in an interior point would gain order $\sqrt\epsilon$ there at only order $\epsilon$ cost elsewhere. Thus y has unit gain at every direction and achieves the overlap bound. Overall scaling supplies G.

## Two simple readings

* Ignoring l allows $p=1$ for $q\le .6$. Above that, merging the other two categories gives $p_{\max}=(\sqrt{.6q}+\sqrt{.4(1-q)})^2$. The last vertex and its proportional nonreversed parts realize the result.
* For $l=0$ move any weight on vertex two to vertex one. With weight c on vertex three maximize $\sqrt{(1-q)(1-.9c)}+\sqrt{.6qc}$. By scalar Cauchy–Schwarz the maximizing c is $\min(1,(2q/3)/[.9(1-q/3)])$. Squaring gives
$$
p_{\max}=
\begin{cases}
1-q/3 & q\le 27/29,\\
(\sqrt{.1(1-q)}+\sqrt{.6q})^2 & q\ge 27/29.
\end{cases}
$$
At exact linearity and exact transversality only the scalar matrices remain. For imperfect alignment, $v_1+1.5v_3\le1$ and $v_2\le1/2$ give $\sqrt p\le\sqrt{1-l-q/3}+\sqrt{l/2}$.

## Checks and proposed experiment

The [program](skyflip.py) integrates all matrix pairs, optimizes over triangle weights and fits the constructed fields independently by complex least squares. The 50- and 200-node moment errors are below $3\times10^{-15}$. The held-out random matrices obey the same decomposition. A fixed rank-one converter aligned to the north pole gives $.60067\pm.00115$ reversed over the sphere, but $.95179\pm.00010$ on a polar cap with $\cos\theta>.9$. These are simulated standard errors from 80,000 directions each. A narrow beam can look like a violation. The grid is deterministic.

In the [registered design](skyflip-protocol.md) $l\le.0001$ and $p\ge.95$ give $q\le 3[1-(\sqrt{.95}-\sqrt{.00005})^2]<.192$. With the stated gain and bias budget, per-launch reversed reports are bounded by .156727 under the null and at least .2358 under the .30 alternative. Reject at 390 in 2,000 independent launches. Exact binomial false rejection and miss risks are below .00000275 and .00000506. Seed 69023, 50,000 simulated batches. Independently measure acceptance versus direction, leakage with reference polarizations, uncollected axial power and the launch distribution. If the tolerances cannot be certified the count rule is inapplicable.

**Decision.** One analyzer can exclude a raw fixed electric matrix across the sky when coherent path comparisons fail. This is a limit on a proposed simplification of standard wave mechanics. It gives no evidence against quantum theory and alone cannot distinguish a material response from a direction-dependent collection stage.
