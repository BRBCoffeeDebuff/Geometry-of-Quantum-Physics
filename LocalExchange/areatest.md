# 72Q · What one calibrated phase can tell us

[Index](README.md) · [Prior work and test design](areatest-protocol.md) · [Program](areatest.py) · [Data](areatest-data.csv) · [Scan](areatest-scan.csv) · [Trials](areatest-trials.csv) · [Grid](areatest-grid.csv) · [Oscillator](areatest-oscillator.csv) · [Outliers](areatest-outliers.csv) · [Replay](README.md#replay)

**A wave can finish where it started and still carry a measurable phase.** Send one path around a rectangle made of four pushes. Compare it to a second path set to cancel it at one output. A constant gain of one makes that output dark. At a half turn, gains of .8 and 1.2 both send about 9.55% there. Either gain could individually be mistaken for one shifted by a whole turn.

There is a way around that ambiguity. Suppose we know the average gain is one and that gains cannot go negative. Every excess above one must have a matching deficit below one. The deficits have only a short stretch of the phase circle available. One carefully chosen measurement can therefore constrain the **mean absolute error**. A rare gain can still be so large that the **variance** escapes any useful bound.

![The lowest possible dark probability depends on the signed area up to reversal. A full turn loses all guaranteed power. A finite oscillator can imitate a loop defect.](areatest.png)

## What is assumed and measured

Use a conditional oscillator with dimensionless quadratures $[Q,P]=iI$ in the usual regular Weyl representation. At gain $v\ge0$ take $X=\sqrt v\,Q$ and $Y=\sqrt v\,P$. The common gain V has the prepared state's probability law in this representation. Suppose we can coherently control the pulse unitaries and their inverses with stable phases. The Weyl relation gives, reading operators right to left,

$$
 L(s,t)=e^{isX}e^{itY}e^{-isX}e^{-itY}=e^{-iaV},\qquad a=st .
$$

Here a is a signed area in calibrated **phase units**. A change of orientation conjugates the phase. The usual displacement identity is [prior work](areatest-protocol.md). This model assumes more than a commutator on a polynomial domain. In particular, [70Z](sharpcriterion.md) gives reasons sharp operations on a larger space may change which states exist.

Prepare a path qubit in an equal superposition. Apply L in one path and the reference phase $e^{-ia}$ in the other. Recombine and read the difference port. Standard quantum mechanics gives

$$
 p_a=\tfrac14\|(L-e^{-ia})\Omega\|^2
 =\tfrac12(1-\operatorname{Re}[e^{ia}\mathbb E e^{-iaV}])
 =\mathbb E f_a(V-1),\qquad f_a(x)=\sin^2(ax/2).
$$

This also follows from ordinary addition of two classical amplitudes with a random phase plate. For classical waves read the normalized intensity, and use a separate counting model to predict discrete trials. A visibility measurement alone loses the phase. The path instrument requires a calibrated bypass, the signed pulse strengths, and a rule for recording events. No value of an absolute action quantum follows from specifying a.

## When two regions agree

Suppose both regions in [72O](commonvector.md) implement bounded loops giving the same vector on the separating vacuum. Their difference annihilates the vacuum, so the operators agree. If the algebra intersection is scalar, the common loop is a constant phase. Even for $\mathbb E V=1$ this need not imply constant V. At $a=\pi$, gains 0 and 2 with equal weights give the same loop $+1$, visibility one and $p_\pi=1$. This is a counterexample to unwrapping an unknown scalar phase from the spectral data alone. It does not claim to realize the additional local field assumptions of 72O. Two nonzero areas with irrational ratio and the same V suffice in the exact setting. Two different gains giving both phases would have a nonzero difference equal to an integer number of periods at each area.

With a calibrated reference, $p_a=0$ forces $V=1+2\pi k/a$ almost surely for integer k. For $0<a<2\pi$ and $V\ge0$ only nonnegative k occur, so $\mathbb E V=1$ forces $V=1$. Dropping the mean allows gain 3 at a half turn. Dropping positivity allows equal probabilities at gains $-1$ and 3. At a full turn 0 and 2 again suffice, now even with the correct reference. Zero area tests nothing.

## A sharp bound with no upper cutoff

Put $D=(1-V)_+$ and $d=\mathbb E D$. Then $0\le D\le1$ and

$$
 d=\tfrac12(\mathbb E|V-1|+1-\mathbb E V).
$$

For $0<a\le 2\pi$ let $F_a$ be the largest convex function below $f_a$ on $[0,1]$. Discarding the excess contribution and using Jensen's inequality yields

$$
 p_a\ge \mathbb E f_a(D)\ge F_a(d).
$$

A quick weaker bound is $p_a\ge d^2\sin^2(a/2)$ by concavity of sine on $[0,\pi]$. For the sharp version $F_a$ is nondecreasing, with the following explicit form.

* Up to $a=\pi/2$, use $F_a=f_a$ by convexity. At $a=2\pi$ both endpoints vanish and $F_a=0$.
* Otherwise follow $f_a$ through the unique $r\in(0,\pi/(2a))$ satisfying $f_a(r)+(1-r)f'_a(r)=f_a(1)$, then draw a straight line to $(1,f_a(1))$.

Indeed the left side minus the right starts negative at zero. Its derivative in r is $(1-r)f''_a(r)>0$ up to $\pi/(2a)$. At that endpoint the difference is $1/2+a/2-\pi/4-f_a(1)$, zero at $\pi/2$ and strictly increasing thereafter because its derivative in a is $(1-\sin a)/2$. Beyond r the slope of the curve first exceeds the tangent slope, then drops below it at $x=\pi/a-r$ and stays below through 1. The drop must occur before 1 because the tangent meets the endpoint. Thus the tangent lies below the curve throughout the joining interval. The resulting function is convex with nonnegative slope. Every convex minorant is below the joining line there by the two endpoint constraints.

**Sharpness for fixed mean one.** Any $0\le d<1$ is possible. For a large positive integer k put mass $\epsilon=d a/(2\pi k)$ at $1+2\pi k/a$. It carries all the required excess and costs zero dark probability. Allocate the rest at gains $1-D$ with mean deficit $x=d/(1-\epsilon)\le1$ within that part. Take the single deficit x on the curved part, or interpolate between the two line endpoints to realize $F_a(x)$ on the straight part. This gives exact mean one, mean absolute departure $2d$ and cost $(1-\epsilon)F_a(x)\to F_a(d)$. The full-turn case uses deficits 0 and 1. Thus this is an infimum, with no general claim of attainment. At d equal to 1, nonnegativity would force zero gain almost surely, contradicting the mean. The graph includes that limiting endpoint.

**Failed upgrade to variance.** At $a=\pi$ take gains $1-k^{-1/2}$ and $1+2k$, giving the high value probability $k^{-1/2}/(2k+k^{-1/2})$. The mean is one. The variance is $2\sqrt k$ while $p_\pi\le\pi^2/(4k)$. At a million turns the variance is 2,000 and the dark probability about 2.47 per million. An experiment with finite precision cannot use this bound to certify the vector norm of [72P](scaleangle.md).

## Numerical checks and a possible measurement

* Compute each of four matrix exponentials independently in a truncated oscillator, $Q=(b+b^\dagger)/\sqrt2$, $P=-i(b-b^\dagger)/\sqrt2$, with b the lowering matrix. At 64 levels the vacuum output and reversed loops agree with the predicted vectors to better than $10^{-8}$ over the registered gains and areas. At a half turn and v equal to one, omitting the last factor on the right gives dark probability .27203. The finite matrices cannot obey the exact commutator on the whole space. The phase sign check uses complex vectors because intensities at an equally reversed reference would miss it.
* A separate linear program minimizes the cosine cost over weights with prescribed mass, mean and absolute departure. At $a=\pi,d=.095$ the minimum falls from .023248 on $[0,8]$ at spacing .1 to .022506 at .01, then .022189 on $[0,80]$ at .01 and .022131 at .005. All 64 grids respect the bound within $10^{-8}$. The explicit approaching laws reach .022103494 at one million turns. No finite grid certifies the continuum result.
* For the one registered primary setting $a=\pi$, if $|\mathbb E V-1|\le .01$ and $\mathbb E|V-1|\ge .20$, then $d\ge .095$. The join is .257981 and the probability is at least .02210349. This is a conservative class bound. No fit to counts was used. For the symmetric pair .8 and 1.2 the probability is .095492. Seed 72017 gave 518 dark records in 5,000 launches, with standard error .00416 in fraction. The 500-launch exercise is exploratory.
* With independent identical trials and total absolute bias at most .002 per prediction, count at least 50 dark records in 5,000 to reject fixed gain one. The worst null probability of that event is at most $1.59\times10^{-19}$. The chance of fewer than 50 under the stated broad class is at most $6.85\times10^{-9}$ by binomial tails. Intermediate laws, drift and correlated trials fall outside that two-class guarantee. The other three areas are diagnostic controls. These risk estimates are conditional on calibration, with no allowance for an unverified mean.
* Record both outputs and every missing event against every trigger. Independently check inverses, path balance, dark background, detector efficiency, phase drift, visibility, common exposure and changes of state during a pulse. At fixed bypass an area error bounded by h changes the ideal probability by at most $h\,\mathbb E V/2$ even without a gain cutoff. A bypass phase error bounded by u adds at most $u/2$. All effects including missing trials must fit the .002 budget. A finite sample of unbounded gains alone cannot guarantee the assumed mean precision. A controlled source or an independent physical bound is needed.

**Decision.** A calibrated reference and positivity convert one phase comparison into a sharp constraint on average absolute error. This is an engineered test within ordinary coherent evolution. The unbounded variance example rules out a stronger inference. A shared phase action unit, access to the controlled loop and a mechanism selecting an individual detector event remain separate questions.
