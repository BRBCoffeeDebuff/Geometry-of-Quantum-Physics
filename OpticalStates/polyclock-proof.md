# A rotation test and an exact regular polygon formula

[Reader](polyclock.md) · [Checks](polyclock-check.md) · [Literature and protocol](polyclock-protocol.md)

### Invariant labels before compression

In [51V](anglebins-proof.md) allow a jointly covariant angle and any invariant standard Borel label $y$ before compression to $k$ symbols. This includes any finite list of angles that all rotate together, by taking the first angle and the differences. The label marginal is independent of the uniform true phase. At fixed label the angular density has the shift form $p_y(\theta-\phi)$. This follows by applying invariance to the joint law of true angle, relative angle and label. Finite energy ensures posterior densities by [51N](edgeclock-proof.md). The average $\int\mathcal C[p_y]\,d\nu(y)$ is at most the mean order. For each label the 51V argument gives
$$
\mathcal C[p_y]+t e_y\ge\lambda_b(t)
$$
for any compression and decoder, even if the decoder were told the invariant label. Average and optimize in $t$. Thus the entire binned bound persists. Knowing some labels can change the best use of one particular measurement, but cannot beat the optimized bound.

### Three occupied orders and two times

Now require support on $0,1,2$, mean at most $1/2$, uniform phase, an opposite pair disclosed late and exactly three available symbols. Let $P_\theta$ be the law before compression. Assume a rotation $R$ of the record space of order dividing $q$, with $P_{\theta+2\pi/q}=R_*P_\theta$. All side labels must respect this joint covariance. For integers $q\ge3$, write $q=3b+r$, $0\le r<3$. The exact minimum error is
$$
e_q=\frac12-\frac{\sqrt6}{2\pi}L_q,\qquad
L_q=\frac{(3-r)\sin(b\pi/q)+r\sin((b+1)\pi/q)}{q\sin(\pi/q)} . \tag{1}
$$
For the full circle use $L_\infty=3\sqrt3/(2\pi)$. Without any covariance, the minimum is $e_3$.

**Only one harmonic.** Let $h=\int e^{-i\theta}P_\theta\,d\mu(\theta)$, a complex measure with total variation norm $\|h\|$ (no factor of one half). The probability differences between opposite inputs cancel orders zero and two. For any final symbols with first coefficients $h_j$, optimal decoding gives error $1/2-(2/\pi)\sum_j|h_j|$ by integrating the absolute real part of each rotating coefficient.

Purify the input and write the three component norms as $x,y,z$. Positivity of the POVM and Cauchy–Schwarz on any partition give $\|h\|\le xy+yz$. Apply $2uv\le a u^2+v^2/a$ to the two products with $a=2/\sqrt6,1/\sqrt6$ respectively. This gives
$$
2(xy+yz)\le (2x^2+4y^2+6z^2)/\sqrt6\le3/\sqrt6.
$$
Equality holds for $(3,\sqrt6,1)/4$. This proves the direct lower bound by contraction of variation. The [51W mixer](triplet-proof.md) attains it.

**Grouping the orbit.** Under the record rotation the complex measure rotates by a primitive $q$th root up to sign convention. For compression probabilities $b_j(u)$, average the integrals $\int b_j\,dh$ over the $q$ equivalent rotated representations. Apply the triangle inequality outside the average over each individual orbit. Thus
$$
\sum_j |h_j|\le\|h\|\max_{\text{assignments}}\frac1q
 \sum_{j=1}^3\left|\sum_{a\text{ assigned to }j}e^{2\pi i a/q}\right|.
$$
Randomized assignments cannot increase the maximum by convexity. Of all groups of size $l$ the largest resultant comes from adjacent vertices. Project the sum onto its own direction and keep the $l$ largest cosines. Its magnitude is $\sin(l\pi/q)/\sin(\pi/q)$. Concavity in $l$ gives group sizes differing by at most one. Consecutive blocks realize the joint maximum, giving (1). The same argument with arcs gives the continuous limit, or require every finite subgroup and use the equal-bin construction.

**Attainment.** Measure the three-mode wave with rows $q^{-1/2}(1,e^{-2\pi ia/q},e^{-4\pi ia/q})$. The columns are orthonormal for $q\ge3$, and the probability law rotates by cyclic permutation. Compress consecutive blocks as above and use their resultant directions. This saturates every inequality. For two rotations the columns for orders zero and two coincide. The construction fails and the polygon upper bound on success alone is inconclusive. A phase-shaped code without any covariance can simply rename the three direct outcomes, or add independent jitter inside disjoint intervals, with identical success.

The three-order restriction is essential to the first-harmonic calculation. The [51W lower bound](triplet-proof.md) for a full phase prior permits arbitrary nonnegative orders. Equation (1) is not its multiphoton correction.
