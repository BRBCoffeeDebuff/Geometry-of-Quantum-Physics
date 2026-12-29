# 35H · A sharp two-reading bound without any number cutoff

[Physical reading](pair.md) · [Screen and frozen test](pair-protocol.md)

## Fixed optics, unknown source

Take the [35G passive model](floor-proof.md) with arbitrary finite integer $N\ge0$ almost surely, no mean assumption, empty auxiliary modes, common rotation on all occupied modes and one law across experimental settings. The total number sectors are orthogonal. Thus coherence between them does not enter either comparison. The [six recombinations](silence-proof.md) and [passive transformation](weak-proof.md) give

$$
 a=\sqrt{255/256},\quad s=(509+i\sqrt3)/512,\quad r=|s|,\quad
 P_n=\frac12+\frac{a^n+\operatorname{Im}s^n}4,\qquad P=\mathbb E P_N .
$$

The path tap probability stays fixed at $1/256$ regardless of $N$. The separate serial calibration has mutually exclusive one-photon probabilities $1-r,r(1-r),r^2$ for reaching the first detector, second detector or neither. Under ideal threshold readings write $Y=r^N$, $q=\mathbb E Y$, $w=\mathbb E Y^2$. The recorded flags are $I$ for no first detection and $J$ for no detection at either tap, so $J\le I$. All constants and rates here are dimensionless.

**One such reading cannot do the job.** At any fixed through probability $0<b<1$ and any quiet probability $0<q_b<1$, choose $k$ large enough that $b^k<q_b$ and $P_k<.75$. Mix 0 and $k$ with vacuum weight $(q_b-b^k)/(1-b^k)$. This gives exactly $q_b$ with $P<.75$. For $q_b=1$ the source is vacuum. This minimality applies to single vacuum probabilities and unrestricted source laws.

## A change of weights

Set

$$
 h=\log a/\log r,\quad t=-\arg(s)/\log r,\qquad
 F(y)=y^{h-1}-\sin(t\log y),\quad 0<y\le1 .
$$

Then $4P-2=\mathbb E[YF(Y)]$. The sign follows from $t\log(r^n)=-n\arg s$. Both $h,t$ are positive. Since $1-r^2=3060/262144$, the inequalities $x\le-\log(1-x)\le x/(1-x)$ and $\arctan x\le x$ imply $h<.34$ and $t<.59$. Hence

$$
 y^2 F''(y)=(1-h)(2-h)y^{h-1}+t\cos(t\log y)+t^2\sin(t\log y)
 \ge .66(1.66)-.59-.59^2>0 .
$$

Give each number sector its original weight times $Y/q$. The new weights sum to one, have mean $z=w/q$ for $Y$, and average $F$ to $(4P-2)/q$. The singularity at zero causes no problem since $yF(y)\to0$. Jensen and a tangent at the preselected $x=r^{64}$ give

$$
 P\ge\frac12+\frac q4 F(w/q)
 \ge\frac12+u q+v w,\qquad
 u=\frac{F(x)-xF'(x)}4,\quad v=\frac{F'(x)}4 .
$$

The line is exact for $N=64$ and the smooth bound for every fixed number. Even a continuous exponent would obey these two bounds **if** the same real powers and the chosen continuation of the complex phase were supplied. The inequalities cannot establish photon discreteness.

## Exact infimum on the integer lattice

Write $y_i=r^i$. For any feasible pair $q,w$, take $z=\lambda y_i+(1-\lambda)y_{i+1}$ between consecutive nodes with $0\le\lambda\le1$. The exact greatest lower bound is

$$
 P_{\min}=\frac12+\frac q4\left[\lambda F(y_i)+(1-\lambda)F(y_{i+1})\right].
$$

Indeed, interpolate $F$ linearly between consecutive nodes. Increasing secant slopes make this polygon convex and it agrees with $F$ on all possible inputs. Apply Jensen with the same weights. To check sharpness assign original masses $q\lambda/y_i$ and $q(1-\lambda)/y_{i+1}$. They reproduce $q,w$. Their sum is at most one by the identical polygon argument for $1/y$, whose weighted expectation is $1/q$. Put the remaining mass provisionally at $y=0$ with limiting score $1/2$.

* If the remaining mass vanishes, this is an attaining distribution.
* If it is positive and $0<\lambda<1$, replace zero by $y_K$ for a sufficiently distant integer $K$. Solve the three linear equations for total mass, $q$ and $w$. The Vandermonde matrix at the limit is invertible. All masses therefore remain positive for large enough $K$ and the scores converge to the stated bound.
* At a single node $z=y_i<1$ with excess mass, instead take $a'=y_{i-1}, b'=y_i,c'=y_K$. The mass at $a'$ equals $c'(b'-q)/[(a'-b')(a'-c')]$ by averaging $(Y-b')(Y-c')$. This is positive since $w=qb'$ and $q<b'$. The two other masses have positive limits. For $z=1$ only $N=0$ is possible.

In the positive remainder cases the infimum is unattained on finite numbers since Jensen equality would put all mass on the two adjacent nodes. The same constructions give arbitrarily large means at fixed $q,w$. Even an infinite mean is possible by mixing these exact solutions with weights $2^{-j}$ on a sequence whose means exceed $2^j$, $j\ge1$. The pulses in that mathematical example have finite number on each trial. Finite-power sources already suffice for the unbounded family.

## Verification and failed variants

* [Six optical analyzers](pair-optical.csv) use repeated creation of two-mode amplitudes from the vacuum, recombining each pair explicitly. Each calibration also propagates the zero-detection branch through the second splitter. Agreement required within $10^{-10}$, including reversal. No tangent formula drives the propagation.
* [Independent linear programs](pair-opt.csv) minimize the actual score subject to the two readings and normalization, using HiGHS tolerances $10^{-10}$. A cutoff of 256 can **overstate** the floor by .0164. At 12,288 the six comparisons agree within $10^{-8}$. The proof handles higher numbers. [Source tests](pair-data.csv) include a Poisson law of mean 64 normalized on 0 through 255, omitted mass below $10^{-60}$ by the exponential Chernoff bound, and a separate mixture including 50,000.
* [Tail constructions](pair-tail.csv) retain two failed attempts at $K=512$ with negative weights. Those rows are algebraic checks only. Starting at 1,024 the displayed mixtures are physical within the ideal model. At the exact node the solver uses the explicit small coefficient to avoid cancellation.
* For the [false calibration](pair-fake.csv) let $\eta_1=1/(1+\sqrt r)$ and $\eta_2=\eta_1/\sqrt r$. The one-photon no-first and no-either probabilities are $1-(1-r)\eta_1=\sqrt r$ and $1-(1-r)(\eta_1+r\eta_2)=r$. Thus 128 photons imitate both 64-photon readings exactly with a different $P$. Conjugating $s$ also preserves the readings but reverses the imaginary contribution. These are violations of specified premises.

## Calibration and decision

Use one random variable $Z=.5+uI+vJ$ per launch. Its three possible values are $.5,.5+u,.5+u+v$. It is a score, so one value can exceed one. With range $D=u$, $P_{64}=.7576676890892$, $d=(P_{64}-.75)/2-.001>0$, use $n=\lceil D^2\log(100)/(2d^2)\rceil$ independent launches. Reject $P\le.75$ if $\bar Z>(P_{64}+.75)/2$. Hoeffding gives each preselected directional risk at most .01, including failure to detect the exact 64 alternative. This assumes the total discrepancy from the predicted mean of $Z$ is bounded by .001 and the specified path rotation holds. The [design](pair-test.csv) is theoretical. No trials were collected.

Independently calibrate the effective through probabilities, e.g. by flux ratios with independently characterized attenuation and detector efficiencies, mode by mode. For a base error $\delta$ and both bases at most $c<1$, $|b^n-\tilde b^n|\le |\delta|/(1-c)$ by $nc^{n-1}\le\sum_{j=0}^{n-1}c^j$. Weight the two errors by $|u|,|v|$ respectively. The same estimate on a disk controls errors in $a,s$ with weights $1/4$. Include dark, missing and dead-time biases and source drift separately. If calibration itself is statistical, budget its coverage before claiming a total error guarantee. A lower confidence bound for the predicted score above an independently measured upper bound on $P$ would reject the combined device model, subject to simultaneous coverage. It would not by itself distinguish new physics from unwanted loss or wrong phase settings.
