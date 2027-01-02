# 83A · A chord for perfection and a triangle for accuracy

[Index](README.md) · [Prior work and test design](thresholdcurve-protocol.md) · [Program](thresholdcurve.py) · [Data](thresholdcurve-data.csv) · [Pairs](thresholdcurve-pairs.csv) · [Late measurements](thresholdcurve-checks.csv) · [Trials](thresholdcurve-trials.csv) · [Replay](README.md#replay)

Draw a line through the center of the blue curve. The two points where the line leaves the curve specify two possible first readings. Keep the result as one bit, along with a qubit. The later apparatus can still always rule out one incorrect phase at the precise point where a joint detector first becomes able to do so.

If we also care about the first mistakes when the task gets slightly harder, a triangle wins. Its three corners give the three possible early readings. The triangle in the picture is forced by the accuracy requirement, up to changing the names on its corners.

![The exact two-level operations form a curve of weights. A chord through the center suffices for perfect exclusion. The green triangle uses all three minima of the local error coefficient.](thresholdcurve.png)

In the equal-halves limit of the [bright-reference calculation](brighter.md), one line uses the points $(0.220410,0.389795,0.389795)$ and $(0.469285,0.265358,0.265358)$. Give them probabilities 0.546264 and 0.453736 to put their average at the center. This line's extra relative error begins at $0.066952\,x$, where $x$ measures the excess squared overlap. Using all three permutations of the first point instead reduces the coefficient to 0.057525.

## Which physical task?

A source chooses one of three labels uniformly. Each label gives a pure product of an early and a late state. Within each triple the vectors have norm one and the three cyclic overlaps are the same complex number, $e$ early and $\ell$ late. **Fix the early triple** with positive definite Gram and $|e|>1/2$. Require a perfect exclusion when the late triple brings the product overlap $g=e\ell$ exactly to $|g|=1/2$. Assume the promised late triple exists. The early device may send a qubit and ordinary flags to the final apparatus, with no other link or shared entanglement. The late apparatus may adapt to the ending. It must name a label to exclude on every trial. Every failure to answer counts as an error.

This is a design constraint on conditional pure inputs, stronger than checking perfect exclusion only at integer photon numbers that happen to overshoot the threshold. We will first classify the entire set of devices at equality, then compare their errors at nearby harder endings.

## All allowed weights

For $v_i\ge0$ with $\sum v_i=1$, let $G(v,z)$ have diagonal $(1-v_i)/2$, and entry $v_k z$ at $ij$ for cyclic $(i,j,k)$, with conjugate reverse entries. Write $o=(1/3,1/3,1/3)$. Then $3G(o,e)$ is the early input Gram. Define
$$
 F=3+\frac{8(1/4+2\Re e^3)}{4|e|^2-1}.
$$

**Classification.** Up to isometries on the qubit, the early operations consist of points on the curve

$$
 \boxed{\quad v_i>0,\qquad \sum_i v_i=1,\qquad \sum_i 1/v_i=F\quad}
\tag{1}
$$

with flag probabilities $c_j$ satisfying $\sum_j c_j v^{(j)}=o$. For each flag the early output columns have Gram $3c_jG(v^{(j)},e)$. The description is on the occupied span. It says which first operations admit a suitable final measurement. Unused flag values may be dropped.

**Why equality fixes all pair contributions.** Refine each early outcome to one Kraus operator. Refine the final effects to amplitude rows. In any perfect protocol each row is zero on the label it excludes. In the total prior-weighted Gram the sum of the three off-diagonal magnitudes is exactly $1/2$, half the trace. For an individual row the only possible nonzero pair has product magnitude at most half its squared norm. To saturate the total, every row has equal magnitudes on its surviving pair, and all contributions to a given pair have aligned phases. Grouping rows by the early flag gives $c_jG(v^{(j)},g)$, where $v_k$ is the fraction of that flag's probability spent excluding $k$. Divide off the nonzero late overlap on each edge and the input prior $1/3$ to get the claimed early Gram. The weighted center condition is completeness. The argument applies to arbitrary refinements, with integrals for continuous flags.

**Why the whole curve works.** Write $U=\sum_{i<j}v_iv_j$, $V=v_0v_1v_2$. Expansion gives
$$
 \det G(v,e)=\frac{4|e|^2-1}{8}(FV-U).
$$
Positive definiteness at $o$ gives $F>9$. On the open edges the determinant is negative, and at each vertex the surviving two-by-two block is indefinite. Within the simplex a qubit requires determinant zero, hence (1). Conversely the strict sublevel $\sum 1/v_i<F$ is convex and contains $o$. Along any ray from $o$ to (1), the determinant stays positive before the endpoint, so the matrix remains positive definite up to that point. At the endpoint the determinant has a nonzero gradient within the plane by strict convexity of $\sum 1/v_i$ and $F>9$. A matrix of rank at most one has all its cofactors zero. Therefore every boundary point gives **exactly rank two**.

Take two-row factors of the early Grams and compose with the inverse of the early input columns on their span. The center condition gives a complete instrument. At threshold, pair rows with amplitudes $\sqrt{v_k/2}(1,2g)$ on cyclic $i,j$ give each normalized conditional Gram exactly. For $|g|<1/2$ use [the sparse construction](twokept.md) with singleton rows to spend the unused diagonal. Thus preserving equality also preserves every easier ending of the same form.

**Can a device hide several operations behind one flag?** Suppose two independent early Kraus maps share a reported flag and the same late reading. Every complex linear combination must also give zero wrong probability, since each wrong output amplitude vanishes separately. Orthonormalize their early output column matrices for the Hilbert–Schmidt inner product. All normalized combinations then have trace-one Gram and give points on (1). On the two-dimensional coefficient space the pair weights are linear functions of the coefficient density matrix, as follows from the diagonal of $G$. Thus the pure coefficient states, a sphere, map affinely into the two-dimensional weight plane. Its image is a filled ellipse, a segment or a point. To see the filling, any point in the projected ball has a preimage that can move along a kernel direction to reach the sphere. Strict convexity of (1) allows only a point. By polarization the cross Gram of the two maps then vanishes. Each matrix has full two-dimensional range, contradicting orthogonality. Hence a reported flag has only one independent Kraus map on the span. For general classical output spaces apply the argument to densities of the finite-dimensional instrument with respect to its trace measure, almost everywhere.

One flag cannot suffice because $o$ is off the curve. Any chord through $o$ supplies two flags. This proves the one-bit result for the perfect boundary problem.

## Which admissible device is best just below perfect exclusion?

Let the late states change smoothly so $x=4|g|^2-1$ increases from zero. Let $\beta=1/4+2\Re g(0)^3>0$. Positive definiteness follows for the total Gram from the Schur product of a positive definite early Gram and a positive semidefinite late Gram with unit diagonal. In particular $\beta>0$ at equality. For each flag the minimized error divided by the uncompressed joint error is
$$
 1+xK(v)+O(x^2),\qquad
 K(v)=\frac{F-9}{16\beta}
   -\frac18\left(F+6-\frac{27}{F}-\frac4U\right).
 \tag{2}
$$
Average the coefficient using the flag probabilities. This time the early device can have three unequal weights, so [82X](weightspectrum.md) needs two independent variables.

Here is the calculation. Put $p=v+\delta$, $\sum\delta_i=0$, $M=\sqrt{\mathrm{diag}(p)}\,G(v,g)\sqrt{\mathrm{diag}(p)}$, and $h_i=v_i+3V/v_i$. In the gap identity (2) of [82Z](brighter.md), the general expression replacing the two-equal formula is
$$
 D=\tfrac14\sum_i h_i\delta_i^2+x\sum_{\rm cyclic}p_i p_j v_k^2,
 \qquad H=\sqrt{p_0p_1p_2\det G(v,g)}.
$$
This follows by expanding the trace and using $\sum\delta_i=0$. As before, $8H$ at $\delta=x=0$ is $8V\sqrt\beta>0$. The positive quadratic form makes $v$ the unique boundary minimizer and ensures a smooth minimizer nearby. The estimates are uniform on the compact curve. At $p=v$ one has $T=U$, and the determinant and the first ratio calculation in 82Z are unchanged. Thus the unoptimized spectral ratio starts with coefficient $(F-9)/(16\beta)$.

For $\delta=O(x)$ the relative change of the signed gap from its value at $v$ is
$$
 \tfrac12\sum_i\delta_i/v_i+\frac{\sum_i h_i\delta_i^2}{4xV}+O(x^2).
$$
Indeed the derivative of the cyclic sum at $v$ in coordinate $i$ is $V(1/v_i-1)$, and the log derivative of $H$ is $1/(2v_i)$. With $c=(\sum 1/(v_i h_i))/(\sum 1/h_i)$ the minimizer has
$$
 \delta_i=-xV(1/v_i-c)/h_i+O(x^2).
$$
Squaring the gap subtracts $V\sum(1/v_i-c)^2/(2h_i)$ from the coefficient. For an explicit check, $\sum_{i<j}h_i h_j=4U$ and
$\sum_{\rm cyclic} h_i v_i^2(v_j-v_k)^2=U^2+6UV-27V^2-4V$. The weighted variance formula gives (2).

**Choosing the point.** Minimizing $K$ means maximizing $U$, or equivalently $V$ at fixed $F$. At an extremum of $\log V$ with the two constraints in (1), all $v_i$ solve the same quadratic by Lagrange multipliers. Thus two are equal. The possibilities, up to permutations, are $(y,1,1)/(2+y)$ and $(1,y,y)/(1+2y)$ with $0<y<1$ determined by $F=5+2(y+1/y)$. The first product is larger because
$$
 (1+2y)^3-y(2+y)^3=(1-y)^3(1+y)>0.
$$
This selects exactly the smaller root of [82W](twokept.md). Its coefficient is strictly positive by the two-equal formula of 82Z. Only its three permutations minimize (2). Their average can be the center only with equal total probability at each. Two flags therefore cannot attain the smallest coefficient. The necessity holds for this threshold-preserving class, including classical random choices when the choice is counted in the flag. It does not prove optimality among early operations allowed a small error at the boundary.

## Reproduction and an apparatus test

Run `python3 LocalExchange/thresholdcurve.py` in the [replay environment](README.md#replay). The code finds the boundary by eigenvalue bisection with interpolation, without using (1). [900 points](thresholdcurve-data.csv) from five settings give the required reciprocal sum. Moving 7% inward forces a third level and moving 7% outward gives a negative eigenvalue. [450 two-flag instruments](thresholdcurve-pairs.csv) implement the early maps on columns, tensor in the late triple and measure the product. Completeness, Gram and final normalization errors are below $10^{-9}$. An initial programming error took one eigenvector coordinate instead of the occupied rows, creating a singular input matrix. The corrected program checks all three stages.

The [independent late optimization](thresholdcurve-checks.csv) solves both signed-root score equalities numerically without inserting the coefficient. For equal halves the largest deviation of the scaled coefficient is $1.36\times10^{-4}$ at $x=10^{-3}$, $1.36\times10^{-5}$ at $10^{-4}$ and $4.49\times10^{-5}$ at $10^{-5}$. The last deterioration is consistent with cancellation in comparing two tiny errors. The coefficient proof does not use those fits.

For a proposed diagnostic prepare product triples with $e=\ell=2^{-1/2}\exp(i\log(2)/(2\sqrt3))$ and the 30-degree chord in the plot. These are normalized three-dimensional preparations, with no Poisson sampling. Calibrate complex overlaps independently, isolate the qubit and flag, and count every missing answer as wrong. Mixing the first two final amplitude rows through 0.10 radians gives error $\sin^2(0.10)/3=0.00332224$ after averaging the flags. With absolute rate uncertainty 0.000020 reject the ideal implementation on at least two mistakes out of 2,008 independent trials. The [binomial calculation](thresholdcurve-trials.csv) gives size 0.000785 and power 0.990016 against that single specified fault. It includes 30,000 simulated repetitions, seed 83001. The other angles are deterministic checks. No laboratory trial or calibration is claimed. This fault test cannot certify the infinitesimal coefficient or the dimension independently.

**Assessment.** The curve, a chord and a triangle replace a search over instruments for this promised task. Ordinary quantum theory supplies all underlying amplitudes and probabilities. A receiver on actual integer counts may have a small margin of slack. The next question is whether that slack can change the leading penalty.
