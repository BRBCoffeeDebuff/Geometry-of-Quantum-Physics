# 59F · A minimax theorem from one size-biased ordering

[Reader](overlapcost.md) · [Checks](overlapcost-check.md) · [Literature and protocol](overlapcost-protocol.md)

### Result

Use the fixed positive diagonal likelihood system and cost $Q_L(p)$ of [59E](anyinput-proof.md). Let $2\le s\le m$. Interpolate the following values linearly between consecutive integers $j=1,\ldots,m$,
$$
B_s(j)=\frac1s\left[\frac m j\left(1-\frac{\binom{m-s}{j}}{\binom m j}\right)-1\right].
$$
With $r=1+(m-1)C$, the exact price is
$$
\inf_L\sup_p Q_L(p)=\max_{2\le s\le m}B_s(r).
$$
The symmetric list meter with sizes bracketing $r$ attains it. Every minimizer has constant positive likelihood within each report’s support, almost everywhere. This is a necessary condition. Arbitrary mask systems need not be optimal.

The upper bound is the pair argument in 59E. For the lower bound it suffices to show **for each $s$** that the average cost over uniformly lit groups of size $s$ is at least $B_s(r)$. A single worst group then suffices. An instrument can have extra outputs and need not respect permutations.

### A common reference for every report

For report $y$ put $\mu_y=\sum_i L_{yi}/m$ and $x_i=L_{yi}/(m\mu_y)$ on the nonempty reports. These are the report probability and posterior under the fully uniform reference input. For densities use the same identities with integration. Write $A(x)=(\sum\sqrt{x_i})^2$. The prescribed overlaps imply $E_\mu A=r$. In fact the lower bound needs only the mean pair overlap.

Light a uniformly chosen group $S$ of size $s$, equally on its members. Its report probability is $\mu_y(m/s)x(S)$, where $x(S)=\sum_{i\in S}x_i$. Hence the mean cost is $E_\mu F_s(x)$ with
$$
F_s(x)+1/s=\frac m s E_S\frac{\sum_{i\in S}x_i^2}{x(S)}.
$$
Use zero for dark groups. This factor of $x(S)$ in the report probability matters. Averaging already normalized posteriors without it changes the experiment.

### One ordering evaluates every group

Take a size-biased permutation $\sigma$ of the positive coordinates of $x$, appending zeros. This is the [standard random order](overlapcost-protocol.md) given by independent exponential times with rates $x_i$. Only its restriction property is needed. The first positive member of any group is $i$ with probability $x_i/x(S)$. The expected value of that member’s coordinate is exactly the ratio above. A group of zeros contributes zero.

Set $h_a=E x_{\sigma(a)}$. These means decrease weakly. Given the earlier selections and the unordered next pair of positive sizes $u\ge v$, their two order probabilities are proportional to $uv/(T-u)$ and $uv/(T-v)$ with $T$ the remaining mass before the pair. The larger is at least as likely to come first. Zeros cause no difficulty. Since the coordinates sum to one, $h$ is a mixture of uniform prefixes with probabilities
$$
w_j=j(h_j-h_{j+1}),\qquad h_{m+1}=0,\qquad
h_a=\sum_{j\ge a}w_j/j .
$$
A uniformly chosen group has first rank $a$ with probability $\binom{m-a}{s-1}/\binom m s$, independent of the ordering. Write $g_a=\binom{m-a}{s-1}/\binom{m-1}{s-1}$. Then
$$
F_s(x)+1/s=\sum_a g_a h_a
=\sum_j w_j\,\frac1j\sum_{a=1}^j g_a
=\sum_j w_j[B_s(j)+1/s] .
$$
For the last step, the prefix is hit with probability $1-\binom{m-j}s/\binom m s$.

### How long a prefix is needed?

Let $J$ have law $w$. Summation by parts and pairwise ordering give
$$
EJ=\sum_a(2a-1)h_a
=1+4\sum_{i<l}\frac{x_ix_l}{x_i+x_l}=:H(x)\le A(x).
$$
For each pair the expected mass of its later member is $2x_ix_l/(x_i+x_l)$. The inequality is the harmonic versus geometric mean, with equality precisely when the positive coordinates all agree. Zero pairs contribute zero. This $H(x)$ is a dimensionless mean size, separate from the height calibration of the recording wave.

The sequence $g_a$ is decreasing and discretely convex by Pascal’s identity, with a strict drop at the first step. Its prefix averages decrease strictly and are convex too. For a direct proof, expand any decreasing convex finite sequence into its last value plus nonnegative multiples of $(b-a)_+$ using successive slope differences, including the last downward slope. The prefix averages of this last function are $b-(j+1)/2$ up to $j=b$ and $b(b-1)/(2j)$ thereafter. The successive slopes are nondecreasing across the join. This proves convexity of the interpolated $B_s$.

Apply Jensen twice with the monotonicity in between,
$$
E_\mu F_s(x)\ \ge\ E_\mu B_s(H(x))\ \ge\ E_\mu B_s(A(x))\ \ge\ B_s(r).
$$
This closes the gap for all $m$. At a maximizing $s$, equality of the endpoints forces $H=A$ almost surely by strict decrease. Thus the report rows must be masks. The argument also covers $s=2$, for which $B_s$ is affine.

### Stability and the cost of an entire history

For a maximizing $s$, let $\beta=\min_{j<m}[B_s(j)-B_s(j+1)]>0$. A meter within $\epsilon$ of the minimax value satisfies $E_\mu(A-H)\le\epsilon/\beta$. Each pair contributes $2ab(a-b)^2/(a^2+b^2)$ to $A-H$ for $a=\sqrt{x_i},b=\sqrt{x_l}$. Fix the largest $b$ and round each amplitude to 0 or $b$ at $b/2$. For $a\le b/2$ the pair contribution is at least $a^2/2$, and above that it is at least $(a-b)^2/2$. The squared rounding error is therefore at most $2(A-H)$. Projecting onto the chosen uniform ray can only reduce it. Normalizing that projection to unit length increases the squared distance by a factor at most two, from $1-\cos^2\theta$ to $2(1-\cos\theta)$. The mean squared distance to a unit uniform mask amplitude is at most $4\epsilon/\beta$. This controls row shapes, without certifying the entire joint law of a nearly optimal device.

A single schedule of the nested masks in [59D](shortlist-proof.md) achieves the bound at every deadline. For any prior the recorded history has likelihood constant on the surviving paths, zero off them. Successively removing uniformly chosen labels other than a given true label is one classical realization. The diagonal masks give the same conditional shares and preserve phase. For a common Lipschitz decay at fixed $m$, $EA(X_t)=1+C(t)(A(p)-1)$. Strong concavity as in 59D makes the mean squared steps uniformly $O(1/n)$ even for competing instruments. Thus [59A](jumpcost-proof.md) translates the minimax price into the leading coefficient of least expected recording action, after multiplication by the common squared recording height divided by $\pi$. The estimate is centered using the known prior. No instrument is assumed to use the numerical prior to set its optical likelihoods.

Finally at $0<C<1$, $m>2$, the symmetric list price is strictly below the worst full-reveal-or-silence price. For $s<m$ use the mask inequality $Q\le(1-C)(1-1/s)$ from 59E. For $s=m$ use the strict chord improvement of 59D. There are finitely many $s$. At either extreme or for two paths strictness is lost. A universal whole-path rule would require a further premise, for example exact consistency under regrouping.
