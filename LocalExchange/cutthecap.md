# 87J · Cutting a cap into a longitude sector

[Index](README.md) · [Prior work and test design](cutthecap-protocol.md) · [Program](cutthecap.py) · [Data](cutthecap-data.csv) · [Coordinate exchange](cutthecap-trials.csv) · [Grid centers](cutthecap-centers.csv) · [Cyclic words](cutthecap-register.csv) · [Replay](README.md#replay)

**There is a mathematical way to hide the previous answer in longitude while moving the wave only by rotations.** Imagine cutting out the cap that means A and rearranging its pieces into an orange segment extending from pole to pole. At every height the segment takes up the same fraction of the circle. Measuring the next height will then tell you nothing about the old answer. Reading longitude reveals it exactly.

A published theorem guarantees such a rearrangement by finitely many rotations for each fixed split. The controller must know which piece holds the wave. Except at a balanced split the pieces in this particular construction cannot all have finite perimeter. These instructions have no known laboratory implementation here.

![The clean separation in longitude at left is the explicit square exchange. Turning each grid cell rigidly at right fails between centers. Neither panel computes the measurable pieces of the existence proof.](cutthecap.png)

## The simple version with a continuous choice of movement

Use [equal-area sphere coordinates](turnentropy-protocol.md) $(u,v)$ with power rank $u=(1-z)/2$ and relative azimuth $v$ in turns. They are independent uniform coordinates under the prepared law. The square rotation
$$
 (u',v')=(1-v,u)
$$
is invertible and preserves area modulo the null edges. It exchanges an initial cap $u\le p$ for the longitude sector $v'\le p$. Thus the old answer is independent of every later rank cut. This works simultaneously for all first settings. It has singularities at the seam and poles and is not one rigid rotation of the sphere.

Repeat the map. Then $u''=1-u$. With $p=1/4$, the first and third A rate at third setting $q$ is $\max(0,q-3/4)$ instead of $q/4$ under fresh ranks or independent projective labels. At $q=1/2$ the two rates are 0 and .125. Independence of neighbors is weaker than a fresh state.

## Finitely many rotation commands for one first setting

Let $p$ be fixed in $(0,1)$. The cap and sector above have equal area and nonempty interior, as do their complements. Apply [Grabowski, Máthé and Pikhurko, Corollary 1.12 and Example 1.9(ii)](cutthecap-protocol.md) twice. Each source region partitions into finitely many measurable pieces that can be rotated into a partition of its target. The class requirement holds because the sphere is compact and each region contains an open set. Use a fixed convention on the edges. Combining the two lists gives a measurable area-preserving bijection. Knowing the output region of a piece determines the inverse turn. The final area law is uniform, so the area fraction of the sector below any later cut $q$ is $pq$ of the whole sphere.

This is a direct application of prior work. The map can depend on $p$. It is chosen by the input wave, whereas [86Y](allthepairs.md) draws rotations independently. Each individual turn preserves distance exactly. The combined map can separate nearby inputs across a switching set. No fresh source, learned partition or physical routing rule has been demonstrated.

## A cost that a finite list of commands hides

Here is a spherical version of the [signed circular perimeter idea](cutthecap-protocol.md). Use distributional perimeter, so changing a null set has no effect. A set $E$ has finite perimeter if the surface gradient $D1_E$ is a finite tangent-vector measure. With the convention $\int V\cdot dD1_E=-\int_E\operatorname{div} V\,dA$, this is inward conormal times arclength for ordinary smooth edges.

Fix $0<a<\pi/2$. For each spherical circle $C$ of angular radius $a$ let $\nu_C$ point toward the center of its smaller cap. Define
$$
 J_a(E)=\sum_C\int_C \nu_C\cdot dD1_E .
$$
This $J_a$ is a perimeter statistic unrelated to the phase quarter-turn. The gradient has no point atoms. Indeed test against a smooth vector field multiplied by a cutoff on a disk of radius $\epsilon$, equal to one at the point, with derivative $O(1/\epsilon)$. The divergence integral is $O(\epsilon)$ and the measure integral tends to its atom paired with the field. Distinct circles intersect in at most two points. Thus for any finite subfamily the sum of absolute integrals is bounded by the total variation of $D1_E$. Only countably many terms are nonzero and the sum is absolutely convergent.

The statistic is rotation invariant and additive on finite partitions into finite-perimeter sets by linearity of distributional gradients. For the first cap choose $a=\min(\arccos(1-2p),\pi-\arccos(1-2p))$. If $p\ne1/2$, its statistic is $\pm2\pi\sin a$, with sign determined by which side is smaller. A longitude sector has only great-circle edges and statistic zero. Therefore an exact cap-to-sector equidecomposition needs at least one piece with infinite perimeter. The argument also excludes a finite-perimeter switching partition of the whole sphere for this target, since cutting each piece by a smooth cap preserves finite perimeter. For the last fact, approximate the cap indicator by smooth cutoffs of bounded integrated gradient, apply the product rule, and pass to the limit in the divergence definition.

A hemisphere can rotate directly to a half-longitude sector. The obstruction concerns this particular target. A more irregular target that has the right fraction at each height need not have zero signed circular perimeter. No general impossibility for all such targets is claimed.

## One fixed receiver can pass any prescribed finite menu and length

For bin probabilities $c_i>0$ and a chosen length $n$, divide the sphere into cells indexed by words. Cell $(i_1,\ldots,i_n)$ lies in height bin $i_1$ and uses a longitude interval of width $\prod_{j=2}^n c_{i_j}$ in turns. Within each bin these sum to one. Cyclically shifting the word preserves its cell area. Apply the same published corollary between each cell and its shifted cell. There are finitely many cells, hence a single finite list of piecewise rotations suffices for this receiver, independent of the settings. Its first $n$ bin readings have the exact product law. Reading $n+1$ repeats the first. Nothing here bounds the complexity of the pieces uniformly in $n$.

The [register check](cutthecap-register.csv) verifies all 81 cells of a four-step example with relative widths 1:2:3 and total mass 1,296 units. This checks the combinatorics, not the theorem's internal matching.

## Why a grid is insufficient

At each square grid center the program builds an oriented tangent frame and rotates it to the corresponding frame at the exchanged center. Every center maps exactly, with a bijection on centers and inverse error below $10^{-9}$. Use this fixed rotation throughout that cell. At eight divisions, **1.73%** of 200,000 uniform starts finish in the wrong sector. At 128 divisions the error falls to .1385%. In contrast, the explicit coordinate exchange gives no such errors. [Seed 8710](cutthecap.py), shared starts across meshes. The mismatch is an actual property of an off-mesh approximation. The measurable equidecomposition was never simulated.

For a programmed sector experiment at $p=1/4$, read the final relative phase by two quadratures and test whether membership in the *specified* quarter-sector agrees with the initial label. Use 1,000 independent starts and upper bound total misclassification, missing records and disturbances at .02. Reject the specified encoding if the mismatch fraction exceeds $.02+\sqrt{\ln(100)/2000}$, a .01 one-sided test. An independent final uniform phase gives mismatch .375 before errors. Even allowing the errors, power exceeds .99. This tests an analog encoding. A photon click alone supplies no longitude.

**Decision.** Finite motion menus, reversibility and an invariant area law are compatible with every prescribed finite collection of label tests when measurable switches are free. A simpler square rotation explains the two-reading effect but fails on repetition. The important unresolved distinction is whether a single fixed device can keep doing this indefinitely.
