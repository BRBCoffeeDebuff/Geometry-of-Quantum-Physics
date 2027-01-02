# 79F · Moving the answer between two pads

[Index](README.md) · [Prior work and test design](movetheanswer-protocol.md) · [Program](movetheanswer.py) · [Data](movetheanswer-data.csv) · [Prices](movetheanswer-prices.csv) · [Linear programs](movetheanswer-lp.csv) · [Directions](movetheanswer-fixed.csv) · [Samples](movetheanswer-trials.csv) · [Replay](README.md#replay)

**The two savings compete.** Imagine two cups already holding different fractions of a wave's action. The receiver must put the entire amount in whichever cup gives the answer. Choosing the fuller cup is economical. It also divides the sphere of settings into two equal halves. The mixed rule that won the [geometric fit](hiddenplans.md) sometimes chooses the emptier cup.

![Least residual versus transfer, and the measurable input polarization of all efficient choices](movetheanswer.png)

For identical yes rates at every angle, the cheapest receiver moves **25%** on average. The best geometric fit needs at least **28.80%**. Even that comparison gives the receiver a privilege. It may change the incoming polarization from one launch to another. Require a wave perfectly aligned with the named preparation, and the average direct motion is **one third for every rule**. That is an accessible distinction if the proposed internal vector really is the incident field.

## The receiver being priced

Now hold the nominal preparation $e_3$ fixed and choose an analyzer axis $n$ uniformly and independently after launch. Exchanging their roles in the dot product preserves the target response of [79E](hiddenplans.md). It is an additional physical interpretation. Before the choice a classical pulse has unit action and normalized Stokes vector $r$ with $|r|\le1$. Take one common carrier frequency so that energy fractions and action fractions agree. A lossless analyzer initially puts $(1\pm n\cdot r)/2$ in the two pads. An instruction $f(n)$ specifies the pad receiving the entire unit, $Y=2f-1$. Require $E_\lambda Y=n_3$ and keep every launch. There is no reservoir, loss or missing record here. This differs from the source-powered mechanism in [Note 12](../PhaseRouting/README.md).

As in [32F](../Receivers/hemisphere-proof.md), total gross motion counts each movement at its destination. Its mean $W$ satisfies
$$
 W\ge E[(1-Y n\cdot r)/2]=1/2-E(b\cdot r),
 \qquad b=\int n f(n)d\sigma.
$$
One direct transfer attains equality. At perfect mean alignment $A=E r_3=1$, the input is $r=e_3$ almost surely, so $E b_3=\int n_3(1+n_3)d\sigma/2=1/6$ fixes direct motion at $1/3$. Extra back and forth can only increase it.

## The entire tradeoff

Write $a=\int f d\sigma$, $t=1-2a$ and $h=\sqrt{2/3}$. By the cap inequality $|b|\le(1-t^2)/4$, so $W\ge1/4+Et^2/4$. Equality requires caps and unit input on each nonconstant cap axis, with direct transfer. Use the squared residual $C$ of [79E](hiddenplans.md). For $h\le k\le1$ define
$$
 W(k)=1/3-k^3/12,\qquad C(k)=1/15-k^3/24+3k^5/80.
$$
* Below budget $1/4$ there is no solution.
* For $1/4\le w\le W(h)$ the least $C$ under $W\le w$ is $C((4-12w)^{1/3})$.
* At larger budgets the minimum stays at $C(h)$. More motion buys no further improvement.

**Proof.** Give excess motion any price $\gamma\ge0$. With $c(t)=(1+2t^2-3t^4)/16$,
$$
 C+\gamma(W-1/4)\ \ge\ E[c(t)+\gamma t^2/4].
$$
Truncate the bracket from above at $1/16$. As a function of $a$ the result is concave. It is flat inside $|t|\le k=\min(1,\sqrt{(2+4\gamma)/3})$. On the outside the curvature is $1+2\gamma-9t^2<0$ and slopes drop at the joins. By the hinge inequality in 79E its expectation is at least its integral under uniform $a$. Thus the lower bound is
$$
 k/16+\int_k^1(c(t)+\gamma t^2/4)dt=C(k)+\gamma(W(k)-1/4).
$$
Use precisely the 79E mixture at this $k$, with $r$ equal to the cap normal and one direct transfer. The same incoming instruction sets both the actual field and the answer. It attains both terms. Varying the price covers the stated budgets. For the final flat part take price zero. Requiring opposite answers on every diameter fixes $a=1/2$ and the hemisphere endpoint suffices for both objectives.

## What every efficient implementation must show

At an efficient point, meaning $W=W(k), C=C(k)$ for $h\le k\le1$, the mean incoming polarization is forced to be
$$
 A=4W-1/3=1-k^3/3.
$$
Here is why the result extends beyond the displayed construction. At $k=1$ the motion minimum forces $r=4b$ almost surely. Otherwise equality in the concave bound forces the hinge inequality of 79E to be tight throughout the two open outer intervals $|1-2x|>k$, $0<x<1$. Indeed the expectation gap integrates the continuous nonnegative hinge gaps against minus the second derivative including slope jumps. The weight is strictly positive there. Thus $\Pr(a>x)=1-x$ there by the strictly optimal quadratic in that proof. The law of $a$ is uniform on both outer intervals and has no endpoint atoms at 0 or 1. At a join it cannot have an atom either. The hinge gap has a minimum of zero there, and its derivative would jump **down** by that mass. Equality in truncation leaves only $a=1/2$ for the remaining mass.

At each rational outer $x$, equality also forces $\Pr(f(n)=1,a>x)=\min(p(n),1-x)$ almost everywhere. Hence for $a>x$ the answer is yes wherever $p(n)>1-x$, and for $a\le x$ it is no wherever $p(n)<1-x$, up to null sets. Taking rational $x$ on either side of each outer $a$ shows that these cuts face north. For the established area law $1/4+Et^2/4=W(k)$, so the motion inequality must be saturated even at price zero. On hemispheres $r=4b$. On outer caps $r=e_3$ and $r_3-4b_3=t^2$. Consequently $A=4E b_3+Et^2=2/3+4W-1$. This proves the claim without assuming a smooth distribution of normals.

## A field measurement and a failure test

On a random sample of independent classical launches, measure the normalized difference of incident intensities in the preparation basis **before** redistribution. Include every launch. Calibrate with known opposite inputs, total flux and a bypass channel. Treat lost, clipped and missing readings as systematic uncertainty, using worst case bounds. An exact efficient receiver predicts $A\le.818557$. A fully aligned pulse gives 1. With 4,096 independent readings in $[-1,1]$ and absolute calibration bias at most .020, reject the entire efficient family for a mean above .888557. Hoeffding gives one-sided false rejection at most .00598 and miss probability below $3.8\,10^{-8}$ at 1. This is one prespecified endpoint test across the continuum. If bias or sampling independence cannot be certified the stated error rates do not apply.

A perfectly prepared single photon gives the same yes rate $(1+n_3)/2$ and one ideal click. Ordinary waves give continuous intensity fractions. Neither standard account needs this two-pad transfer mechanism. A conventional aligned field passing the proposed rejection threshold only excludes a literal efficient receiver with the stated inputs. Hidden vectors unrelated to polarimetry evade the interpretation. The comparison gives no new law for real photon counters.

## Checks

Run `python3 -B LocalExchange/movetheanswer.py` in the [pinned environment](README.md#replay). The [grid optimization](movetheanswer-lp.csv) uses arbitrary masses on $d=|1-2a|$ with $E(d-x)_+\le(1-x)^2/2$, obtained by adding the two opposite hinge bounds. It supplies no switch location to the solver. Grid support and a finite set of constraints give a diagnostic, not a rigorous continuum bound. The largest discrepancy at 251 intervals was below $6.7\,10^{-7}$. The [independent price integral](movetheanswer-prices.csv) agreed within $7\,10^{-15}$.

[Trials](movetheanswer-trials.csv) at seed 79006 use bisection to draw normals, Gaussian directions and 180,000 launches per cut. The largest motion error was below .000974. Reversing the field changes direct mean motion from $W$ to $1-W$ with exactly unchanged answers. [Fixed directions](movetheanswer-fixed.csv) reuse the instructions across settings. These are simulations. Neither optimality principle has been established as a law of nature.
