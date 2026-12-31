# 70K · Ten delays in place of an infinite scan

[Index](README.md) · [Prior work and test design](shelltimes-protocol.md) · [Program](shelltimes.py) · [Data](shelltimes-data.csv) · [Delays](shelltimes-delays.csv) · [Grid](shelltimes-grid.csv) · [Random spectra](shelltimes-random.csv) · [Aliases](shelltimes-alias.csv) · [Trials](shelltimes-trials.csv) · [Replay](README.md#replay)

**Ten readings at chosen separations can replace a scan that runs forever, in an ideal three-shell model.** Choose delays using the *spatial* scales alone. Vary separation in step with the delay. An average of these matches reaches its maximum only if all colors follow the usual straight wave law, with either sign and an arbitrary common frequency offset.

A reading here means the underlying match probability at one setting. Determining it needs repeated launches. Exact identification also depends on exact delays. A clock that rounds to ticks can confuse very different frequencies.

![The ten nonzero delays and the decreasing shortfall from the maximum at increasingly distant frequency aliases](shelltimes.png)

## How to choose the settings

Retain [70J](fronttrace.md), with finitely many positive $X=c|k|$ and known weights. Y can have any distribution conditional on a radius. Let Z be an auxiliary random time with finite support. Use $t=|Z-Z'|$ for independent copies, and define
$$
 g(d)=|E e^{idZ}|^2,\qquad J=E I(t),\qquad I(t)=4t^2 K(ct,t)/M^2.
$$
In practice select t with probability proportional to its original probability times $t^2$, eliminating zero, and just measure K. The mean is $M^2J/(4E t^2)$ with the denominator using the original law.

Arrange $g(2d)=0$ for every nonzero distance d among the known X values **and zero**. Use the [known randomization construction](shelltimes-protocol.md) by adding independent fair choices of zero or $\pi/(2d)$ for each distinct d. To prevent aliases add two independent fair steps of size u and two of size v with $u/v$ irrational. This preserves all zeros and places $0,u,2u,v,2v$ in the support. The construction can require many settings and a long delay for very close radii. It is an existence proof.

## Why it works

In the notation of 70J, brackets now average over independent Q draws,
$$
 J=E[g(A-A')+g(B-B')-g(A-B')-g(B-A')].
$$
The two subtractions cost nonnegative amounts. For distinct radii the arguments of the first two terms differ by $D=2(X-X')$ up to sign. In the space of functions of Z, the unit vectors $1,e^{iDZ}$ are orthogonal by design. Bessel's inequality applied to the exponential at the test frequency gives $g(a)+g(a+D)\le1$ for every real a. At equal radii use the bound two. Thus
$$
 J\le 1+\Pr_Q(X=X').
$$
The straight laws attain this: one first term is one, the other vanishes for distinct radii, and all subtractions vanish by the zeros at $2X$.

If equality holds for a distinct-radius pair, the test exponential belongs to the span of the two orthogonal ones. Evaluate on $0,w,2w$ where w is u or v chosen so $e^{iDw}\ne1$. Three distinct exponential bases would give a nonsingular Vandermonde matrix. Thus the test agrees with one basis on those three points, fixing both coefficients and forcing agreement on the whole support. The two incommensurate times then force equality of the real frequencies. In the equal-radius case $g(a)=1$ gives the same conclusion directly. Almost every pair therefore has a common left or a common right endpoint. The anchor argument of 70J gives $Y=b\pm X$ almost surely, with one global sign.

## Ten settings

For radii 1,2,3 and c one, let $v=\pi/4$. Take Z uniform on the four multiples $0,v,2v,3v$ plus an independent fair shift by zero or $v/\sqrt2$. The grid cancels the required gaps 2,4,6, and v already serves for the three-point argument for all distinct radii. The extra shift rules out exact aliases. The [ten delays](shelltimes-delays.csv) are displayed rounded for reading. Use the formulas for the ideal calculation.

With weights proportional to radius, $E t^2=2.75v^2$, $M=.5$. Straight frequencies 1,2,3 give mean match .0491254, versus .0133713 for 1,4,1. At gain .8 and absolute bias .0006, reject below 72 matches in 3,000 independent launches with every miss retained. Worst binomial risks for the registered pair are $3.11\times10^{-6}$ false alarm and $6.63\times10^{-9}$ miss or less. Use independent calibrations of the joint directions, radial weights, delay and spatial offset, filter loss and background. For a timing error h along the scan the absolute match error is at most $(\operatorname{range}Y+2\max X)|h|$ by the cosine difference formula. Including this in a bias budget requires frequency information.

## What survives imperfect timing?

Drop the extra shift and change only the outer frequency by 8. Every sample on the grid agrees exactly. Even with the shift, changing it by $8n$ almost works whenever $n/\sqrt2$ is close to an integer. The [sequence](shelltimes-alias.csv) uses rational approximations to that ratio. At $n=8119$ the score deficit is below $9\times10^{-9}$. If all delays are rounded to ticks h, a shift $2\pi/h$ is again invisible. No finite precision guarantee against arbitrary high frequencies follows from exact uniqueness.

The [simulation](shelltimes.py), seed 70011, compares angular quadrature, explicit spatial phasors and the frequency kernel. It tests 180 irregular spectra including within-shell splits, refines angular sampling from 4 to 64 nodes and delay draws from 20,000 to 200,000. Algebra and refined deterministic errors are within $10^{-9}$ and sampling checks within five standard errors. The proposed instrument is a programmable projection experiment. Standard quantum and classical projection formulas coincide for the stipulated rates. No experiment was performed. This establishes a conditional equality test, without deriving why a physical wave would maximize the score.
