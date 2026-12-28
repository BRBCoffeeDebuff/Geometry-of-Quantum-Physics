# 30E · Exact initial-clock optimization up to half a bandwidth

[Reader's account](span.md) · [Literature and plan](span-protocol.md) · [Continuous channels](bands-proof.md)

## Restrict the initial reference only

Measure energies in units of the pulse bandwidth B. A delay $2\pi\hbar/B$ is the first orthogonal translation of a pulse with uniform energy on $[5,6]$ in these units. Take this pair with equal prior probabilities. At every possible total there are two stationary report directions, each with the signal emptied, gain 5 and the balance held in the apparatus. The apparatus has all required final energies. No outside clock, compensating drive or time-sensitive readout is allowed. An inconclusive branch can retain signal. We optimize over initial reference laws R supported in $[0,W]$ and over arbitrary energy-preserving operations. The source and reference start independently, with controlled relative phase. A coherent pure preparation realizes any R as a spectral measure. Purifying mixtures can only help the reader.

With $x$ the total above 5, remove the common phase $\exp(-2\pi i x)$ from the overlap in [30D](bands-proof.md). The highest probability of an unambiguous answer is $H(R)=1-J(R)$ with

$$
Z_R(x)=\int_{[x-1,x]} e^{2\pi i a}\,dR(a),\qquad J(R)=\int_{\mathbb R}|Z_R(x)|\,dx .
$$

An atom at a contributes its arrow for a length-one interval of totals, $[a,a+1]$. Boundary conventions have no effect on the integral. For a fully dephased discrete preparation the two signs have the same conditional density matrix, so any unambiguous instrument must stay silent. The optimization is of the best available coherence at given populations.

## The narrow-clock theorem

For $0\le W\le1/2$ the exact answer is

$$
\sup H=(1-W)(1-\cos(\pi W)).
$$

Take equal masses at 0 and W. At the two edges of width W just one mass is present. In the common interval $[W,1]$ the magnitude is $\cos(\pi W)$. Thus $J_*=W+(1-W)\cos(\pi W)$.

To prove that no other law beats this, choose a unit test direction $d(x)$ equal to $1,e^{i\pi W},e^{2\pi iW}$ on $[0,W),[W,1),[1,1+W]$ respectively. The middle choice is allowed even when the candidate sum vanishes. Replace each length by its projection on this direction and change order of integration. This gives $J(R)\ge\int g(a)\,dR(a)$ with

$$
g(a)=(W-a)\cos(2\pi a)+a\cos(2\pi(W-a))+
(1-W)\cos(2\pi(a-W/2)).
$$

For $W>0$ put $t=\pi W$, $v=|2a/W-1|$, $A=1-W+W\cos t$. Then

$$
g=A\cos(tv)+Wv\sin t\sin(tv).
$$

For $0<v<1$, the derivative in v divided by $\sin(tv)$ is
$-tA+W\sin t[1+tv\cot(tv)]$. It is strictly decreasing since the sign of the derivative of $u\cot u$ is that of $\sin u\cos u-u<0$. There can be an interior maximum but no interior minimum. At $v=1$ the value is $J_*$. At $v=0$ it exceeds that by $(1-2W)(1-\cos t)\ge0$. This proves the universal bound, including singular or continuous spectra. At $W=0$ the claim follows directly.

Equality for $0<W<1/2$ can use only the two endpoints. At $W=1/2$ an atom at the midpoint also minimizes g, but it would spoil alignment on the left interval after the midpoint, so it has zero weight. On the common interval alignment with the chosen direction forces equal endpoint populations. These uniqueness statements are for the optimizing **energy law**. Phases can be compensated inside each sector.

## Counterexample for every larger span

Two levels a distance d apart have at most $(1-d)(1-|\cos(\pi d)|)$ success for $0\le d\le1$, and zero for $d>1$. Equal populations minimize the length of the common resultant, since its squared length is $1-4p(1-p)\sin^2(\pi d)$. For $d\le1/2$ the first theorem or nested feasible sets give an upper bound of $1/2$. For larger d the common interval has length at most $1/2$.

For any $W>1/2$ choose $1/2<w<1$ with $w\le W$. Put mass $q=1/[2(1-\cos(\pi w))]$ at each endpoint of $[0,w]$ and $1-2q$ at the midpoint. The three arrows sum to zero. On either edge there are one or two consecutive arrows whose resultant always has length q. Therefore

$$
H=1-2wq=1-\frac{w}{1-\cos(\pi w)}>\frac12.
$$

Indeed $1-\cos(\pi w)$ is strictly concave on this open interval and lies above the chord $2w$. This establishes the exact threshold for sufficiency of two levels. It does not establish that three suffice for the optimum.

## Arbitrary delays, ordinary errors and measurable scores

For a general normalized continuous energy density f supported on a half-line and a true delay $\tau$, write $z=(f(e)e^{-ie\tau})*R$ in units $\hbar=1$. Even without a finite bound on the clock, its characteristic function is nonzero near zero by continuity. With transform convention $\widehat f(u)=\int f(e)e^{-iue}de$,

$$
\int |z|\ \ge\ |\widehat f(\tau+u)\widehat R(u)|
$$

for every u. [Positive energy](../LoopPhase/translate-proof.md) excludes an open interval of zeros in the signal transform. Hence the left side is strictly positive for every fixed normal independent reference. No perfect report on every launch is possible under this stationary constraint. This gives no uniform floor for arbitrarily large references. The flat-band result is stronger for the specified small spans.

For any three-outcome measurement write C, L and A for correct, wrong and inconclusive probabilities averaged over both delays. At each total the absolute overlap is at most the sum of products of the two input norms in each report subspace. Integrate, use Cauchy–Schwarz and average the two sign conditionals. The blank contribution is at most A and the two label contributions together at most $2\sqrt{CL}$. Thus

$$
J(R)\le A+2\sqrt{CL}\le1-C-L+C/4+4L,\qquad
C-4L\le\tfrac43(1-J(R)).
$$

This covers a mixed initial clock by the same purification bound. Merging invalid events into the blank class is permitted for an invariant instrument. At W = .25 the right side is .29289322. The adverse means are $p=.29289322+.005$ and $q=.50-.005$. For score in $[-4,1]$, independence, n trials and integer cutoff k, Hoeffding gives size at most $\exp[-2(k-np)^2/(25n)]$ and miss probability at most $\exp[-2(nq-k+1)^2/(25n)]$ at these means. Use the [unrounded design](span-cost.csv). Simulation rows concern particular ideal endpoint clocks, not least favorable distributions.

## Independent checks

[Direct rotations](span.py) split the continuous integral at the actual entry and exit of each clock level. The input at a given total differs from that at the interval midpoint by a common column phase. Thus one midpoint is exact per interval. A reciprocal-vector filter is completed to a sector unitary using [the generalized blank completion](bands.py). The first attempt used a two-dimensional complement on a larger input and failed a dimension check. Padding the null directions with unit entries fixed it without changing the two-band results. [54 cases](span-data.csv) and [150 additional nonuniform spectra](span-check.csv) agree to within $1.6\,10^{-15}$. Tiny signed values in zero-probability columns are floating point noise.

A uniform continuous clock gives $J=2(1-\cos(\pi W))/(\pi^2 W)+(1-W)\sin(\pi W)/(\pi W)$ for $0<W\le1$. [Numerical integration and discrete approximations](span-smooth.csv) separate the initial spectrum refinement from integration over totals. At 512 levels the largest error was below $1.28\,10^{-6}$. A [separate cone program](span_cone.py) minimizes the integral of lengths over arbitrary probabilities at 3 to 129 sites. [63 runs](span-cone.tsv), all marked optimal by the solver, differ from the small-span theorem by at most $1.05\,10^{-9}$ where applicable. Wide-grid optima are achievable numerically to solver precision. They do not certify upper bounds for unrestricted support. [Versions and seeds](README.md).
