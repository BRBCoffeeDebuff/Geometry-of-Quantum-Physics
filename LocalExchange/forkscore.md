# 73V · A continuous score for four meters

[Index](README.md) · [Prior work and test design](forkscore-protocol.md) · [Program](forkscore.py) · [Data](forkscore-data.csv) · [Checks](forkscore-checks.csv) · [Depths](forkscore-depths.csv) · [Probes](forkscore-probes.csv) · [Rounding](forkscore-rounding.csv) · [Power](forkscore-power.csv) · [Trials](forkscore-trials.csv) · [Replay](README.md#replay)

**Four meters can test the rule without sorting pulses into bins.** Group the meters into two pairs. Within each pair measure the total and the squared difference. If the total is below one unit, count its shortfall from one as a weight. A reading just below one now matters very little. Previously, rounding from 1.000000 to .999999 could change the score by almost one. In the same example the new score changes by a millionth.

Add a correction based on the imbalance between the two pairs. With the proposed fluctuation law the average corrected score must be zero. Yet **any** four readings adding to one and a half score at least $1/32$, however they are divided. This statement refers to the actual total on the same launch, unlike the [previous calculation](splitdepth.md) with a fixed preparation and an assumed first division.

![Independent optimization of the last pair scores and a continuous correction. At right, a reading crosses one and the previous statistic jumps.](forkscore.png)

There is a limit to its usefulness. If the only question is whether the total was one and a half, simply add the four numbers. The new calculation shows how much of a **weighted local fluctuation check** must fail if such totals are common. It does not turn a smooth wave into a detector click.

## Four readings

Use the [same units and nonnegative readings](splitdepth.md#what-is-assumed) as before. Write $x=y+z$ for the total, $y,z$ for the pair totals. A fork with local total $t$ and difference $D_t$ has residual $R_t=D_t^2-t$. In particular $R_x=(y-z)^2-x$. Each label refers to a vertex, even when amounts coincide. The proposed null is $\mathbb E[R_t\mid t]=0$ separately at each vertex. No conditional independence or conditioning on an earlier fork is assumed.

Set $A_t=-(1-t)_+R_t$ and $H(t)=t(1-t)_+^2$. Then $1/4\ge A_t\ge H(t)$ since $|D_t|\le t$. For the two pairs put $B=A_y+A_z$. For $1<x<2$,

$$
 B\ \ge\ H(y)+H(z)\ \ge\ \frac{(2-x)^2}{x}\, yz . \tag{1}
$$

For $y,z\le1$, subtract the right side from $H(y)+H(z)$ to obtain $(x-1)^2(y-z)^2/x$. If $z\ge1$, then $(1-y)^2\ge(2-x)^2$ and $z/x\le1$. Exchange the children for the remaining case.

**Sharp mean under the root condition alone.** Since $4yz=x(x-1)-R_x$, averaging (1) given $x$ yields

$$
\mathbb E[B\mid x]\ge (x-1)(2-x)^2/4 .
$$

Equality holds by sending everything to one side with probability $1/x$ and dividing equally otherwise. Within either pair send the full amount to one meter. The mean squared difference at the first fork is exactly $x$. The construction minimizes the continuous statistic. It differs from the minimizer of the earlier discontinuous score. At $x=1.5$ this uses the equal split one time in three.

## A bound on each launch

Let $h(x)=\min(1,2(x-1))$ on $1<x<2$ and set

$$
 w_2(x)=\begin{cases}
 x-1&0\le x\le1,\\
 h(x)(2-x)^2/(4x)&1<x<2,\\
 0&x\ge2.
 \end{cases}
 \qquad G_2=B+w_2(x)R_x .
$$

This root weight is continuous. On **every** launch

$$
 G_2\ge V_2(x)=\begin{cases}
 H(x)&0\le x\le1,\\
 h(x)(x-1)(2-x)^2/4&1<x<2,\\
 0&x\ge2.
 \end{cases}
$$

Below one, use $A_x\ge H(x)$. Between one and two multiply (1) by $h\le1$ and cancel the $R_x$ term. Above two retain the nonnegative child scores. All local weights depend only on their own local amount. The conditional null gives $\mathbb E G_2=0$ by iterated expectation. Bounded local products suffice even for heavy-tailed sources.

For a region $K$ where $V_2\ge b>0$, $\Pr(x\in K)\le\mathbb E G_2/b$. For example on $[1.5,1.6]$ one can take $b=.024$ by differentiation. A high score can have other causes. **Zero is insufficient to recover the local law.** Sending two units to the first meter every time has $R_x=2$ and $G_2=0$. The test is also blind to many ordinary integer divisions. Unlike a universal conditional moment test, it targets a particular consequence.

## One continuous score at any finite depth

There is a construction covering even the holes above the [first possible fraction](splitdepth.md#first-opening-for-fractions). Its sensitivity can be extremely poor. Start with $G_1=A_x$, $V_1=H$ and the formulas above for depth two. Assume each child score at depth $d-1$ is at least a continuous nonnegative function $V$ of its own total, vanishing exactly on $S_{d-1}$ in 73U. For $d\ge3$, $x>1$ compute

$$
 m(x)=\min_{0\le y\le x}\big\{V(y)+V(x-y)+\big((2y-x)^2-x\big)_+\big\},\qquad
 w_d(x)=\frac{m(x)}{1+x+m(x)},\qquad
 V_d(x)=m(x)w_d(x).
$$

For $x\le1$ use $w_d(x)=x-1$ and $V_d(x)=H(x)$. Define $G_d$ to be the sum of the two child scores plus $w_d(x)R_x$. The minimization uses the total only. It does not fit the actual division on the trial.

* For $R_x\ge0$, the children and the positive residual together give at least $w_d m$ since $0\le w_d\le1$ for $x>1$. For $R_x<0$, the children give at least $m$, and $m-w_dx\ge w_dm$. For $x\le1$, use the one-fork inequality.
* For $x>1$, $m=0$ exactly when a pair in $S_{d-1}$ attains squared difference at most $x$. The same pair also belongs to every earlier level. Starting at level zero and using (2) of 73U repeatedly puts its sum into all the required earlier sets. Thus the zero set of $V_d$ is exactly $S_d$.
* Substitute $y=ux$ to minimize a continuous function on a fixed compact interval of $u$. The minimum is continuous and goes to zero at one by trying $(1,x-1)$. At sufficiently large totals it vanishes by equal division since $S_k$ contains $[2^{k-1},\infty)$ for $k\ge1$. This follows by induction from the one-level result. All local products are bounded and continuous, as is the whole finite sum.

Hence $G_d\ge V_d\ge0$ pointwise and $\mathbb E G_d=0$ under the exact null. Each forbidden total receives a strictly positive lower bound without estimating conditional means. Conversely the support theorem already says which totals could arise from **some** valid tree. A zero score on a particular collection of readings need not supply such a tree with those same readings.

## Precision and negative controls

The two-level score is in $[0,.75]$. Each pair costs at most .25. Below one the root also costs at most .25. From one to two its positive contribution is bounded by $(x-1)(2-x)^2/4\le.25$. The rest is zero. A change in all four readings with sum of absolute errors $\eta$ changes $G_2$ by at most $6\eta$. On a smooth piece the partial derivative of a pair score is bounded by $t+(1-t)(1+2t)\le1.5$ for $t\le1$. For $1<x<2$, $|w_2'|\le1.25$, $|w_2|\le.25$, $|R_x|\le2$ and each residual derivative is at most 5 in absolute value. Thus the full derivative per coordinate is at most $1.5+2.5+1.25<6$. At or below one the same pair bound applies to the root. Continuity and integration along a segment finish the claim.

Calibrate linearity, background, common gain, losses and nonnegative processing independently, including saturation tests at the highest admitted readings. A mean absolute error sum of $1/3000$ in these units suffices for absolute mean score bias .002. This is a demanding **sufficient** calibration. For a direct total, an absolute error below .25 on each launch would already separate 1.5 from all whole values using a midpoint cut. These are different precision goals. The discontinuity example uses balanced children in the left pair, one unit entirely on the rightmost side of the other pair. It illustrates sensitivity on arbitrary data, without claiming that example obeys the null.

At 12,000 independent trials reject the exact null for a mean above $.002+.75\sqrt{\log(1000)/(2n)}=.014724$ (rounded). Hoeffding gives size at most .001. Twice the cutoff is below $1/32$, assuring power at least .999 for a 1.5 preparation even allowing the bias both ways. The equally mixed control exceeded the cutoff in this simulation. Its power guarantee needs more launches, e.g. 65,000. The smaller run and other alternatives are diagnostic only. Keep empty launches. No claim of rejection on physical data.

The [program](forkscore.py) checked rational pairs, minimized over continuous intervals and solved independent linear programs for probabilities at 81 totals. The programs reproduce the sharp mean within $10^{-9}$. The 12,000 trial scores were zero for ordinary two-unit routing, .03125 for the least favorable 1.5 control, .3125 for a uniform wave of total 1.5 and zero for the deliberately wrong all-left two-unit rule. The 30,000 perturbed examples check the error estimate. Seed 73022.

At depths 1–6, restricting both minimization and pair enumeration to the same quarter, tenth and twentieth grids gave identical zero sets. The recursion used 55 decimal digits. At 13.9 and six levels the twentieth grid penalty is only about $2.2\times10^{-62}$. Minimizing over the continuum can only reduce this penalty by monotonicity of the recursion. This illustrates weakness of this particular bound. It is neither an optimal signal estimate nor an impossibility theorem for other tests.

**Decision.** Keep the two-level curve as a diagnostic and the general construction as a proof. For a known calibrated unit and an observable total, the direct support check is simpler. The conventional independent sign calculation still explains the assumed moment faster. The consequential unresolved step is the physical origin of that moment and its scale.
