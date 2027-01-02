# 74C · One extra tag measures where the action went

[Index](README.md) · [Prior work and test design](onetag-protocol.md) · [Program](onetag.py) · [Data](onetag-data.csv) · [Sharp factor](onetag-maximum.csv) · [Curve](onetag-curve.csv) · [Optimization](onetag-lp.csv) · [Controls](onetag-controls.csv) · [Power](onetag-power.csv) · [Trials](onetag-trials.csv) · [Replay](README.md#replay)

Imagine two sources. Each sends a little more than a unit to one meter on some trials and a little less to the other on others. Adjust the rates so the vertical component in the [phase circle](onecontrast.md) cancels. Swap the meters. **The entire phase reading stays identical**, yet the average at the first meter changes from .43517 to .31483 units.

There is a simple repair. Keep the first phase tag in place and turn off the second one for an independent group of launches. Now the two in-phase readings, together with the calibrated mean total, leave an uncertainty of only .00226 units in this example before sampling error. No assumption about the largest permitted pulse is needed in the mathematical comparison.

![The one-setting ambiguity shrinks more slowly than the two-setting bound. Simulated intervals at the two settings separate the mirrored sources.](onetag.png)

The improvement comes from the **slope at the point of contact**. Near a whole unit, the loss of the in-phase component follows the input amount to first order. The vertical component does not. We estimate the average action delivered to a port, which equals a click probability only in the ideal zero-or-one model with an appropriate detector.

## Two real contrasts and a short bound

Use the fixed preparation and calibrations of [74B](onecontrast.md), with $X,Y\ge0$, $S=X-Y$, $\mu=\mathbb E(X+Y)<\infty$. Put
$$
 f(u)=\frac{1-\cos(\theta u)}{c},\quad c=1-\cos\theta,\quad
 \tan(\theta/2)=\theta,\quad 0<\theta<\pi.
$$
Measure $Q=\mathbb E f(S)$ with opposite tags and $R=\mathbb E f(X)$ with only the first tag. Each is twice a difference-port probability divided by $c$. Let $\Delta=\mu-Q$. Then
$$
 R\le\mathbb E X\le\min(\mu,R+K\Delta),\qquad K=1.08536979227\ldots . \tag{1}
$$

A short derivation gives the slightly looser constant 1.19003. Pointwise $f(x)\le x$ for $x\ge0$. Let $b=\min(x,y)$ and $s=x-y$. Then $x=s_++b$, and $|f'|\le1/\sin\theta$. Thus
$$
 x-f(x)\le |s|-f(s)+(1+1/\sin\theta)b
 \le\tfrac12(1+1/\sin\theta)\,[x+y-f(s)] .
$$
Take expectations. When zero deficit is established, $R$ is exactly the average delivered to the first meter. Geometrically the second tag choice measures just one coordinate against the same supporting line.

## Why the first setting alone loses precision

Even measuring the full complex number $\chi=\mathbb E\exp(i\theta S)$ cannot generally improve on square-root scaling with the deficit. For $0<\mu<1$, take $x_\pm=1\pm u$ with small $u>0$. Use outcomes $(x_+,0),(0,x_-)$ with probabilities proportional to $\sin(\theta x_-),\sin(\theta x_+)$ respectively. Normalize **their mean total** to $\mu$ and put the remaining probability on vacuum. This is possible for small $u$ by continuity. The imaginary parts cancel. Reflecting both ports conjugates the same real number. But the first-port means differ by
$$
 \mu(1-\theta\cot\theta)u+O(u^3),\qquad
 \Delta=-\tfrac12\mu f''(1)u^2+O(u^3).
$$
The first expansion follows by dividing $x_+\sin(\theta x_-)-x_-\sin(\theta x_+)$ by their corresponding sum and multiplying by $\mu$. The second uses $f(1)=f'(1)=1$. At $u=.05,\ \mu=.75$ the ambiguity is .12035, the deficit .00207405. The two-setting width in (1) is .00225111.

For completeness the square-root **upper** rate follows from a scalar inequality. There is a finite $C$ with
$$
 |s-f'(s)|^2\le C^2 |s|\big(|s|-f(s)\big).
$$
By oddness take $s\ge0$. On $[.75,1.25]$, $g(s)=s-f(s)$ satisfies $g(1)=g'(1)=0$ and $g''\ge m=-\theta^2\cos(.75\theta)/c>0$. Hence $g(s)\ge m(s-1)^2/2$. The left side is at most $(1+\theta/\sin\theta)^2(s-1)^2$. Outside this interval $g(s)\ge k_{.25}s$ by [74B, Eq. (2)](onecontrast.md#what-survives-error), and the left side is at most $(1+\theta/\sin\theta)^2s^2$. Take the larger required constant. Cauchy–Schwarz gives
$$
 \left|\mathbb E X-\tfrac12(\mu+\operatorname{Im}\chi/\sin\theta)\right|
 \le (C/2)\sqrt{\mu\Delta}.
$$
Here $f'(s)=\sin(\theta s)/\sin\theta$. This proves the rate. The constant in this last comparison is not optimized.

## Sharp factor for the additional setting

Let $P=2\pi/\theta$, $a=P-1$, $H(v)=v+f(v)$ and $g(v)=v-f(v)$ for nonnegative $v$. For fixed $x$ maximize $g(x)/(x+y-f(x-y))$. With $y>x$, the denominator is at least $2x$ by the scalar bound. Otherwise write $v=x-y$ and minimize $2x-H(v)$ over $0\le v\le x$.

In each period of the cosine, $H$ first increases to $a$, decreases to $P/2+1$ and increases again to $P$, using coordinates relative to the start of the period. This follows from $H'=1+\sin(\theta v)/\sin\theta$. Also $H(a)=H(P)=P$ and $H(v+P)=H(v)+P$. Thus if $x=jP+t$ with $0\le t<P$, the worst ratio is at most one for $t\le a$. Otherwise the earlier peak gives
$$
 \frac{g(t)+jP}{2t-P+jP}\le\frac{g(t)}{2t-P}.
$$
Here the last ratio is at least one since $H(t)\le P$. If a denominator vanishes the original pointwise inequality is immediate from 74B.

The derivative of the last ratio has the sign of
$$
 N(t)=(1-f'(t))(2t-P)-2g(t).
$$
It starts at zero at $a$, increases to $3P/4$ and then decreases to a negative value at $P$, since $N'=-f''(t)(2t-P)$. There is one interior maximizer $t_*=2.260868\ldots$. Put $K=g(t_*)/(2t_*-P)$. This proves (1) with equality in the upper error factor at $(x_*,y_*)=(t_*,t_*-a)$.

**Neither edge of the interval can be dropped in general.** Fix $0<R<\mu<1$ and sufficiently small deficit $d>0$. For the upper edge use mass $z=d/(2t_*-P)$ at the maximizing pair. Add unit masses in the first and second ports with probabilities $R-z f(t_*)$ and $\mu-z(x_*+y_*)-(R-z f(t_*))$. Fill the remainder with blanks. For the lower edge take the two unit outcomes with probabilities $R,\mu-R-d$ and put probability $d/P$ on $(0,P)$, otherwise blank. Both have identical $\mu,Q,R$. Their first-port means differ by exactly $Kd$. These particular edge constructions use the two **real** readings only.

Even if both imaginary readings are added, the error cannot always shrink faster than linearly. Place probability $d/P$ at $(P,0)$ or $(0,P)$, plus the same ideal remainder of mean $\mu-d$. Both phase settings see only full turns from that pulse. The first-port means differ by $d$. This is why unbounded amounts cannot simply be identified from a phase modulo one cycle.

## Precision and simulation

Randomize the two settings after preparation, using fresh independent launches and the same coupling. Check sign, gain, visibility, offsets, missed gates and preparation drift with independent controls. Switching sources between settings invalidates the proof. In particular taking the signed reading of the first example and the extra reading from its reflection yields a false interval. If high pulses can escape mean calibration, no accuracy promise here is available.

Use $n$ launches per setting. With absolute rate bias .001 per setting and a separate guaranteed .001 error on the calibrated mean, use
$$
 e=\frac{2}{c}\left(.001+\sqrt{\frac{\log(4000)}{2n}}\right),\qquad \mu_+=\widehat\mu+.001.
$$
Four one-sided Hoeffding tails give simultaneous coverage at least .999 per source. Substitute $\widehat R-e$ for the lower bound, $\widehat R+e$ and $\max(0,\mu_+-\widehat Q+e)$ for the upper calculation, clipping to $[0,\mu_+]$. An inconsistency outside the calibration bands requires investigation. Blanks are retained. Reject a first mean of .375 if it lies outside. The bands per source are separate, without a joint .999 claim across both simulated alternatives.

At 32,768 launches per setting the simulated intervals were $[.42000,.47005]$ and $[.30430,.35333]$. Both excluded .375. A worst-case power guarantee from the same inequalities at that sample size applies only to the first mirrored alternative. At 65,536 per setting it applies to both individually. The 512-run was descriptive. A direct energy meter provides the average more simply when calibrated and unsaturated. With bounded readings ordinary sampling applies directly. The tag comparison measures bounded rates but still needs independent control of the mean total.

[The program](onetag.py) uses direct complex averages and explicit binary trials, seed 74003. Global numerical optimization up to 12 units, mesh refinement, linear programs over distributions, and random cases through $10^5$ units check the result. The optimization reproduces $K$ to $10^{-6}$, algebraic checks use $10^{-9}$. The [edge controls](onetag-controls.csv) include both attaining distributions. All are calculations or simulations.

**Decision.** Keep the one-extra-tag rule. A small deficit controls the destination's share of the total mean at linear order without estimating any high moment. It does not count arbitrarily small events or prove a mechanism that selects a destination. The next question is whether a minimum of actual action at fixed interference data explains the saturation assumption, and what data such a principle would have to take as given.
