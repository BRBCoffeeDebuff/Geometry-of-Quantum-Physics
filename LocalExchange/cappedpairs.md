# 89Z · The sharp price of checking one pair

[Index](README.md) · [Prior work and test design](cappedpairs-protocol.md) · [Program](cappedpairs.py) · [Data](cappedpairs-data.csv) · [Three sites](cappedpairs-triple.csv) · [Broken controls](cappedpairs-controls.csv) · [Scaling](cappedpairs-scaling.csv) · [Precision](cappedpairs-budget.csv) · [Replay](README.md#replay)

Suppose a source gives us 25 photons at a time. We use a fresh random pair from each run to check interference. If the pair fails once in ten thousand runs, how much of the full preparation could lie outside the intended coherent directions?

The [previous guarantee](overlapclock.md) allowed 3%. **The sharp guarantee for three or more equally spaced frequencies per arm is about 0.3462%.** This is a statement about the weight outside a subspace. Controlling *every observable probability* still requires the frequency total and a square root. And all 25 arms must have the same complete band.

![Left, worst pair rejection for three arms by frequency total. Right, sharp and earlier error multipliers versus arm count.](cappedpairs.png)

The shaded region is where the highest frequency cuts off some rearrangements. The ones left over still expose mistakes at least as efficiently as the most difficult total without the cutoff. In fact the slowest error can already appear when the total is just two steps above the minimum. It distinguishes putting both steps on one photon from sharing them between two.

## The precise guarantee

Use the [89Y measurement definitions](overlapclock.md). There is one photon per labeled arm, $N\ge2$, and $d=L+1\ge2$ equally spaced lines per arm with common spacing. In each total-index sector $s$, the target ray has equal amplitudes for every allowed string. $P_N$ projects onto the span of these rays. A uniformly chosen pair is checked against its corresponding $P_2$ by an ideal joint instrument. Write $\epsilon$ for its mean rejection and $\ell=1-\operatorname{Tr}(\rho P_N)$ for whole-run leakage. The sharp bound **uniform over totals** is

$$
\ell\le\min(1,M\epsilon),\qquad
M=\begin{cases}
N-1&d=2,\\
3N(N-1)/(2(N+1))&d\ge3 .
\end{cases}
$$

No independence or permutation invariance is assumed within a run. The bound applies even before averaging over a common timing shift. For events invariant under that shift, compare actual total frequencies $p_s$ to the target $u_s$ from independent uniform labels. [89W](randompair.md) gives the event error ceiling $\min(1,V(p,u)+\sqrt{M\epsilon})$ where $V$ is total variation. Sharpness here concerns $M$ in the leakage inequality. It need not give equality in this further bound for a prescribed histogram.

## Reduction to a three-arm test

Fix the total $s$. Interpret a state vector as a complex function of the allowed strings with uniform counting measure, up to the common normalization. Write $D_{ij}=I-P_{2,ij}$, with identity on spectators, and $A_N=\sum_{i<j} D_{ij}$. Acting on amplitudes, the complementary projection replaces each component by the mean over all allowed splits of its pair sum at fixed spectators. This is the same matrix as one heat-bath move on a two-row table with columns $(x_i,L-x_i)$. The table analogy supplies a linear operator. The measured probability is the quadratic form of a projector.

These positive projections have common kernel exactly the constants within the sector. Any string can be changed to any other by moving single steps from surplus to deficit coordinates. A zero-energy vector has equal amplitudes across each such move. Hence a lower bound $a_N$ on the positive eigenvalues of $A_N$ gives $M=\binom N2/a_N$.

Use [Caputo's Theorem 3.1](https://arxiv.org/pdf/0807.3415#page=9) in unnormalized units. Here is its short argument in this case. If every three-arm sum of pair rejections has positive spectrum bounded below by $a_3$, its square dominates $a_3$ times itself, even with the other arms fixed. One-dimensional blocks contribute zero. Sum over all triples. In $A_N^2$ disjoint pair products are positive since the operators commute. Overlapping cross terms occur in exactly one triple. Diagonal terms occur $N-2$ times in the triple sum, versus once in the square. Therefore for $N\ge3$,

$$
A_N^2\ge\big[1+(N-2)(a_3-1)\big] A_N .
$$

We need $a_3=4/3$ for many lines and $3/2$ for binary lines. For $N=2$ the one rejection is already the full test.

## What the upper wall changes

In a nontrivial three-arm sector let $Kf(x)$ be the conditional average of $f(X_2)$ given $X_1=x$ for a uniform allowed triple. The feasible first labels form an interval. The conditional second label is uniform on

$$
[\max(0,s-x-L),\ \min(L,s-x)]\cap\mathbb Z .
$$

$K$ is self-adjoint in the one-coordinate marginal measure, and $x-s/3$ has eigenvalue $-1/2$. For any centered eigenfunction with eigenvalue $\kappa$, its three copies on the three sites have unit diagonal and off-diagonal $\kappa$ in their Gram matrix after normalization. Thus $\kappa\ge-1/2$. Different eigenfunctions give orthogonal families. As in [89Y](overlapclock.md), the sum of the three pair **acceptance** projections on the centered space has candidate nonzero eigenvalues $1+2\kappa$ and $1-\kappa$. In the binary case the linear mode exhausts the centered functions, which gives $a_3=3/2$.

For any number of lines we claim every centered eigenvalue satisfies $\kappa\le1/3$. This is the additional finite-cap step. Suppose instead $\kappa>1/3$. Choose a real eigenfunction $f$. It cannot be affine since the constant and linear eigenvalues are $1,-1/2$. Let $h_i=f(i-1)-2f(i)+f(i+1)$ on the interior labels. Then $h\ne0$. The same second differences of $Kf$ are $Bh$ for a matrix $B$, because $K$ preserves affine functions. We show that all but at most one row of $B$ are nonnegative with sum $1/3$, while the exceptional row is nonpositive.

1. On one side of $c=s-L$, $K$ takes prefix averages over $0,\ldots,k$ with $k=s-x$. On the other it takes suffix averages, which become prefix averages after reflecting the input labels. Reflection preserves second differences up to reordering. For any interior point other than $c$ the full three-point stencil lies on a single side, including the shared endpoint if needed.
2. Subtract an affine function and expand $f$ in hinges $(y-i)_+$ with coefficients $h_i$. A prefix average of one hinge is zero for $k\le i$ and equals $(k-i)(k-i+1)/(2(k+1))$ for $k>i$. This sequence is convex. Past the hinge it is affine plus $i(i+1)/(2(k+1))$, and at the hinge the first slope turns upward. Thus the ordinary rows of $B$ are nonnegative. Test $f(y)=y^2/2$ with all curvatures one. Its prefix average is $k(2k+1)/12$, whose second difference is $1/3$. The reflected quadratic differs from this test by an affine term before averaging. Hence each ordinary row sums to $1/3$.
3. If $c$ is interior, its conditional interval is the whole band. With $\bar f$ the full band average, the two neighbors each drop one endpoint, giving
$$
(Bh)_c=\frac{2\bar f-f(0)-f(L)}{L}.
$$
Every convex sequence lies below its endpoint chord, so this quantity is nonpositive on every hinge. The switch row is nonpositive.

Now $\kappa h=Bh$. With no switch row, the maximum absolute component gives an immediate contradiction. With a switch row, normalize its sign to have $h_c\ge0$. A negative minimum $m$ would occur in an ordinary row and obey $\kappa m\ge m/3$, impossible. Thus $h\ge0$. The switch equation then forces $h_c=0$. A positive maximum must be in an ordinary row, which is again impossible. This proves the claim, including the case of a single interior label.

The three-site acceptance sum is therefore at most $5/3$ off the constants. Subtract from three to obtain $a_3=4/3$. The triple reduction now gives $a_N=(N+1)/3$ as a lower bound, or $N/2$ for binary labels.

## Why the coefficient cannot be improved

At total one, a centered coordinate is an eigenvector of $A_N$ with eigenvalue $N/2$ by averaging a pair of coordinates. This attains the binary bound. At total two with $L\ge2$ the cap never restricts a split. More generally for $2\le s\le L$ let $F(x)=\sum_i x_i^2$. A pair with total $t$ has mean sum of squares $(2t^2+t)/3$ after redistribution. Summing gives

$$
A_N F=\frac{(N+1)F-2s^2-(N-1)s}{3}.
$$

The centered quadratic is nonzero and attains the claimed gap. This is the known [uncapped exchange mode](cappedpairs-protocol.md). Treating this function as a normalized wave amplitude gives a worst-case error state. Mixing it with the target realizes the leakage ratio at arbitrarily small error. It is unnecessary to interpret classical jumps as physical photon trajectories.

## Falsification and instrument budget

The stronger claim that **every** total has this gap is false. At $N=d=3$ the pair gaps for totals 2, 3 and 4 are $4/9,1/2,4/9$. At total 3 the centered quadratic also fails the proposed eigenvector equation. The [controls](cappedpairs-controls.csv) show further failures.

* One fixed pair or a missing line can give zero gap. A strongly biased pair choice gives 0.002 in the four-arm example.
* With six arms, two having labels 0 to 50 and four having labels 0 and 1, total 50 gives gap 0.066804, below the equal-band guarantee 0.155556. Even strictly positive bandwidths do not suffice. Freezing all but two arms gives the older inverse gap $\binom N2$ exactly.

Run **python3 -B LocalExchange/cappedpairs.py** in the [pinned environment](README.md#replay). No random numbers or time integration. Literal projectors on 214 sectors agreed with the bounds. A separate conditional matrix calculation covered 608 three-site totals and checked the hinge signs and row sums. Overlapping gaps agreed within $10^{-9}$. The held-out 73-line calculation passed and the nine-arm, five-line, total-three gap was $5/54$. Numerical eigenspectra check the algebra. They are not estimates from experimental trials.

Use separate independent blocks for the full histogram and the pair flag. Calibrate a uniform random pair choice, joint coherent measurement in each sum, equal frequency spacing, phase and equal active bands. Include number errors, losses, dark counts, dead time and missed triggers within the declared bias. A frequency counter alone cannot implement the pair measurement. With three lines per arm, let $m$ be the number per setting and $b$ the bias allowance. For zero pair flags put $e=1-0.0025^{1/m}+b$. To observed histogram variation add $\sqrt{((2N+1)\log 2-\log 0.0025)/(2m)}+b$. These binomial and event-union bounds cover both designs together at 99%. Reuse each upper bound in both versions of the theorem.

| Arms | Blocks per setting | Bias | Previous error ceiling | Sharp multiplier applied |
|---|---:|---:|---:|---:|
| 7 | 100,000 | 0.0002 | 0.08316 | 0.05452 |
| 25 | 200,000 | 0.0001 | 0.20775 | 0.07737 |

These rounded-up ceilings use ideal counts rounded to whole trials and zero flags. For 25 arms only the improved comparison excludes an invariant event discrepancy of 0.10 or more at those counts. The diagnostic does not supply the instrument. It assumes identical preparations across trials and independent, calibrated readout choices. It neither establishes a physical minimum-time law nor explains why a detector makes one mark.
