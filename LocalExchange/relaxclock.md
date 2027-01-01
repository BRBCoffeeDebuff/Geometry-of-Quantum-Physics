# 80V · The clock must know the starting height

[Index](README.md) · [Prior work and test design](relaxclock-protocol.md) · [Program](relaxclock.py) · [Data](relaxclock-data.csv) · [ODE](relaxclock-ode.csv) · [Assignments](relaxclock-grid.csv) · [Trials](relaxclock-trials.csv) · [Design](relaxclock-risk.csv) · [Replay](README.md#replay)

**Let the arrow move smoothly and wait for it.** A needle almost exactly sideways barely feels the pull of the two poles. To get enough needles out of that thin band, the device must sometimes wait arbitrarily long. One rule succeeds for the entire second measurement table. It requires knowing where the arrow started and where the population should end up.

For example, at incoming height .25 the required wait for that rule is about .966 relaxation times. At .001 it is 3.575. Shuffling the same waiting times among launches changes a held-out rate of disagreement from 3.36% to 6.01%. Reading a clock on each launch can reveal information that the histogram of times alone misses.

![The rank rule demands long waits near either endpoint. Every successful bounded-rate rule has a nonzero late fraction at each finite deadline.](relaxclock.png)

## Physical assumptions and shortest comparators

Keep the [perpendicular preparation of 80T](midline.md). Given either first sign $Y$, the old absolute height $t=|n\cdot x|$ has density $f(t)=4\sqrt{1-t^2}/\pi$ on the unit interval and CDF $F(t)=2(\arcsin t+t\sqrt{1-t^2})/\pi$. An exact table of all freely chosen last signs requires $v=|n\cdot x'|$ to have CDF $v^2$ on each branch by [32F](../Receivers/hemisphere-proof.md). The sign repeats. No endpoint has positive probability.

Ordinary projectors give disagreement $\sin^2(\theta/2)$ at angle $\theta$, with no specified time. A classical [redraw](mandatory.md) of a cosine-distributed arrow around $Yn$ gives the same answer. Here we instead require sign-preserving motion. During an elapsed time $\tau$ in seconds let the absolute height $r$ be absolutely continuous, from $t$ to $v$, with

$$
 \dot r\le\gamma r(1-r^2),\qquad u=\gamma\tau,\quad \gamma>0.
$$

The calibrated rate has units of inverse seconds. This is a **new clock**, separate from the sweep duration and the minimum adjustment of [Note 12](../PhaseRouting/README.md). One realization is the [known damping law](relaxclock-protocol.md) $\dot x=\gamma h(n-hx)$ for signed $h=n\cdot x$. It preserves the unit sphere by tangency, gives $\dot h=\gamma h(1-h^2)$ and preserves longitude. For sufficiency allow an independent random rotation around $n$ at no charged time. The old longitude distribution generally fails. The rate bound alone does not imply a correct table.

## How much time is necessary?

The coordinate $\ell(r)=\log(r/\sqrt{1-r^2})$ has derivative $1/[r(1-r^2)]$. The scalar comparison theorem, or direct integration away from the equilibria, gives

$$
 \ell(v)-\ell(t)\le u,\qquad v\le A_u(t)=\frac{t}{\sqrt{t^2+e^{-2u}(1-t^2)}} .
$$

The bound permits retreat. The fastest trajectory gives equality. Since $v^2$ is uniform, $E\ell(v)=0$ by reflection about one half. Substituting $t=\sin a$ gives
$E\ell(t)=(4/\pi)\int_0^{\pi/2}\cos^2 a\log\tan a\,da=-1$.
The constant part of $\cos^2 a$ cancels by reflection. Integrate its cosine part by parts using $(\log\tan a)'=2/\sin(2a)$ and the vanishing endpoint products. Thus **$Eu\ge1$**.

Set $v_*=\sqrt{F(t)}$ and run the fastest trajectory until $u_*=\ell(v_*)-\ell(t)$. The decreasing input density gives $F(t)\ge t\ge t^2$. The wait is nonnegative, finite almost surely and fixes the whole height distribution by quantile matching. Together with the longitude rotation this attains the exact table and mean. At zero and one the matching target is the same equilibrium, so use zero waiting there. Neither assignment makes the waiting rule continuous at those points.

This coupling also minimizes every nondecreasing convex time penalty $\phi(u)$ with finite $\phi(0)$. Subtract the constant and minimize the relaxed cost $c(b-a)=\phi((b-a)_+)-\phi(0)$ with $a=\ell(t)$ and $b=\ell(v)$. For $a_1<a_2$, the difference $c(b-a_1)-c(b-a_2)$ is increasing in $b$ in the weak sense by convexity. Uncrossing two pairs never increases cost. For bounded coordinates approximate the joint law by a finite grid and use the exchange, successively filling the lowest remaining pair. Pass to the limit by continuity. Clip both log coordinates to the same growing symmetric interval and use monotone convergence of positive differences to cover the original tails. Matching quantiles attains the relaxed bound in the actual dynamics. The second moment is about 1.14413538. This argument does not require uniqueness for the mean.

## Every deadline loses something

For any $d\ge0$ and $0<r<1$, all launches starting below $r$ and finishing by $d$ end below $A_d(r)$. Hence

$$
 P(u>d)\ge F(r)-A_d(r)^2\ge r-e^{2d}r^2 .
$$

Taking $r=e^{-2d}/2$ gives **$P(u>d)\ge e^{-2d}/4$** and $E e^{2u}=\infty$. This rules out *every* fixed cutoff, even with perfect knowledge of the input. The exponent is attainable. At zero $u_*=\tfrac12\log(4/(\pi t))+o(1)$, whereas $1-F(t)\sim(8\sqrt2/(3\pi))(1-t)^{3/2}$ gives $u_*=-\tfrac14\log(1-t)+O(1)$ at one. The late fraction is asymptotic to $(16/\pi^2)e^{-2d}$, with an $O(e^{-6d})$ contribution from the pole. We do not claim the universal prefactor is sharp.

For the numerical inverse there is exactly one interior minimum. The derivative of $u_*$ has the sign of $L=t(1-t^2)f-2F(1-F)$, with $L'=f[4(F-t^2)-1]$. Strict concavity of $F-t^2$, zero at both ends and greater than $1/4$ at the midpoint, makes the derivative signs minus, plus, minus. Since $L$ vanishes at both ends it crosses zero exactly once inside.

**A random independent clock also fails.** Let $p=P(u\le d)>0$ at some finite $d$. Independence from $t$ would imply $p F(r)\le A_d(r)^2$, impossible near zero. Independence from $v$ would imply $p(1-r^2)\le1-F(A_{-d}(r))$, impossible near one because the right side is $O_d((1-r)^{3/2})$. These arguments hold on either first-sign branch. They only need independence of that single deadline flag from the indicated height.

This has a consequence for retaining a timestamp. An ideal qubit emerging on a pure ray cannot be an average of different states in resolved time bins. The expectation on the orthogonal line is zero, so positivity forces zero on that line in each positive-weight bin. With no later change, every bin must therefore give the same last-sign table. The hemisphere rule would force the same height law in each bin, contradicting the second inequality. This argument uses all last axes and an actual record timed **before** the final choice. An inaccessible internal duration need not appear in the record.

## Independent checks and scope

Run `python3 -B LocalExchange/relaxclock.py` using the [replay environment](README.md#replay), seed 80022. Integrating the ODE with a crossing event at six inputs gives a maximum timing error below $2\times10^{-10}$ at step cap .025. The coarsest step misses by .000146 near the pole. A shuffled finite assignment agrees with ordered cost within $10^{-9}$ on each grid. Even 1,024 quantiles underestimate the integral by .00183. The disk simulation uses 360,000 draws. At .37 radians the projector gives .03384, the matched stop .03362 (sampling standard error .00030), the shuffled stop .06011 and constant unit time .05698. The numerical cut column gives particular valid cuts, without certification of global optimality. Late-tail simulation counts are sparse.

For a prospective clock-only check use one independently calibrated relaxation time. The lower bound is .03383. Against a separately specified timer with late probability at most .01, allow .004 absolute error for calibration, jitter and missed records combined on each side. Use independent launches, clock calibration by isolated drift measurements, known timestamp latency and a guard interval charged against the budget. Count unresolved records late when challenging the floor. With 4,000 launches reject the bounded-rate exact-table model at 85 or fewer late reports. The binomial risks at the adverse endpoints are .000495 and .000106 or less. This is a design calculation, conditional on independent error bounds and a genuine clock link. The short timer is a comparator hypothesis. Quantum projectors alone predict neither timer.

**Decision.** Smooth motion is possible at the expense of a singular stopping rule that imports the target distribution, a fresh longitude and a new rate. It is less economical than the projector. Next seek a finite comparison using both the clock and a freely chosen final sign.
