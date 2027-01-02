# 73T · Three energy readings form a triangle

[Index](README.md) · [Prior work and test design](threeenergies-protocol.md) · [Program](threeenergies.py) · [Data](threeenergies-data.csv) · [Subdivision](threeenergies-subdivision.csv) · [Triangle](threeenergies-triangle.csv) · [Power](threeenergies-power.csv) · [Trials](threeenergies-trials.csv) · [Replay](README.md#replay)

**Draw three arrows 120 degrees apart, one for each meter. Give each arrow the length of its energy reading, then add them.** If the three readings are equal the arrows cancel. If just one meter gets everything the tip reaches a corner. Put a dot at the tip for each launch.

![Areas of dots encode probability. Two distributions have the same mean squared length, but the pattern of points near the corners differs.](threeenergies.png)

Both pictures have total energy two. On the left, two equal amounts of one each go independently to random meters. On the right, the amounts are $4/3,1/3,1/3$. The mean squared length is two in both pictures. A measurement of the spread alone would suggest the same elementary amount for both. **The corners distinguish them.** If the arrow has length r and angle t from the first corner, score it $r^3\cos(3t)$. This gives positive weight toward all three corners and negative weight toward the opposite sides. The averages are 2 and $22/9$.

The arithmetic below gives a test for a common amount without assuming photons, knowing a count distribution or asking a meter to tell perfect silence from a tiny signal. The price is a substantial assumption about **what happens when the outputs are subdivided**. We give a fractional counterexample that passes the averages when this assumption fails.

## What the meters have to do

Use three equal output channels on a single narrow tone and calibrated, nonnegative, additive analog energy meters. Divide readings by an arbitrary reference energy so the values $Y_0,Y_1,Y_2$ are dimensionless. Assume finite total on each trial, with no requirement of finite mean.

Assume the experiment extends to $n=3^j$ equal cells for all positive j. At each resolution the measured vector is invariant in law under all permutations. Adding adjacent triples reproduces the whole coarser distribution. Equivalently one may postulate a consistent interchangeable random measure of energy as in [35K](../OutcomeGeometry/refine-proof.md). No independence of meter readings, split particles or simultaneous measurements of incompatible arrangements is postulated. These hypotheses go beyond equal **average** energies.

Let $\zeta=e^{2\pi i/3}$, set $M=Y_0+Y_1+Y_2,\ Z=Y_0+\zeta Y_1+\zeta^2Y_2$, and take $w=\max(1,M)^{-3}$. Three bounded population averages suffice,
$$
 U=\mathbb E[w M],\qquad
 V=\mathbb E[w|Z|^2],\qquad
 W=\mathbb E[w\operatorname{Re}Z^3].
$$
The normalization keeps each integrand within $[-1,1]$ even at very high power. The arrows are bookkeeping for meter readings. Their 120-degree separation is not a physical polarization angle or a required phase lock. Without complex arithmetic use $d_j=Y_j-M/3$ and the identities $|Z|^2=(3/2)\sum d_j^2$ and $\operatorname{Re}Z^3=(9/2)\sum d_j^3$.

**Result.** $UW\ge V^2$. With $U,V>0$ equality holds exactly when every level has the distribution of a random finite number of equal amounts
$$
 c=V/U
$$
independently allocated to its equal cells. In particular $M/c$ is a nonnegative integer almost surely. The distribution of that integer remains free. The case $U=0$ is vacuum. The case $U>0,\ V=0$ allows purely continuous equal division, which gives no positive step.

At a single angular frequency $\omega$ this infers a candidate action $c E_{\rm ref}/\omega$. For a finite set of frequencies one can first divide every reading by its own $\omega$ and by a reference action, then pool the three averages. Equality with positive V now tests the **same** step across the sampled tones, assuming subdivision separately within each. It does not extend to untested frequencies or set the numerical value of a universal action. The [controls](threeenergies-data.csv) include examples with action 1 at both frequencies and with 1.05 at the second.

## Why this works

Start with a fine row of n values $x_a$ of total M and write $Q_j=\sum_a x_a^j$. Given the unordered row, assign its entries uniformly without replacement to equal thirds. Give them the labels $u_a=1,\zeta,\zeta^2$ of the chosen thirds. This reproduces the coarse readings by permutation and grouping. For distinct slots,
$$
 \mathbb E[u_a\overline{u_b}]=\mathbb E[u_a^2 u_b]=-1/(n-1),\qquad
 \mathbb E[u_a u_b u_c]=2/((n-1)(n-2)).
$$
The first follows because the sum of labels is zero and each has modulus one. For the second, expand the cube of their zero sum, using $u_a^3=1$. Expanding the measured expressions now gives
$$
 \mathbb E[|Z|^2\mid\{x_a\}]=\frac{nQ_2-M^2}{n-1},\qquad
 \mathbb E[\operatorname{Re}Z^3\mid\{x_a\}]
 =\frac{n^2 Q_3-3n M Q_2+2M^3}{(n-1)(n-2)} .
$$

**What one finite resolution proves.** For a known n these equations can be inverted. Use
$$
 \widehat Q_2=\frac{(n-1)|Z|^2+M^2}{n},\qquad
 \widehat Q_3=\frac{(n-1)(n-2)\operatorname{Re}Z^3+3nM\widehat Q_2-2M^3}{n^2}.
$$
They are unbiased for the fine power sums conditional on the unordered row. Thus the average of $w(\widehat Q_3-2c\widehat Q_2+c^2 M)$ equals the expected weighted sum of $x_a(x_a-c)^2$ over **finite cells**. This works with uniform random grouping of a fixed list even without a hierarchy if grouping leaves the amounts unchanged. An occupied cell can hold more than one physical deposit. This finite comparison tests the amounts in those cells only.

**Pass to arbitrarily fine resolution.** Couple the rows by their grouping law. Every finite set of levels can be constructed by drawing the finest row and summing, giving a consistent probability law on the infinite tree. On each history the nonnegative consistent row masses define a finite measure on infinite ternary addresses. Let its positive atom sizes be $a_i$ and its remaining diffuse mass be D. For $j=2,3$, $Q_j$ decreases to $\sum_i a_i^j$. Indeed, after division by $M^j$ it is the probability that j samples from the normalized measure share the current address prefix. The limiting event is equality of addresses. At $M=0$ everything vanishes. The displayed conditional identities and bounded convergence therefore give
$$
 V=\mathbb E[w\sum_i a_i^2],\qquad W=\mathbb E[w\sum_i a_i^3].
$$
For every trial-independent $c>0$,
$$
 W-2cV+c^2U
 =\mathbb E\left[w\left(c^2D+\sum_i a_i(a_i-c)^2\right)\right]\ge0 .
$$
Minimize at $c=V/U$. When the minimum is zero with $c>0$, D must vanish and every positive atom must equal c. The number is finite since M is finite. At any sufficiently fine level on such a history the atoms occupy distinct cells. Conditional on the total, permutation symmetry places these distinct locations uniformly without replacement. At any fixed coarser resolution that allocation tends to independent uniform allocation, because the collision probability for a fixed number of samples vanishes on refinement. Consistency fixes the coarse law. The converse follows immediately by assigning independent cube roots to each equal term, or by the same formulas.

This uses [known power-sum and random-measure arguments](threeenergies-protocol.md). The weights also say precisely what small error means. If the displayed nonnegative mean is at most $\epsilon$, the weighted expected mass in atoms with $|a_i-c|\ge t$ is at most $\epsilon/t^2$ and the weighted diffuse mass at most $\epsilon/c^2$. The weight deliberately downplays very bright pulses. It cannot upper-bound their unweighted mean cost.

## A false positive without refinement

Take a uniformly random permutation of
$$
 (1+1/\sqrt3,\ 1-1/\sqrt3,\ 0).
$$
Every launch has $M=|Z|^2=\operatorname{Re}Z^3=2$. The three population averages exactly match the two equal units. Nevertheless neither positive reading is an integer.

This symmetric triple cannot even be obtained by grouping **six** interchangeable nonnegative cells in pairs. If three or more cells are positive there is a positive chance all three groups are occupied. If at most two cells are positive there is a positive chance just one group is occupied. The triple always has exactly two occupied groups. This is an observable failure of extendibility. The full triple distributions also differ. The three averages alone would miss it.

## A prospective experiment

Independently calibrate three matched energy integrals in the same units, including baselines, nonlinearities, timing windows and out-of-range behavior. Randomly swap paths and compare direct and grouped measurements at several resolutions. Include blank, tiny and saturated trials. If clipping or unmonitored loss cannot be bounded, report the test as inconclusive. Finite repetitions cannot verify an infinite hierarchy.

For the [registered comparison](threeenergies-protocol.md) test a preselected unit $c=1$ using the mean of $w(\operatorname{Re} Z^3-2|Z|^2+M)$. It lies in $[-3,2]$ since $|Z|\le M$. With independent launches, reject a common step of one and the stipulated routing hypotheses when the observed mean exceeds $.003+5\sqrt{\log(1000)/(2n)}$. The .003 is a required bound on the mean score bias, to be obtained by propagation through the calibrated readings. The one-sided size is at most .001. Fitting c to the same trials is exploratory. To test a learned value use separate training trials and allow uncertainty in c.

The two pictures predict score 0 and $1/18$. [150,000 launches](threeenergies-power.csv) suffice for .999 power with the adverse allowance. At the primary 250,000 launches [simulation](threeenergies-trials.csv) gives −.00062 and .05568 versus the cutoff .02158. The fractional control scores zero. The [code](threeenergies.py) compares real and complex evaluations, direct assignment and power sums. It checks all 34,650 ordered equal groupings of each of three 12-cell rows, plus [smaller arrays](threeenergies-subdivision.csv). No laboratory measurements were made.

In ordinary quantum optics the single-input splitter sends each of n identical energy quanta to one of three paths with equal probability in the count law. A classical model of independently allocated equal grains also passes. A continuously divisible noiseless wave supplies equal thirds and $V=0$. The triangle removes a need to read exact zeros or assume a Poisson source. **It gives a conditional explanation of the distribution of amounts.** It leaves unexplained the physical origin of interchangeability, the energy calibration and the appearance of a particular record.
