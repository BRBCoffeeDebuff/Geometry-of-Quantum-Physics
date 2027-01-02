# 71H · The best plane between two meters

[Index](README.md) · [Prior work and test design](betweenballs-protocol.md) · [Program](betweenballs.py) · [Data](betweenballs-data.csv) · [Budget](betweenballs-trials.csv) · [Replay](README.md#replay)

**Place an imaginary plane between two probes.** Each probe lies on its own side, far enough from the plane that its whole operation fits there even allowing for signals moving at light speed. In the geometry of the comparison wave field, the available space on each side is larger than the two round regions used in [71G](meterdistance.md). That matters. The same conservative error allowance now works at 3.3 radii for equal probes.

The plane is a tool for bounding correlations. No reflecting wall is installed and no light takes a shortcut.

![Optimal plane for two unequal spheres and tighter separation budget](betweenballs.png)

## A common geometric parameter

Keep the [71G hypotheses](meterdistance.md), with radii r,s, simultaneous centers and $d>r+s$. Define the dimensionless inversive distance C and ratio q by
$$
 C=\frac{d^2-r^2-s^2}{2rs},\qquad
 q=e^{-\operatorname{arcosh} C}=\frac1{C+\sqrt{C^2-1}}.
$$
Then the normalized overlap of the non-invariant parts of the two meter vectors is bounded by $q^2$. The joint table error is at most $q^2/2$. If only sectors with at least k particles contribute, replace $q^2$ by $q^{2k}$. The comparison field has the two helicities of light. Changing the lowest conformal energy changes the exponent.

### The plane and its image

A spatial half-space at time zero determines a wedge, its causal development. Put a probe of radius r at distance x from its boundary plane with $x>r$. In coordinates where the half-space is $u_1>0$, let $b=\sqrt{x^2-r^2}$ and e be the inward normal. On the time-zero slice the map
$$
 u\mapsto 2b\,\frac{u+be}{|u+be|^2}-e
$$
sends the plane to the unit sphere and the probe ball to a concentric ball of radius $r/(x+b)$. This follows by substituting $|u-xe|=r$ and $u_1=0$ separately. A transverse reflection may be appended to make the spatial map orientation preserving. It extends conformally to the wedge by replacing the squared denominator with $|u+be|^2-c^2t^2$ and transforming the time coordinate by the same positive factor as the inversion. Its pole is outside the wedge. The inverse has no pole inside the unit double cone. Causal developments therefore map as claimed.

The conformally covariant free comparison spaces carry this map unitarily on each particle sector. Equivalently use covariance on smaller cones and their closed real span in the wedge. The unknown apparatus needs no such symmetry. By the nested modular bound of 71G, the cost on this side for k particles is at most
$$
 (r/(x+b))^{2k}=\exp[-2k\operatorname{arcosh}(x/r)].
$$
For opposite wedges their modular operators are inverse by duality. The two quarter-power estimates multiply as in 71G.

### Optimize both sides

Maximize $g(x)=\operatorname{arcosh}(x/r)+\operatorname{arcosh}((d-x)/s)$ on $r<x<d-s$. Its derivative is
$$
 \frac1{\sqrt{x^2-r^2}}-\frac1{\sqrt{(d-x)^2-s^2}} .
$$
The first term decreases, the second subtracted term increases. The unique optimum is
$$
 x_*=\frac{d^2+r^2-s^2}{2d}.
$$
The two b values then coincide. The addition identity gives $\cosh g(x_*)=C$. This yields the result. It is symmetric under interchanging the probes and invariant under a common change of length unit. At contact the bound becomes trivial. Far away $q\sim rs/d^2$, but substituting just the asymptotic expression at contact would be unjustified.

### Is the prefactor one exact?

For fixed strictly separated cones the one-sided bound is strictly loose. In each nonzero free sector, the map from the smaller real subspace to the larger quarter-power vectors is compact. By the [modular product identity](betweenballs-protocol.md) it factors through a compact exponential of the circle generator with finite multiplicities. Its norm on the real unit sphere is attained. Attaining the displayed upper bound would require $\|\Delta_{\rm small}^{1/4}\xi\|=\|\xi\|$ for a nonzero real vector. Equality in the 71G Cauchy–Schwarz step would make it modular invariant. This is impossible. Double-cone modular motion is conjugate to a wedge boost. In free momentum coordinates, a simultaneous boost translates the common rapidity. A square-integrable invariant modulus is zero, since the rapidity direction has infinite length. Momenta exactly along the boost axis have measure zero. Extra scale multiplicities repeat the same bound in each copy, and higher sectors are suppressed by higher powers.

For **equal** probes the exact normalized real-subspace overlap has a useful reduction. Let W be the centered separating wedge, $K_A$ the real subspace on its side and $J_W$ the free modular conjugation. Then $K_B=J_W K_A$ by [wedge reflection](betweenballs-protocol.md). For real vectors in $K_A\subset K_W$, $J_W\xi=\Delta_W^{1/2}\xi$ by the Tomita identity. Therefore the largest overlap is exactly
$$
 \sup_{\xi\in K_A,\ \|\xi\|=1}\|\Delta_W^{1/4}\xi\|^2.
$$
Cauchy–Schwarz gives the upper bound and the reflected vector gives equality in that step. This formula concerns the comparison space. A specific binned instrument need not attain the optimum.

## Tests and scope

[Independent minimization and sphere checks](betweenballs-data.csv), seed 71008, meet $10^{-8}$ tolerances even near contact and for unequal radii. Forgetting either wedge factor weakens the result. At $r=s=1,d=3.3$ the field budget is .006492. Adding .003 independent instrument bias yields [Hoeffding risks](betweenballs-trials.csv) below $7.4\times10^{-7}$ and $8.04\times10^{-28}$ for the same [71F design](threebins-protocol.md). At d=3 the geometric term alone exceeds .01. No new trials were used to choose the rule. Shared noise, unaccounted coupling outside the cones and lack of independent preparations still invalidate the corresponding interpretation.

**Assessment.** The plane replaces two oversized balls with an invariant ratio. The power is informative, but the exact coefficient needs a further test. These are conventional free-field geometric tools with an application to the scale problem.
