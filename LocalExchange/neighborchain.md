# 83E · A shared phase can lower the price of memory

[Index](README.md) · [Prior work and test design](neighborchain-protocol.md) · [Program](neighborchain.py) · [Data](neighborchain-data.csv) · [Enclosures](neighborchain-boxes.csv) · [Allocations](neighborchain-allocations.csv) · [Branches](neighborchain-checks.csv) · [Tails](neighborchain-tails.csv) · [Replay](README.md#replay)

**A receiver can improve its answer by declining to count the early photons exactly.** This is possible even though the two memory levels it keeps differ by just one photon. Both alternatives have the same total when combined with the late light. That lets the receiver use their relative phase at the end.

Here is the gain we can prove. Take a signal averaging 0.463 photons and send three quarters of both signal and reference early. As the reference grows bright, the smallest relative penalty for a qubit that first records the early total starts at about $203.05/R$. One fixed qubit with charges zero and one can achieve about $109.82/R$. Here $R$ is the mean number of reference photons. That removes **about 46% of the leading extra error**. It does not remove 46% of all errors.

![Each early number is shared between two neighboring pairs. The resulting leading error coefficient lies below the lower bound for recording the early count throughout a narrow range of signal strengths.](neighborchain.png)

The construction's main weakness is severe. It uses an intentionally narrow range of early counts. At $R=131{,}072$, the early counts outside this range still have probability about 4%. The receiver guesses on such inputs. Our proof supplies a counterexample to extending the **asymptotic** bound. This particular implementation would be poor in a moderate-power laboratory test.

## What is fixed and what is proved

Use [83D](twonumbers.md). Three equally likely signal phases, no independent phase standard, a single common phase for both portions, proportional split $f=3/4$, invariant classical labels, no preshared entanglement or hidden link. A single fixed pair of coherent levels carries charges 0 and 1. General number-covariant instruments are available. Every launch must name a phase to exclude. The cost is the probability of naming the true phase, counting any missing answer as wrong.

Define $\mu_*=2\log(2)/3$. Fix any signal mean $\mu$ with
$$
 0.998\le h=\mu_*/\mu <1.
$$
Use the continuous boundary $\nu=\log(2)/(-\log|z|)$, last fallible count $L=\lceil\nu\rceil-1$, $\alpha=\nu-L$ and moments $S_j=\sum_{k\ge0} h^k(k+\alpha)^j$ of [83B](shiftedtarget.md). The receiver constructed below has all-launch error $Q$ satisfying
$$
 R\left(\frac QJ-1\right)=3\mu K_{\rm pair}
 \frac{S_3-S_2^2/S_1}{S_2}+o(1),
 \qquad 0.154162<K_{\rm pair}<0.154163 .
 \tag{1}
$$
Here $J$ is the joint optimum. [83C](memoryprice.md) proves the optimum for a qubit that records the early count with $0.285035<K_f<0.285036$ in place of $K_{\rm pair}$. Every factor common to the two coefficients is strictly positive and bounded away from zero for fixed $\mu$. Thus (1) beats **all** such count-resolving devices for sufficiently large $R$. If each portion has its common phase independently averaged, observing its number is free and the old bound applies. For a shared phase, (1) is an upper bound on the optimal error. No optimality claim is made for the coherent design itself.

## 1. Certify the two-number solution

Use the definitions $A,B,p,e,g_*,C,Z$ of [83D, Eqs. (1)–(3)](twonumbers.md) with $d=1$, $s=5/4$ and $N_*=\nu-S_2/S_1$. In the limit hold $a=n/\nu$ fixed in $[0.746,0.756]$. Then $z\to1$,
$$
 e\to e_a=2^{-a}\exp(ia\theta),\quad g_*\to g_0=\exp(i\theta)/2,\quad
 \theta=\log(2)/\sqrt3 .
$$

Put $v=(1,1,1)/3+r(-2,9/4,-1/4)$, with $r>0$ at the [83A boundary](thresholdcurve.md). Write $H=G(v,e_a)$ for the normalized early Gram there. In the label Fourier basis $\widehat H$ has diagonal $q_i>0$ equal to the three residue probabilities. We seek rank-one $A,B$ with these same Fourier diagonals and $H=pA+(1-p)B$. The existence at the limit is also a consequence of [Girard et al., Proposition 13](neighborchain-protocol.md). We need a well-conditioned choice and its continuation.

Take $k$ in the kernel of $\widehat H$. Any candidate Fourier column $b$ has $|b_i|^2=q_i$ and $\sum_i\bar k_i b_i=0$. Fix $b_0=\sqrt{q_0}$. Write $L_i=|k_i|^2q_i$. The two possible triangles are
$$
 X=\frac{L_0+L_1-L_2}{2L_0},\quad
 Y=\sqrt{L_1/L_0-X^2},\quad
 \bar k_1 b_1=-\bar k_0 b_0(X\pm iY),
$$
with the remaining term fixed by closure. The two projectors span the allowed line in the rank-two face. To see this, the three diagonal functionals on that face are independent. Their compressed coordinate vectors in dimension two have three distinct rays because each kernel entry is nonzero. The corresponding three rank-one projections are linearly independent, since a straight line meets the qubit sphere in at most two points. Thus fixing the three diagonals leaves one real dimension. Its endpoints are rank one, and $\widehat H$ is between them. Project onto the difference of the two endpoints using the real trace inner product to find $p$. Assign the larger weight to the smaller early number.

The [interval calculation](neighborchain-boxes.csv) proves throughout this closed range that $Y>0$, the endpoints are distinct, $0.65<p<0.71$, and $\min v_i>0.12$. At $a=3/4$ it also gives $0.677575<p<0.677576$ and the bounds on $K_{\rm pair}$ and $K_f$ in (1). The quadratic evaluation uses [83D's formula](twonumbers.md#local-error-calculation). Explicitly set $W=(T-\eta D)\circ C(g_0/e_a)$ and $G=G(v,g_0)$. Form the matrices
$$
 M(y)_{ij}=2|G_{ij}+y W_{ij}|^2-(G_{ii}+yW_{ii})(G_{jj}+yW_{jj}) .
$$
Minimize the degree-two coefficient in $(v+y u)^{\mathsf T}M(y)(v+y u)$ over $\sum u_i=0$. Multiplication by $2/(v_0v_1v_2)$ gives $K_{\rm pair}$ by the factored gap identity. This is a two-by-two linear solve with positive determinant, checked by enclosures. The comparator uses the smaller-root expression directly.

**Why the exact finite-power solution continues.** In the Fourier basis at finite $R$, the normalized diagonal of each term on the left of 83D (3) is fixed by convolution to that of $C(g_*)/3$. The right has the same diagonal since $Z$ is circulant. Only the three complex off-diagonal equations remain. The variables are the radius $r$, the mixing weight $p$, and two relative phases per rank-one term. At the limit, undo the common late entrywise factor. Changing $p$ or the phases stays tangent to rank at most two. Changing $r$ is transverse since the reciprocal sum increases strictly on this ray and the determinant crosses simply. Any kernel of the six-variable derivative therefore has $\dot r=0$.

Differentiate $pA+(1-p)B=H$ and apply it to the kernel vector. The two rank-one columns are independent. Each differentiated column must be perpendicular to the kernel. At fixed diagonal this is exactly the infinitesimal triangle equation, which has only the zero solution after fixing the overall phase because $Y>0$. Then $\dot p=0$ also. The implicit function theorem and compactness give a smooth choice near each limiting split with uniform bounds, enough for all large powers on the specified band. Local charts may be chosen independently for different classical flags. This argument does not rely on the observed convergence of a nonlinear solver.

## 2. Share each early number exactly once

Use all early numbers from $a_0=\lceil0.746\nu\rceil$ through $a_1=\lfloor0.756\nu\rfloor$. For each edge $(n,n+1)$ of this interval, the preceding calculation gives $p_n$. Let $u_n$ be the fraction of number $n$ used on the edge starting at $n$. Choose
$$
 \rho_n=\frac{(N_*-n)f}{(n+1)(1-f)},\quad
 d_n=\frac{1-p_n}{p_n\rho_n},\quad
 u_{a_0}=1,\quad u_{n+1}=1-d_n u_n .
$$
Only edges with $n<a_1$ are used. As $R$ increases the uniform limit of $\rho_n$ is $3(1-a)/a$ with $a=n/\nu$. Thus $0<d_n<0.6$ for sufficiently large $R$. Each edge consumes $u_n$ from number $n$ and $d_nu_n$ from number $n+1$. The recursion leaves all fractions nonnegative and sums them to one at every interior number. Assign the remaining $u_{a_1}$ and all outside numbers to a uniform guess. For small powers where the construction fails one may guess on every launch.

The flag consists of the lower number $n$ and one of three cyclic label rotations. For its Kraus map use the corresponding row on number $n$ scaled by $\sqrt{u_n}$, outputting charge 0, and the companion row on number $n+1$ scaled by $\sqrt{d_nu_n}$, outputting charge 1. Both have charge shift $-n$. No record says which member of the pair was present. Within either sector the three rotated rows are complete on its occupied span by 83D (2). The cross terms of the summed effects vanish because the output charges are orthogonal. Complete the instrument arbitrarily on unoccupied inputs. This is a single covariant instrument on the whole source. Its final reading can be chosen by the flag and the measured combined total.

Crucially, setting the ratio to $d_n$ makes the lower allocation's conditional weight at the hypothetical target equal to $p_n$. It does not require setting it separately at each real ending.

## 3. Bound the easy endings and both tails

The joint error is exponentially small. Even a very small unconditional loss on an easy ending could invalidate (1). Write $I(x\mid m)=x\log(x/m)+m-x$ for the Poisson rate at count $x\nu$ with asymptotic mean $m\nu$. The joint exponential rate in units of $\nu$ is $I(1\mid 1/h)$ by [82Z](brighter.md). On the stated range it is below $0.0000021$. The early mean in these units is $0.75/h$. At the two early edges $I(0.746\mid 0.75/h)$ and $I(0.756\mid 0.75/h)$ both exceed $0.000012$. For the total, $I(1.006\mid1/h)>0.000007$. These bounds follow by monotonicity in the mean and, for instance, $I(x\mid m)\ge (x-m)^2/(2\max(x,m))$. Rounding by one does not affect the rate. Poisson tail bounds therefore permit a wrong answer on every outside count, the single unfinished edge, and every total above $1.006\nu$ at a cost $o(J/R)$. No trial has been dropped.

For the remaining easy totals put $u=(N-\nu)/\nu\in[0,0.006]$. At fixed $a=n/\nu$ let $G=G(v,g_0)$ and $B'=B\circ C(g_0/e_a)$ using the normalized second component. Apart from a positive scalar, the limiting conditional Gram is
$$
 (G+u\,b B')\circ C(2^{-u}e^{iu\theta}),\qquad
 b=(1-p)/(1-a)<1.5.
$$
This uses the exact affine dependence of adjacent allocation odds on $N$. The cyclic sum of $B'$ is $g_0$ and its trace is one.

Replace the off-diagonal entries by minus their magnitudes, keeping the diagonal, to obtain the real comparison matrix $M(u)$. Positivity gives perfect exclusion by the [three-state criterion](thresholdcurve-protocol.md). At zero the matrix is the Laplacian with edge weights $v_k/2$. Its kernel is the constant direction and the gap on its complement exceeds $0.18$. Write $\mathbf1=(1,1,1)^{\mathsf T}$.

* The change of the diagonal is bounded by $ub B'_{ii}$. Off-diagonal magnitude changes are bounded by $u(b|B'_{ij}|+\log(2)|G_{ij}|)$. The vector of absolute row sums of $B'$ has norm at most $\sqrt3$ by positivity and trace one. For the off-diagonal part of $G$ the analogous norm is at most $1/\sqrt2$ since its row sums are $(1-v_i)/2$. Hence $\|M(u)-M(0)\|$ and $\|M(u)\mathbf1\|$ are both at most $3.1u$. The complement block has gap at least $0.18-3.1u$.
* The inequality $|z+w|\le |z|+\Re(\bar z w)/|z|+|w|^2/(2|z|)$ on each edge, together with the cyclic sum, gives
$$
 \mathbf1^{\mathsf T}M(u)\mathbf1
 \ge (1+bu)(1-2^{-u})-
 2 b^2 u^2\sum_{\rm cyclic}|B'_{ij}|^2/v_k
 \ge 0.69u-12.5u^2 .
$$
Here $\sum |B'_{ij}|^2\le1/3$ over the three edges, and $v_k>0.12$.

The Schur complement in the unnormalized constant direction is at least
$0.69u-12.5u^2-(3.1u)^2/(0.18-3.1u)>0$ for $0<u\le0.006$. Thus away from a small neighborhood of zero the exact finite matrices also work by uniform convergence.

**Inside that neighborhood**, the signed root gap minimized over spectral weights is smooth by [83C](memoryprice.md). At the target the apparatus has the exact joint gap. Its first variation in the difference between the actual and matched matrices is zero, since the normalized traces and cyclic sums coincide. The derivative assertion follows on the difficult side from the common supporting functional and extends smoothly through zero. Thus for $x=4|g|^2-1$ and $s_*=4|g_*|^2-1=O(1/R)$, the gap equals the joint signed gap plus $O((x-s_*)^2)$ uniformly. For $x\le0$ sufficiently small it is at most $c' x+C/R^2$ with $c'>0$. All easy integers beyond the first are perfect for sufficiently large $R$. The first may have error $O(R^{-4})$, multiplied by a mass of order $\Pr(N=L)$. This also costs $o(J/R)$, including exact lattice alignment.

## 4. Sum the difficult endings

At $N=L-k$, each edge has conditional probability
$$
 u_n P_N(n)+d_nu_n P_N(n+1).
$$
Those probabilities include all three rotations. For fixed $k$ their sum tends to one. Under these weights $n/\nu$ concentrates at $f$ because the allocations are binomial and each is used at most once. The leading local coefficient of [83D](twonumbers.md#local-error-calculation) therefore tends to its value at $f$. For positive limiting shortfall $t=k+\alpha$ the excess divided by $(3\mu/R)^3$ tends to $c^2 K_{\rm pair}\,t(t-b_*)^2$ along each converging lattice subsequence. At limiting shortfall zero the scaled excess tends to zero by the same smooth gap bound.

For $k$ up to a small fixed fraction of $\nu$, the squared cost difference is bounded by a constant times $(1+k)^3/R^3$ on the paired branches, using the preceding second-order gap difference and the joint gap $O((1+k)/R)$. The conditional bound need not hold on the guess branches, already charged separately. Farther difficult counts have exponentially smaller mass than $\Pr(N=L)$. The ratios $\Pr(N=L-k)/\Pr(N=L)$ are bounded by a geometric sequence for each fixed $h<1$. Dominated summation, then division by the joint sum from [82Z](brighter.md), gives (1). This limiting argument is not uniform as $h$ tends to one.

## Reproduction, tests that failed and scope

Run `python3 LocalExchange/neighborchain.py` in the [replay environment](README.md#replay). No randomness. The first part uses integer endpoints in units of $2^{-128}$. Every operation rounds outward, including square roots via integer square root. The series for $\log 2$ uses 45 terms of twice the inverse hyperbolic tangent series at $1/3$. The exponential, sine and cosine recurrences have arguments of magnitude below one and omitted tails below one unit of the scale. The radial root uses the monotone reciprocal sum. Each [box](neighborchain-boxes.csv) represents $[a,b]$ divided by its listed divisor. Reported bounds on the last six columns are in millionths. The 640 boxes cover the entire band. Central coefficients are asserted before any floating-point simulation.

The second part solves the six conditions numerically across entire windows at $\mu=0.463$. [Early maps and loads](neighborchain-data.csv) agree with the intended matrices and completeness within $10^{-9}$. [Reversing the orientation](neighborchain-allocations.csv) tries to spend more than twice the second input at the first step for each tested power. The earlier 2,000-term geometric sum gives a target near 850 here, against 1,025.74 from exact geometric moments. The program keeps both values and uses the latter. For $m=h/(1-h)$ the first three raw moments of a zero-based geometric count are $m,m+2m^2,m+6m^2+6m^3$. Add $\alpha$ before taking the required ratios. The previous sums at $\mu\ge0.5$ converge much faster.

For $R=131{,}072$ the [conditional measurement checks](neighborchain-checks.csv) give a scaled relative penalty of 118.43 against 117.75 predicted at $k=500$. The $k=3$ comparison still misses by about 12%. At this power the bound on guess-branch mass is 0.04081. The table reports a conservative upper bound including the entire final count of the early band. The [rate checks](neighborchain-tails.csv) show why the narrow band proof fails for mean 0.47 and 0.5. A local gain there is insufficient to claim a gain on the actual pulse.

**Decision.** Recording the early count exactly can be strictly costly, even when both receivers retain two coherent levels. A shared phase can be used across allocations without a second reference. This is a comparison of quantum apparatus choices. It derives neither a discrete energy unit nor the measurement probability law. The [two-allocation diagnostic](twonumbers.md#what-survived-the-direct-checks) tests a particular coherence-erasure fault. No practical measurement of the all-launch coefficient is claimed.
