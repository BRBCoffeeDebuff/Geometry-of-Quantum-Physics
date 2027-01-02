# 61B · How far must the polarization move?

[Index](README.md) · [Prior work and test design](motion-protocol.md) · [Program](motion.py) · [Data](motion-data.csv) · [Checks](motion-tests.csv) · [Replay](README.md#replay)

A receiver can look for a different part of the pulse in each direction. But if it always responds at least as strongly to more light at every instant, it cannot use this freedom unless the polarization moves far enough.

At the exact [60Y settings](angles-filter.md), a classical wave explanation of the weak benchmark needs at least **0.1262% of all trials** with a within-pulse excursion of at least **3.349° in A or 2.303° in B**. The angles are on the sphere of normalized Stokes directions. They do not measure a turn in a light ray's path through space. This is a requirement on a proposed classical explanation of a predicted record. We have not observed such motion.

![Two different order reversals require distinct directions. A different pair of filter settings changes the minimum angular excursion.](motion.png)

## Geometry of the two reversals

Take the classical profiles of [60Z](profiles.md) with an arbitrary fixed local pointwise monotone response conditional on the source and local randomness. Drop convexity of the quiet set. Assume complementary axes with fixed projections throughout the pulse, and a uniform dimming factor $t$ or $u$. Fix a draw of the source and threshold randomness. No future choice is used. A dim output $a$ that fires when a full output $b$ stays silent must be **strictly brighter somewhere**. Otherwise monotonicity forbids the result. At a time with nonzero intensity the normalized Stokes vector $r$ must satisfy

$$
(ta-b)\cdot r>1-t.
$$

For $v=ta-b$ this is impossible if $\|v\|\le1-t$. Otherwise the **direction** of $r$ has to enter the open spherical cap with center $v/\|v\|$ and angular radius $\arccos((1-t)/\|v\|)$. This follows also for partially polarized light since $0<\|r\|\le1$ on the necessary event. Darkness and an exactly unpolarized sample cannot supply the strict inequality.

To undo the A implication in 60Y, one dim click must coexist with a quiet full choice on each of two distinct axes. Thus two caps must be visited. Their center distance minus their radii is a lower bound on the angular diameter during that gate, by the spherical triangle inequality. To undo the B implication the two quiet choices are opposites on the **same** axis.

For orthogonal axes put $f(x)=\arccos((1-x)/\sqrt{1+x^2})$. The A cap pairs give

$$
D_A=\left[\min\left\{
\arctan(1/t)-\arccos\frac{1-t}{1+t}-f(t),
\quad\arccos\frac{t^2}{1+t^2}-2f(t)
\right\}\right]_+ .
$$

In the first case one quiet choice is opposite the dim direction. In the second both are perpendicular to it. A quiet choice identical to the dim one is impossible. In B both quiet choices must be perpendicular to the dim direction, so

$$
D_B=[\pi-2\arctan u-2f(u)]_+ .
$$

No positive angle is certified by this argument if either gap is zero. The bound is on the diameter of the set of directions attained, even if there is a dark interval between them. Only for a continuous path of nonvanishing polarization can it immediately be interpreted as a path length. If a speed bound $\Omega$ on this path is independently established and the gate lasts $W$, its diameter is at most $\Omega W$. The same conclusion does not follow from a small total pulse energy.

## From the rate to a frequency of excursions

Write $\Delta=p(t,u)-q(1,u)-q(1,1)/2$. When neither excursion occurs the 60Y proof gives a nonpositive conditional score. On any exceptional realization, at each axis the dim corresponding count can exceed the full/dim crossed count by at most one. If both corresponding signs succeed, both crossed signs necessarily do too, since dimming cannot create a click at the same port. The extra full/full penalty is nonnegative. Summing over three axes and dividing by six bounds a single conditional score by $1/2$. Thus for positive $D_A,D_B$,

$$
\Pr\{\operatorname{diam}_A\ge D_A\ \text{or}\ \operatorname{diam}_B\ge D_B\}
\ge 2[\Delta]_+ .
$$

The table uses the exact model probabilities. At the dimmer mean of 0.02, choosing 10% and 45% instead would require at least 0.0655% of gates to have a 22.77° or 11.75° excursion. At mean 0.08 that same comparison has the wrong sign. The unproductive cases are retained in [the data](motion-data.csv). This frequency bound need not be tight.

## Calibration and partial polarization

There is a simpler conservative version for imperfect directions. Put $h=\sqrt{(1+c)/2}$ from 60Y and use the worst transmission ratios. A necessary diameter of the actual Stokes **vectors inside the ball**, in Euclidean norm, is greater than

$$
d_A=2[(1-t)/(1+t)-h]\qquad\text{or}\qquad d_B=2(1-2u)
$$

for the respective failures, when the bounds are positive. To see this, let $r_1,r_2$ witness the two strict reversals in A. Replace both by their midpoint. Each left side drops by at most $(1+t)\|r_1-r_2\|/2$. Average the two resulting inequalities with the weights proved in 60Z. The weighted left side is at most $(1+t)h$, proving the claim. For B use opposite quiet directions and average the two original inequalities directly. The dim term is at most $u$ and the signed full terms together contribute at most $\|r_1-r_2\|/2$. This gives $d_B$.

With the tolerances of 60Y these chord bounds become 0.01522 and 0.02030 approximately. They are dimensionless. They measure changes in both polarization direction and degree. The ideal angular values above must not be used as calibrated guarantees in this case.

## Independent checks and a possible rejection

The [program](motion.py) enumerates all signed cap pairs independently of the closed forms and searches an angular mesh of 361 to 360,001 points for the two direct intensity reversals. At the primary settings two samples in the $xy$ plane approach the A gap from above, one just before the dim $+x$ and full $-x$ powers cross and one just after the dim $+x$ and full $-y$ crossing. Place a threshold in each interval midway between those powers and require both thresholds. The B vector $(\sqrt{0.82},0.3,0.3)$ with threshold 0.4 supplies the partner. The raw counts are $(1,0,1)$ yielding a positive score even with excursion only $2\times10^{-7}$ radians above the A bound. A uniform positive gap cannot be improved at A with these premises. [Checks](motion-tests.csv) include random pure and partially polarized pairs and axis errors, seed 610203, tolerance $10^{-9}$. Finite simulations are checks, not the continuum proof.

Use the [predeclared two-million-pump test](angles-filter-protocol.md) if a **separate** calibration certifies excursions below the relevant chord limits on every admissible draw. The primary rejection rule and nominal power apply unchanged. If a fraction at most $e$ may violate the limits conditionally on past trials, replace the signed score bias $b$ in that rule by $b+0.2e$, since the signed mean is $0.4\Delta$. This version requires its own power calculation. Ensemble polarimetry alone does not supply such a per-trial guarantee. In particular a very weak time slice can carry large direction changes.

The remaining gap is physical. How does one constrain the influence of a weak slice without assuming its polarization is known precisely?
