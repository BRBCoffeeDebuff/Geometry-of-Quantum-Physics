# 87F · When a countable set of commands is too small

[Index](README.md) · [Prior work and test design](densecommands-protocol.md) · [Program](densecommands.py) · [Data](densecommands-data.csv) · [Codes](densecommands-trials.csv) · [Scalar checks](densecommands-folds.csv) · [Sphere](densecommands-sphere.csv) · [Replay](README.md#replay)

**A finite list of possible instructions cannot make a smooth two-coordinate wave supply three independent readings at every dial setting.** Even a countable list fails. The important word is *every*. By folding a line often enough, a single real coordinate can pass any prescribed equally spaced two-reading test. An experiment needs a limit on how fast the wave can change.

![A weak general packing test at left, with one, two or four messages per step. A specific rotation gives much larger differences at right.](densecommands.png)

## Countably many instructions

Use a classical initial seed on a second-countable smooth manifold of dimension $d$. Settings are independent of this seed. The ordered detector reports A at a rank at most the squared gain. No fresh noise. For any program of $n$ real gains in $(0,1)$, consider the branch on which every response is A. The **entire setting instruction history on that branch** must take only countably many values. It may use earlier settings and the fact of a click. It is fixed by the program on that branch, independently of the seed. Assume each fixed history defines a measurable vector of ranks locally Lipschitz in the seed. One may extend hypothetical branches to the entire seed domain for this assumption, or define them on measurable feasible subsets covered by countably many Lipschitz patches.

The claim is impossible for $n>d$ if all A probabilities are to equal the products of the gains. Here and below independent ideal projective readings on product inputs and fresh classical ranks both give those products.

**Proof.** Color the open gain cube by the setting history on the all-A branch. By the Baire category theorem, one color has closure containing an open box. This does not require measurable color classes. For that single history use the subprobability distribution of its fixed rank vector over feasible seeds. At every point of its color the joint lower-cut probability equals the prescribed all-A probability. This uses the ordered rule at every step. A seed that cannot follow the path for any program of that color contributes zero.

Squeeze any interior point of the box between two sequences of same-color points approaching it from strictly below and above in every coordinate. Monotonicity fixes the cumulative probability there to the product, by continuity of the target. Taking differences in each coordinate shows that the distribution restricted to the open box must equal ordinary volume, by uniqueness from rectangles. But its entire image lies in a countable union of sets of zero $n$-volume by [the dimension argument](howmanyseeds.md#finite-dimension-and-finite-precision-are-different-assumptions). Contradiction.

Neither approximate independence nor a signal chosen with knowledge of the hidden seed follows from this result. An analog setting entering the dynamics gives uncountably many instructions. The theorem does not limit the dimension of quantum states.

## A finite version with a specified resolution

Now suppose each of the first $n-1$ cuts independently uses its own fixed encoding into at most $L$ messages. For $m-1$ equally spaced interior cuts take the most common message at each step. It covers at least $r=\lceil(m-1)/L\rceil$ cuts there. Each program in the resulting rectangular grid exercises the same branch vector on all A. At each early axis take intervals from zero through these selected cuts and keep every other interval. At the last axis use all $m$ bins, including the upper endpoint by ignoring the last label. A zero boundary denotes the empty event. Include zero rank in the first bin.

This gives
$$
 P=\lceil r/2\rceil^{n-1}\lceil m/2\rceil
$$
boxes, pairwise separated by more than $1/m$ between any points in distinct boxes in maximum coordinate distance, since intervening bins have width at least $1/m$ and one edge is open. Each target box has mass at least $m^{-n}$. It is measured by at most $2^n$ joint cumulative fields. If every field is within strictly less than $1/(2m)^n$ of target, each box must contain an actual rank vector.

Assume every component is $K$-Lipschitz on this branch with respect to initial distance, $K>0$. There must then be $P$ seed points separated by more than $1/(mK)$. On a unit line segment at most $\lceil mK\rceil$ fit. On a unit sphere with chord distance at most $\max(1,16m^2K^2)$ fit. For separation at most two, disjoint chord caps of half the separation each have area fraction $1/(16m^2K^2)$, and larger separation allows just one point. Thus excess count forces a binary field error at least $1/(2m)^n$.

For a normalized two-mode wave, fixed rotations and a power rank $(1-z)/2$ have $K=1/2$. Three readings, one bit per earlier setting and 126 bins give 64,512 required points against at most 63,504. The guaranteed error is only $6.25\cdot10^{-8}$ rounded. This is a poor statistical experiment. A line with $K=1$, two readings, a bit and seven bins needs eight points where only seven fit. The error is at least $1/196$. A packing bound is necessary only.

## Two ways the picture can mislead

* A uniform scalar $x$ and a triangular wave running alternately up and down through the unit range on $m$ equal subintervals give exact independent bin readings at the listed cuts. The slope magnitude is $m$. Conditional on the first bin the next rank is uniform. The [exact integration](densecommands-folds.csv) uses a mesh including every turning point and threshold crossing. One fewer fold leaves empty bins. Dimension alone gives no fixed mesh resolution.
* A uniform sphere with the same cyclic permutation of axes between readings gives independent signs at balanced settings. But all three first-port readings at $p=.2$ would require three coordinates each at least .6. Their squared sum exceeds one. The product prediction is .008. Independent azimuth-first and height-first quadrature agree within $10^{-9}$ in [the table](densecommands-sphere.csv). The largest gaps for this example are much easier to see than the general bound. [79Y](polememory.md) already warns that independent signs can hide constrained magnitudes.

The [small enumeration](densecommands-trials.csv) finds the guaranteed number of separated intervals by trying all two-color codes through thirteen bins. These are deterministic computations. No grid count is experimental replication.

## Finite rejection rule

For a single line-memory test, randomly interleave all 36 setting pairs at seven bins. Take 1.2 million independent starts per pair, recording both labels at every trigger. Use 36 AA fields and six first marginals from one fixed companion setting. Independently bound systematic error including missing trials and gain error by .0003 per field. The simultaneous 99% two-sided radius is $b=.0003+\sqrt{\ln(8400)/(2\cdot1{,}200{,}000)}$. If every deviation plus $b$ is strictly below $1/196$, reject the stated line with one fixed setting bit and $K\le1$. Under the product target $2b<1/196$, giving at least 99% power. This requires independent certification of the response slope and the wire's inputs. With no such calibration the fold example defeats the interpretation.

**Assessment.** A mathematical obstruction survives a much larger class of controls. The most useful experiment should exploit the actual cap shape of a two-mode receiver. In particular, a rare **first** answer restricts the possible starting points for the next one.
