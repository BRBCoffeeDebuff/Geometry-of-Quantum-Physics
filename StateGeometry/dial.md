# 23A · How far can one clock hand take us?

[Study record](README.md) · [Earlier results and search limits](screen.md) · [Frozen tests](protocol.md)

Put equal amounts of light into the two arms of an interferometer. Keep that balance fixed. In ordinary two-path optics one dial can make either output bright, or give any intermediate split. A **stronger** claim is that this one dial can prepare every pure state with equal arm weights. What if the state has more directions than the dial can reach?

Imagine two clock hands turning at different speeds. The dial can change both angles. It cannot move any of the first hand's length into the second. A target that puts everything into the shorter hand is hard to reach, however long we turn the dial.

**The best possible match to the hardest target is 100% for a complex bit and about 85.36% for a quaternionic bit** when we may design the best one-parameter rotation of the whole balanced space. This is a limit on what one control can prepare. A single perfect interference fringe is possible in either geometry.

![A perfect fringe conceals a missed direction. An optimized clock still misses its hardest target. Repeated records distinguish clock sampling from uniform directions.](dial.png)

Left, two hands turning together give a perfect fringe at the original analyzer. Another allowed analyzer always gives 50%. Middle, turning the hands five and seven times per cycle optimizes the worst target in four balanced coordinates. Right, this same dial imitates a uniform sphere in a two-trial check but fails in a four-trial check. All curves and bars are calculated predictions.

## What has to be assumed about a state?

Identify two preparations if every allowed test gives identical outcome frequencies. Assume ordinary classical random preparation gives convex mixtures, with affine individual outcome probabilities. First work with a real unit ball $B^d$ of normalized states $r$. Its surface consists of pure preparations. For each unit vector $a$ allow an analyzer certain at $a$ and impossible at $-a$. Then

$$
P(+|a,r)=\tfrac12(1+a\cdot r).
$$

Indeed an affine effect $c+b\cdot r$ in $[0,1]$ has $\|b\|\le\min(c,1-c)$. The two calibrations force $c=1/2$ and $b=a/2$ by equality in Cauchy–Schwarz. Thus the probability rule follows here from convex operational assumptions and a chosen geometry. All directions separate points. Half the Euclidean distance is the largest difference of plus probabilities over such analyzers. A reversible mixture-preserving map is an affine automorphism fixing the center of symmetry, hence orthogonal. The available reversible controls may be a subgroup.

**One known way to justify the ball.** Take a finite-dimensional compact convex bit with every state a mixture of at most two perfectly distinguishable pure states, every pure state equivalent under reversible maps and all ordered distinguishable pairs equivalent. Use the [Barnum–Hilgert result](screen.md#supplement-before-replacing-the-ball-postulate). Its geometry is short. Average over the compact symmetry group to get an invariant origin and inner product. The origin is interior since the pure orbit spans the body and no supporting hyperplane can contain its average without containing it all. Pure states have one radius. A decomposition of the origin into a pair must use opposite equal-radius points with equal weights. Pair symmetry makes **every** distinguishable pair antipodal. Every state now lies on a radius joining such a pair. Since a neighborhood of the origin belongs to the body, every direction has the same pure endpoint distance. This is the ball, up to coordinates. A symmetry of single pure states alone does not justify the pair step in this proof.

### Real, complex and quaternionic comparisons

For a normalized pair $(a,b)$ over $\mathbb R,\mathbb C$ or the quaternions $\mathbb H$, identify common unit multiplication on the **right**. The corresponding real arrow is

$$
r=(|a|^2-|b|^2,\;2a\bar b).
$$

It has norm one. In the chart with $a\ne0$ make $a$ real positive by the right phase. Then the first coordinate fixes $a$ and the rest fix $b$. The remaining pole is a single ray as well. Expanding the squared inner product with another pair $(c,d')$ gives

$$
|\bar a c+\bar b d'|^2=\tfrac12(1+r\cdot r').
$$

The cross term follows by cyclic invariance of the real part of a quaternion product. Interchanging left and right phase conventions without changing coordinates can alter the quaternionic arrow. Mixtures give the whole ball because every interior point lies between opposite pure arrows.

| Scalar system | Real coordinates of normalized pure rays after removing phase | Mixed coordinates $d$ | Balanced pure set | Continuous single dial |
|---|---:|---:|---|---|
| Real pair | 1 | 2 | Two points | Cannot switch between them |
| Complex pair | 2 | 3 | Circle | Reaches all with a nontrivial winding |
| Quaternionic pair | 4 | 5 | Three-sphere in four real coordinates | Misses some directions |
| General ball | $d-1$ | $d$ | Sphere in $d-1$ coordinates | See bound below |

The first coordinate is the path imbalance. Fixing it to zero gives the balanced sphere. At any other fixed imbalance strictly between −1 and 1 the transverse radius is reduced, and rescaling gives the same orbit problem. The poles have no phase to determine. A one-dimensional classical bit has no balanced pure state.

For the complex pair choose $(a,b)=(\sqrt p,\sqrt{1-p}\,e^{-i\theta})$. Its transverse coordinates are $2\sqrt{p(1-p)}(\cos\theta,\sin\theta)$. A matched balanced analyzer at zero gives $(1+\cos\theta)/2$ for $p=1/2$. This is also the shortest conventional complex calculation, $|(1+e^{-i\theta})/2|^2$. It recovers [ordinary wave recombination](../TemporalPaths/waves.md). A two-level real theory with only one real number per path lacks the continuous balanced circle. A real representation with two quadratures per path and a common quarter-turn can encode the complex theory.

## Technical appendix · A sharp reach bound

Fix a path axis and write $n=d-1$ for the number of real transverse coordinates. Let $R(t)$ be a continuous orthogonal representation of addition of angles modulo $2\pi$ on those coordinates. This means $R(s+t)=R(s)R(t)$ for **all** angles. No bandwidth bound is imposed. With balanced unit seed $x$ define

$$
C(x,R)=\min_{\|y\|=1}\max_{0\le t\le 2\pi} y\cdot R(t)x .
$$

The worst-target match probability is $(1+C)/2$. The target is a *specified* analyzer and a *specified* sign. One cannot swap labels after seeing the result. The signed quantity is a minimum support function of the convex hull of the orbit. If that hull contains the origin in its interior it is the radius of the largest origin-centered ball inside. Compactness ensures attainment.

**Result.** Optimizing jointly over the seed and the single periodic control gives

$$
\max_{x,R} C(x,R)=
\begin{cases}
-1 & n=1,\\
0 & n>1\text{ odd},\\
1/\sqrt m & n=2m.
\end{cases}
$$

The optimization allows arbitrary reversible rotations preserving the path axis. A particular hardware family can do worse.

**Upper bound.** A real continuous circle action splits orthogonally into fixed directions and two-planes rotating at positive integer speeds. Equivalently exponentiate its skew generator, put it in real block form and use $R(2\pi)=I$. This is the [standard circle-orbit description](screen.md). If the fixed subspace is nonempty, take a target opposite the projection $x_0$ onto it. The constant response is $-\|x_0\|$ or zero if that projection vanishes. No target has a smaller maximum because its average is $y\cdot x_0$. This settles $n=1$ and yields the odd-dimensional optimum by placing the seed in a rotating plane for $n\ge3$.

Otherwise $n=2m$. In plane $j$ the length $r_j$ of the seed stays fixed, and $\sum r_j^2=1$. A target wholly in that plane has maximum signed response $r_j$. The smallest $r_j$ is at most $1/\sqrt m$. This argument survives arbitrary waiting, non-periodic constant generators and even independent phase adjustments in those same planes.

**Attainment with a single periodic dial.** Choose pairwise coprime integers $b_j\ge5$, let $P=\prod b_j$ and rotate plane $j$ at speed $k_j=P/b_j$. Use seed length $1/\sqrt m$ in every plane. For a target write its plane lengths $u_j\ge0$ and directions $\theta_j$. Let $u=\max_j u_j$.

First set the dial so the largest target component is aligned exactly. Now add $2\pi l/P$ to the dial. This changes angle $j$ by $2\pi l/b_j$. Specify residue zero in the aligned plane. For each other plane choose the nearest grid direction. The Chinese remainder theorem gives a single integer $l$ satisfying all choices simultaneously. Each other error is at most $\pi/b_j$ and has cosine at least $1/2$. Thus the signed match is at least

$$
\frac1{\sqrt m}\left(u+\tfrac12\sum_{j\ne j_*}u_j\right)
=\frac{u+\sum_j u_j}{2\sqrt m}
\ge \frac{u+1/u}{2\sqrt m}\ge\frac1{\sqrt m}.
$$

The first inequality uses $1=\sum u_j^2\le u\sum u_j$. A one-plane target reaches the upper bound exactly. For two planes choose $(b_1,b_2)=(5,7)$, giving speeds $(7,5)$. In quaternion coordinates $q=z_1+z_2 j$ with complex $z_i$, $q\mapsto e^{6it}q e^{it}$ realizes those rotations since $je^{it}=e^{-it}j$. It uses coordinated actions on both sides. An action on only one side of this form has equal absolute speeds and need not be optimal.

**What this buys.** The equality case is stronger than a dimension count. It identifies the best attainable approximation with a single control even if arbitrary harmonics are allowed. At $d=5$ there exists a target with optimal plus probability at most $(1+1/\sqrt2)/2\simeq.853553$. At $d=7$ the bound is about .788675. Without restricting the number of turns, $d=3$ is the only ball with a balanced pure state for which *one additive dial* from a fixed seed reaches every balanced pure target. Earlier work [classifies related phase groups](screen.md) by assuming transitivity of combinations of arm operations. This result uses one control and does not derive the reachability premise from relativity.

### Can the clock itself certify completeness?

Suppose the matched analyzer is the original seed. Its signed return is

$$
f(t)=x\cdot R(t)x=w_0+\sum_{j=1}^s w_j\cos(k_j t),\qquad \sum_{j=0}^s w_j=1 .
$$

Here $w_0=\|x_0\|^2$, and $w_j$ is the sum of squared seed lengths at a distinct positive frequency $k_j$. The span of the orbit has dimension $2s+\mathbf1_{w_0>0}$. Indeed at one frequency the whole block evolves as a fixed pair of orthogonal equal-length vectors times cosine and sine. Fourier projection recovers both vectors separately. This gives a **lower** bound on the state dimension, never an upper bound without a completeness premise.

A perfect cosine therefore proves that the explored orbit is planar. Put two plane rotations at the same frequency and choose an equal seed. They reproduce the very same cosine. A unit target proportional to $(1,0,-1,0)$ then gives exactly 50% at all angles. Appending extra modes inaccessible to the controls can hide them from any number of scans on this orbit. If a nonzero first harmonic has weight $w_1$ and $n=2m\ge4$, a target in a plane outside that harmonic's observed two-dimensional span gives

$$
C\le\sqrt{\frac{1-w_1}{m-1}} .
$$

To see this, split off the observed plane, then use the smallest remaining plane or a fixed direction. If the root-mean-square error from $\cos t$ is at most $\delta$ under uniform continuous phase, orthogonality gives $1-w_1\le\sqrt2\,\delta$. A finite uniform grid cannot guarantee that error in the absence of a frequency bound.

**Broken assumptions.** A continuous path through a finite dense net of the sphere can be joined by arcs and closed, then lifted to rotations of a fixed seed. For example successively rotate the current direction along each arc and then retrace the path. Its coverage can approach one in higher dimension but these rotations generally fail the addition law. Multiple independent noncommuting controls can generate the full rotation group. Randomizing the starting seed separately for each target also invalidates the fixed-seed comparison.

## Can a random dial imitate a uniformly chosen state?

For a fixed analyzer $x$ and a uniformly random unit target $Y$ on the transverse sphere,

$$
\mathbb E(x\cdot Y)=0,\quad
\mathbb E(x\cdot Y)^2=1/n,\quad
\mathbb E(x\cdot Y)^4=3/[n(n+2)] .
$$

The second identity follows by summing the coordinates' squares. For the fourth, rotating axes by 45 degrees gives $\mathbb E Y_1^4=3\mathbb E Y_1^2Y_2^2$ by expanding $(Y_1+Y_2)^4/4$. Expand $(\sum Y_i^2)^2=1$ to finish. Now choose the target by a uniform dial turn applied to $x$ instead. The mean of the signed response is $w_0$. A nonzero fixed weight already differs. For $w_0=0$ and $n=2m$,

$$
\mathbb E f^2=\tfrac12\sum_j w_j^2\ \ge\ \frac1{2m},
\qquad
\mathbb E f^4\ \ge\ \frac{3(2m-1)}{8m^3}.
$$

**Proof and sharpness.** Orthogonality gives the second moment. For the fourth, expand the cosines into exponentials. Every zero sum of four signed frequencies adds a nonnegative coefficient. In particular retain all terms that cancel separately for each frequency. These are exactly the terms for the fourth moment of $\sum_j w_j\cos\Theta_j$ with **independent** uniform angles. Additional resonances can only increase the answer. Pad with zeros to $m$ weights. The independent-angle fourth moment is convex in the weights and invariant under permutation. Average over permutations and apply Jensen. Its minimum occurs at equal weights. Using $\mathbb E\cos^2=1/2$ and $\mathbb E\cos^4=3/8$ yields

$$
m^{-4}\left[3m/8+6\binom m2/4\right]=3(2m-1)/(8m^3).
$$

For the same dial that attained the reach bound, any relation $\sum_j c_j(P/b_j)=0$ with integer $\sum|c_j|\le4$ has all $c_j=0$. Reducing modulo $b_i$ leaves only $c_i P/b_i$, so $b_i$ divides $c_i$. Each $b_i\ge5$. Thus no extra fourth-order resonance survives. One periodic dial simultaneously achieves the best reach and the minimum second and fourth moments. The fourth moment exceeds the isotropic value by $3(m-1)/[8m^3(m+1)]$ whenever $m>1$. In odd transverse dimension $2m+1$, zero fixed weight already gives second moment at least $1/(2m)>1/(2m+1)$.

**Worked example.** A four-coordinate balanced space has isotropic moments $(1/4,1/8)$. The two-frequency dial $(7,5)$ with equal weights gives $(1/4,9/64)$. The difference in the last entry is $1/64$. The dial $(1,3)$ adds a resonance from $1+1+1=3$ and gives $11/64$. Conversely $(1,2)$ has the same second and fourth moments as $(7,5)$ yet worse reach. No implication from these two moments to worst-target optimization is valid.

## What can a laboratory actually measure?

**Ordinary reference.** Use independent heralded single excitations with fixed spectrum and polarization in a calibrated balanced path interferometer, phase referenced to the preparation. At each random angle record the two port counts and their times in the same fixed gate on each of four freshly prepared launches. The matched binary sign $S$ is +1 or −1. At fixed setting $\mathbb E S=f$. Independent repeats at the *same* setting give $\mathbb E(S_1 S_2 S_3 S_4)=\mathbb E f^4$ on averaging over settings. Multiplying signs after four independently **redrawn** settings instead gives $(\mathbb E f)^4$. Group by the preassigned setting, never by outcome. Normalized wave intensities give the same mean signs. The product test assumes the single-excitation counting model or a separate stochastic sign readout.

**Interpretation.** The two-arm complex prediction is $3/8$ for this fourth moment. Both the complex bit and synchronized extra planes can produce it. The values $9/64$ and $1/8$ instead compare two specified preparation procedures in a four-real-coordinate test space. They can be emulated with an ordinary four-mode complex one-photon device, using two independent path subspaces with equal preparation weights, rates seven and five and two output groupings for sign. For the uniform sphere control, sample a unit real vector in four coordinates and program a binary effect giving signed mean its projection onto $x$. This last step explicitly **programs** the desired ensemble. Reproducing these statistics would check the protocol. It would give no independent evidence of a quaternionic elementary particle. Applied to nature, uniformity in a larger unknown state space or access to all its analyzers cannot be presumed.

**Precision illustration.** As a single predeclared comparison distinguish $9/64$ from $1/8$. At 500,000 independent setting blocks, a two-sided 99% Hoeffding radius for the mean sign product is $\sqrt{2\log(200)/500000}<.00461$. With a separately guaranteed absolute bias up to .002 reject a specified value only if the mean is more than .00661 away. The two bands are disjoint. A block with any missed, double or unready launch contributes the interval $[-1,1]$ unless an independently validated detector model is included. Require the *entire* resulting interval to be outside the acceptance band. This can render the example impractical at ordinary efficiencies. An alternative requiring its own calibrated predictions is to score ambiguous records zero and explicitly model the resulting attenuation. Dark counts, multiple photons, dead time, clock jitter, phase waveform distortion and drift shared within a block need independent characterization. Bound the bias in the **product**, not just in the singles. For independent signs with each conditional expectation calibrated to within $\epsilon$, telescoping gives at most $4\epsilon$ bias before correlated errors. If calibration bounds are statistical, allocate additional error probability. All other contrasts remain exploratory.

A direct worst-target experiment also requires control over targets independent of the dial. With a certified Euclidean $\epsilon$-net, testing each target and attaining signed matches above $c$ certifies $C\ge c-\epsilon$ by Cauchy–Schwarz. Without a certified net, a large minimum over tested targets alone can overstate the reach. A finite phase grid may miss a better angle. These opposite errors must be kept separate. A new fundamental experiment is unwarranted without independent preparation controls.

## Numerical attempts to break the claims

[Field arithmetic](amplitudes.csv) · [Phase integration](returns.csv) · [Constructed settings](target-check.csv) · [Hull estimates](coverage.csv) · [Independent simulated records](blocks.csv)

* Across 4,096 pairs per field the correct probability and right-phase checks differed by less than $7\times10^{-16}$. Omitting conjugation gave errors above .84 in both larger fields. Acting with the same **left** quaternion changed some ray coordinates by more than 1.95.
* Real matrix exponentiation after random changes of basis agreed with the rotating coordinates within $3.4\times10^{-13}$. Exact rational constant coefficients agreed with phase averages at more than four times the maximum frequency within $10^{-11}$. The grid at exactly the maximum frequency aliases the fastest harmonic to a constant and fails. Reversing a quarter-turn fails the independent handed analyzer even though its autocorrelation is unchanged.
* Explicit angle choices for each seeded target on the three candidate optimal clocks attained the guarantee, with coordinate targets saturating it. The three-plane case used speeds $(77,55,35)$. The proof supplies the universal statement.
* As an independent check minimize the signed support of the finite convex hull by its closest facet, then refine the grid. For $N$ evenly spaced angles the omitted support is at most $(\pi k_{\max}/N)^2/2$ at a maximum by Taylor's formula and $\|R''(t)x\|\le k_{\max}^2$. With 384 angles the numerical signed intervals for $(1,2)$, $(1,3)$ and $(7,5)$ are respectively $[.46768,.46783]$, $[.60323,.60354]$, $[.70700,.70711]$ after outward display rounding and the analytic plane upper bound. These include grid error conditional on the computed hull, without interval certification of floating-point facets.
* In the block checks the estimates for the four-coordinate optimal dial and the uniform sphere were .140930 and .126999. All 20 estimates were inside a preassigned simultaneous 99% radius .011373 allowing 24 comparisons. Their bands overlap. These simulated counts are **not** a significant detection under that conservative simultaneous rule. The exact fourth-moment result comes from the calculation.

**Decision.** The ball and single-control geometry yield a short conditional reconstruction of a complex bit if one dial is complete. In ordinary optics the relative phase circle explains a fringe simply. Exact transitivity, operational completeness and the availability of every analyzer remain physical premises. The result gives no extra time coordinate and no evidence of a new photon law.
