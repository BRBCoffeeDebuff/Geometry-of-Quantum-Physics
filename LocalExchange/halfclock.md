# 64U · The sharp limit when every pair of phases is compared

[Index](README.md) · [Prior work and test design](halfclock-protocol.md) · [Program](halfclock.py) · [Data](halfclock-data.csv) · [Checks](halfclock-check.csv) · [Trials](halfclock-trials.csv) · [Replay](README.md#replay)

At 1% color error the ordinary filter puts **56.33%** of reports into the bright half of a beat. Even the whole family of [partial rate tests](dimclock.md), with every phase and every gate, permits **58.95%**. There is a sharp difference between spending part of a budget and accounting for the entire budget.

Here is the geometry behind that number. On a clock face give the dim half a little more weight. Pair each point with the point half the *weight* away. The pairs are almost opposite, with a small bend near the sides. Every pair must carry enough probability to cover the two partial counts. Adding them now gives extra weight to the dim half, so that it cannot become too empty. A particular clock meets all these bills exactly on the chosen pairs.

![Freely optimized bins approach the extremal clock, with a visible gap above the standard filter in the bright half.](halfclock.png)

This is an exact optimization for a **relaxation** of the optical model. The extremal distribution fails a full mixer comparison. Its larger probability is no prediction of new physics.

## The constraint in clock coordinates

Use the beat circle in radians with uniform probability $m(dx)=dx/(2\pi)$ and set $q=1-\epsilon$. Use one excitation with equal input powers, calibrated neutral splitting, symmetric color error, pure clocks uniform, unit efficiency and translation of a common time law $M$ with relative phase. At arm phase difference $\alpha$ the selected minus exits in [64S](dimclock.md) contribute $q\sin^2(\alpha/2)m$ in total. The partial test on all gates is
$$
 M+T_\alpha M\ \ge\ q(1-\cos\alpha)m \qquad\text{for every }\alpha ,
 \tag{1}
$$
where $T_\alpha$ translates a measure by $\alpha$. This is half the squared chord of the two phases times $q$. Write $H=[-\pi/2,\pi/2)$.

For a density $f$ relative to $m$ the constraint reads
$$
 f(x)+f(y)\ \ge\ q(1-\cos(x-y)). \tag{2}
$$
For the upper bound even atoms are allowed. Use the density of the absolutely continuous part at points of differentiation of $M$. Apply (1) to two shrinking equal arcs centered at the chosen points. This proves (2) for *every pair* of good points, sufficient even when integrating along a curve. A product-almost-everywhere statement alone would be insufficient.

## A matching bound and construction

Put $\ell=\pi/2$. Choose $0<D<\pi/4$ and $s=D/(\pi-D)$. Weight $H$ by $1-s$ and its complement by $1+s$, defining a probability $w\,dm$. Let $T$ advance half the weighted circumference. It is an increasing involution modulo $2\pi$ and preserves this probability. Explicitly $T(x)=x+\pi+h(x)$, with $h$ odd, periodic, and on $[0,\pi]$
$$
 h(x)=-D\min\left(\frac{x}{\ell},\,1,\,\frac{\pi-x}{\ell-D}\right).
$$
This follows by matching weighted lengths from $0$ and $\pi$. On the three pieces the slopes of $T$ are $(1-s)/(1+s),1,(1+s)/(1-s)$ respectively. In particular $T$ and its inverse preserve null sets. Under the weighted law, $|h|$ has a uniform part on $[0,D]$ of mass $1-s$ and a point mass $s$ at $D$.

Integrate (2) at $y=T(x)$ against that law, adding the nonnegative weighted singular mass on the left. Write $\operatorname{sinc}D=\sin(D)/D$. This gives the upper bound
$$
 1-s(2M(H)-1)=\int w\,dM \ \ge\
 q\,K,\qquad K=\frac{1+(1-s)\operatorname{sinc}D+s\cos D}{2}. \tag{3}
$$

**Why this pairing really works globally.** Define an even periodic function $F$ by
$$
 F'(x)=\sin h(x),\qquad F(0)+F(\pi)=2 .
$$
The derivative is odd so a periodic primitive exists. Then $F(x)+F(Tx)=1-\cos(x-Tx)$. Indeed $h(Tx)=-h(x)$, so differentiation gives the same derivative on both sides, with equality at zero.

For any fixed $x$ minimize $G(y)=F(x)+F(y)-1+\cos(x-y)$. Stationary points satisfy $\sin h(y)=\sin(y-x)$. The branch $y-x=\pi-h(y)$ gives $T(y)=x$ modulo the period. The other branch gives $y-h(y)=x$. The functions $y+h(y)$ and $y-h(y)$ are strictly increasing lifts of degree one because every slope of $h$ has absolute value less than one. There is one root on each branch and they are distinct. At $y=Tx$ the derivative of $G$ changes from negative to positive since $\cos h(y)>0$ and $y+h(y)$ increases. This holds also at a corner by one-sided slopes. Thus the contact is the global minimum and equals zero. Taking $y=x$ proves $F\ge0$.

Choose $D$ so that $q\int F\,dm=1$. Then $M=qF\,dm$ satisfies every comparison and attains (3). This supplies both directions of the proof without assuming [a global convex transport cost](halfclock-protocol.md). For reproduction integrate the three pieces of $F'$ to get
$$
 J(D)=\int F\,dm
 =1+\frac{-(\pi-D)(1-\operatorname{sinc}D)+(\ell-D)(1-\cos D)+D^2\sin D/2}{\pi}.
$$
Here $J(0)=1$ by continuity and $J(\pi/4)=1.06788\ldots$. Any interior root of $qJ(D)=1$ suffices. At .01 error the root is between .32019 and .32020 radians, $s\simeq .113487$. The exact maximum is
$$
 \boxed{M(H)_{\max}=\frac12+\frac{1-qK}{2s}=.5895039674\ldots}.
$$
The [independent rational check](checks/clock_bounds.py) brackets a root between .3201919647944 and .3201919647945 using alternating series. It bounds the bright mass between .58950396744 and .58950396746 by integrating the bright part of the construction directly. The numerical root in the data uses a floating-point stopping tolerance. A first attempted rational bracket ending at .3201919647944 was too narrow and failed the sign test by about $1.2\times 10^{-15}$.

For perfect labels use [64T](oddclock.md) or take $s\downarrow0$ in (3). The bound is then $1/2$. At 10% error this certificate is outside its proved range. The grid result there is only numerical.

## Where it breaks

At exactly opposite phases both exits are pure colors. **Full** balance forces $M+T_\pi M=2m$, since both pure readings are uniform. But the extremal clock has $q[F(0)+F(\pi)]=2q<2$ and is continuous, so a small interval exposes the failure. The discarded off-tag reports matter. One may label the open clock by fair random tags at equal powers to meet the two individual selected partial bounds as well. This still does not furnish the missing full balance.

## Independent checks and readout

Run **python3 -B halfclock.py**. Maximize the first half of a nonnegative histogram under every pair inequality for equal bins on a circle. These discrete inequalities follow by integrating (1), so a coarser grid can overestimate the maximum. The program never uses the candidate function in this optimization. At 1% the upper values for 24, 96 and 384 cells are .601031, .590223, .589556. Independently integrated masses and (3) agree within $10^{-10}$. At zero error 384 cells initially missed the .001 tolerance by giving .503213. Extending to 1,536 cells gives .500803, checking also the omitted inequalities after solving a smaller set. [Pair checks](halfclock-check.csv) use 1,024 phases, separate from the proof.

For the registered one-gate design keep every incident trigger, calibrate tag error, losses, timing response, source phase and invalid events independently. At the stated input a joint wave filter or single-excitation covariant quantum detector gives at most $1/2+2\sqrt{\epsilon(1-\epsilon)}/\pi=.563343$ by [the usual visibility bound](beatlabel.md). The extremal rule gives .589504. For 100,000 independent launches, seed 64021, the simulated fractions were .56442 and .58837. Above .576 reject the calibrated standard bound. With total adverse bias at most .003 the sampling risks are below $9\times10^{-9}$ for false rejection and $3\times10^{-10}$ for a miss under the specific extremal law, plus calibration risk. Independent ideal time draws gave .82021 and already fail (1). This exercise distinguishes response assumptions. No experiment or alternative detector realizing the extremal law is claimed.
