# One threshold suffices when the seed is free

[Explanation](oneline.md) · [Sources and registration](oneline-protocol.md) · [Checks](oneline-check.md)

## Claim

Use the [47Q conventions](softmeter-proof.md). Observe position once after a shift $\pm d/2$ with equal priors and independent Gaussian blur $\sigma>0$. Allow any one-mode preparation with $\langle H\rangle\le B$, $H=-\partial_x^2+x^2$, $1\le B<\infty$. Allow **every** measurable rule $0\le f(y)\le1$ giving the probability of declaring plus at reading $y$. Every start must declare. Even when both choices are optimized jointly, the minimum error is exactly the [47Q value](softmeter-proof.md) attained with $f(y)={\bf1}_{y>0}$. This also allows a classical label, independent of the sign, to choose seed and rule under an average budget. No quantum partner is retained.

Equivalently, among blurred position densities of allowed waves, the TV distance between their two translates is maximized by the centered optimizing wave. Indeed the classical Bayes error for densities $p_\pm$ is $(1-\|p_+-p_-\|_1/2)/2$. A rearrangement of an arbitrary wave need not increase this distance. We compare the **energy plus weighted error** instead.

## 1 · A possibly tangled decision rule defines a slow coordinate

Let $h$ be the density of a normal error plus an independent uniform draw on $[-d/2,d/2]$. Write $F$ for its CDF. This even, strictly positive, smooth density is log-concave by log-concavity of convolution and strictly decreasing on the positive half. Define

$$
G(x)=\int f(y)h(y-x)\,dy,\qquad z(x)=F^{-1}(G(x)).
$$

Rules constant zero or one a.e. have error $1/2$ and can be discarded. Otherwise $0<G<1$. Averaging over the window before differentiating shows the local sign error to be

$$
W_f(x)=\tfrac12-\tfrac d2 G'(x),\qquad G'(x)=h(z(x))z'(x).
$$

In particular the centered threshold has $G=F$ and $z(x)=x$.

**Slope bound.** At fixed $G(x)$, the maximal $G'(x)$ comes from selecting the upper tail of $h(y-x)$ with that mass. The score $-h'(y-x)/h(y-x)$ is increasing, so transferring any weight from lower to higher scores can only improve the integral. The upper tail starts at $y=x-z(x)$ by symmetry. Its derivative with the decision region held fixed is $h(z(x))$. Hence $z'(x)\le1$. Complementing the decision gives the lower bound $-1$. This step uses a classical location-family inequality.

## 2 · A comparison on a half-line

Fix the energy multiplier $k>0$ in 47Q and put $\eta=kd/2$. Subtract the common constant $k/2$. Let $E$ and $w$ be the ground energy and normalized positive wave of $H-\eta h(x)$. The wave is even decreasing by symmetric rearrangement. We will show

$$
H-\eta G'(x)\ \ge\ E
$$

as quadratic forms. Each shifted well $H-\eta h(x-c)$ already has bottom at least $E$ by the same rearrangement, since the positive weight $h$ is even decreasing.

For a point $x\ge0$ and arbitrary real $z$, let $u(t)$ solve

$$
-u''+[(x+t)^2-\eta h(z+t)]u=E u,\qquad u(0)=1,\quad u\in L^2(0,\infty).
$$

Write $B_*(x,z)=-u'(0)$. The right Dirichlet ground energy is strictly above $E$. Equality would extend its ground state by zero to a whole-line minimizer with an open set of zeros. The same argument applies at **any** finite cut of this shifted well. Thus the decaying solution exists uniquely up to scale and extends positively to the whole line. For example, solve with boundary one by subtracting a smooth lift and using the right Dirichlet resolvent. The gap and bounded local form perturbations give differentiability in $x,z$. Boundary Wronskians at positive infinity vanish for decaying solutions and their parameter derivatives, equivalently by the half-line Green identity.

Translation along $x,z$ together and differentiation in $z$ separately give

$$
(\partial_x+\partial_z)B_*=E-x^2+B_*^2+\eta h(z),\qquad
\partial_z B_*=-\eta\int_0^\infty h'(z+t)u(t)^2\,dt .
$$

For the first identity, the new solution at $(x+s,z+s)$ is $u(t+s)/u(s)$. For the second, differentiate the ODE and integrate the derivative of $u\partial_z u'-u'\partial_z u$, which is $-\eta h'(z+t)u^2$.

**Crucial estimate.** For all $x\ge0$ and all $z$,

$$
\partial_z B_*\le\eta h(z).
$$

* If $z\ge x$, compare with $w(x+t)$. On $t\ge0$ the potential for $u$ is at least the centered one. The Wronskian $w(x+t)u'-w'(x+t)u$ increases to zero. Hence $u/w(x+t)$ is nonincreasing. Here $u$ is itself nonincreasing, so the integral of $h'(z+t)u^2$ is at least $-h(z)$.
* If $z<x$, compare with $v(t)=w(z+t)$ on the **whole line**. The derivative of $vu'-v'u$ is $(x-z)(x+z+2t)vu$. The Wronskian decreases then increases to zero. It cannot be positive on the decreasing part. If positive anywhere there, it would be bounded below by a positive constant all the way to the left. Integrating $(u/v)'$ backwards would force $u/v$ negative since $\int_{-\infty}^{t_0}v^{-2}=\infty$. Hence $r=u/v$ is nonincreasing. The derivative $h'(z+t)$ has positive sign before $t_*=\max(0,-z)$ on the half-line, and negative sign after. Thus

$$
\int_0^\infty h'(z+t)u^2\,dt
\ \ge\ r(t_*)^2\int_z^\infty h'(y)w(y)^2\,dy
\ \ge\ -r(t_*)^2 h(z)w(z)^2\ \ge\ -h(z).
$$

The middle inequality follows by parts. The omitted integral of $h(w^2)'$ from $z$ to infinity is nonpositive even when $z<0$, by oddness and cancellation up to $|z|$. The last step uses $r(t_*)\le r(0)=1/w(z)$. In this case the wave $u$ can initially **increase**.

## 3 · Put the halves together

Along the actual coordinate let $b(x)=B_*(x,z(x))$ for $x\ge0$. The slope bound and crucial estimate yield

$$
b'=E-x^2+b^2+\eta G'
       +(1-z')(\eta h(z)-\partial_z B_*)\ \ge E-x^2+b^2+\eta G'.
$$

Completing a square for a smooth compactly supported test wave $\psi$ gives

$$
\int_0^\infty [|\psi'|^2+(x^2-\eta G'-E)|\psi|^2]\,dx
\ge \int_0^\infty|\psi'+b\psi|^2\,dx+B_*(0,z(0))|\psi(0)|^2 .
$$

Reflect the other half using $\widetilde G(x)=1-G(-x)$, so $\widetilde z(x)=-z(-x)$. Its boundary term uses $B_*(0,-z(0))$. Their sum is nonnegative. Indeed glue the two normalized decaying solutions at zero. Together they see the **same** potential $x^2-\eta h(x+z(0))$ on the whole line. Integration by parts gives exactly the sum of the two boundary coefficients for the glued wave's form minus $E$ times its squared norm. The shifted-well lower bound proves the sign.

The test waves form a core and $G'$ is bounded. This proves the desired inequality. Restore $k/2$, take expectations and use the multiplier from 47Q to conclude the sharp result. Averaging the same inequality over labels costs only their mean excitation. For $B=1$ only vacuum is possible and a centered threshold is Bayes optimal.

**Zero blur.** For each fixed seed the normal convolutions tend to its position density in $L^1$, so risks converge for every fixed rule. The optimum threshold risks converge by [47Q](softmeter-proof.md). Pass to the inequality for each competitor before taking the infimum. The ideal limit includes exact separation at and above the box budget. The argument assumes the measurement of position and the oscillator energy. It does not cover arbitrary joint quantum tests or abstention.
