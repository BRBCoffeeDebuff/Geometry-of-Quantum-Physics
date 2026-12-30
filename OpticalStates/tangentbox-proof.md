# Removing the negative corners does not suffice for one switch

[Reader](tangentbox.md) · [Screen](tangentbox-protocol.md) · [Checks](tangentbox-check.md)

## Sufficient construction to try

Fold settings onto a half-circle, reversing output signs at antipodes. Use three special directions $-60^\circ,0^\circ,60^\circ$ in order. At each center let the local axes be radial and transverse. For $|\theta|\le r$ relative to that center, enclose the arc using four vertices

$$(\cos r,\pm\sin r),\quad (1,\pm\tan(r/2)).$$

Give the first pair total weight $a=(1-\cos\theta)/(1-\cos r)$, the second total weight $1-a$. Within either pair choose the upper sign with probability $(1+t)/2$, where $t=\sin\theta/[a\sin r+(1-a)\tan(r/2)]$. The enclosing edge is tangent at $r$ or $-r$, hence $|t|\le1$. Equivalently the excess of the denominator over $|\sin\theta|$ is $(1-\cos(r-|\theta|))/\sin r$. These choices give exactly the physical analyzer vector in expectation.

On each intervening gap use contact angles $r,\ldots,30^\circ,\ldots,60^\circ-r$ relative to its left center, reflected about the midpoint. Intersect successive tangents. The circle is inside each tangent half-plane. A measured vector is thus a positive mixture of its two adjacent outer vertices and zero, implemented by a private fair sign. At gap boundaries include separate label copies of the actual endpoints. These have the same vector as their inner counterparts but are never assigned the correction below.

For a finite table on these labels compute all one-, two- and three-site moments by [49G's multilinear formulas](switches-proof.md) at unit visibility. For triples of **three distinct inner groups** change just the triple expectation to

$$T_{\rm aux}=1-\sum M_i+\sum_{i<j}P_{ij}.$$

This sets three-minus probability to zero. For all other label triples leave the extrapolation unchanged. Independent interpolation then gives the ideal one- and two-site moments everywhere. Outside the six designated boxes it gives the full table. Inside, the three-minus rate is zero because there is no fair dilution on any inner arc. The sign reversal due to folding is applied at the end.

If a common local law for this finite auxiliary table included a sufficient reserve on the seven proper subset plans per box, [49N's isolated correction](threeregions-proof.md) could restore the physical rate inside without affecting any other box. At general $r$ the needed positive representation and its budget must still be established. The following test fails earlier for a restricted class.

## An exact finite obstruction

Use $r=6^\circ$, with the gap midpoint as the only other contact inside each gap. Drop the six duplicate external endpoints for the obstruction, since a solution on the full set would restrict to the remaining 18 ordered settings. Write one-switch outputs as sign sequences with at most one change in that order, extended by antipodal negation. There are 36. For a sequence $s$ take signed differences

$$D(s)_0=(s_0+s_{17})/2,\qquad D(s)_i=(s_i-s_{i-1})/2\quad (i>0).$$

Each sequence becomes one signed unit vector. Take this transform in each index of every nonempty moment tensor, and keep the constant 1. Call the resulting ordered coefficients $b_I$ for sorted label tuples $I$ of length zero through three. Site permutation symmetry of the target allows symmetrizing any proposed model. Draw an unordered triple of signed unit vectors, permute it uniformly and for each index tuple take the product of the indicated components on the first $|I|$ sites. Summing these products over the six permutations gives the integer matrix $B$ of [49H](neardark.py). Thus $b=Bp/6$ for a normalized nonnegative law $p$.

The [integer weights](tangentbox-dual.csv) define a vector $z$ with 1,330 entries, one per tuple. Exact integer multiplication checks $\max_j (z^\top B)_j=0$ for all 8,436 columns. Thus $z^\top b\le0$ on the whole class. Yet evaluating the specified modified moments with outward interval arithmetic gives

$$0.02083200940<z^\top b<0.02083200942.$$

The calculation in [certify](tangentbox.py) expands every difference in reverse onto the original moments, collecting rational coefficients before interval evaluation. The six-degree auxiliary problem therefore admits **no one-switch law**. Here $z_\emptyset=-1$, so mixing independent fair signs forces retained fraction at most $1/(1+z^\top b)$, about .979593. The optimizer's numerical value agrees. The inequality was discovered numerically and certified separately.

The one-switch assumption was used to make each transformed sign sequence a single signed unit vector. A sequence with extra changes has several nonzero components. Also the original quantum predictions at physical angles do not equal the finite auxiliary table. This is not a Bell inequality violated by the source.
