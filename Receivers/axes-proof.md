# 32E · A sharp three-axis energy comparison

[Picture and consequences](axes.md) · [Sources and registered comparisons](axes-protocol.md)

## Boundary model

On every launch the classical input at the boundary is two complex vectors of modes, with total energy $T\ge0$ measured in a reference unit $E_*$. Form the $2\times2$ Gram matrix $G$ by summing the path amplitude outer products over unresolved labels. For $T>0$,
$$
G=T(I+r\cdot\sigma)/2,\qquad |r|\le1 .
$$
This is the standard [Stokes constraint](axes-protocol.md) from positivity. Every such $G$ can be realized with at most two internal modes. With one pure path vector, $|r|=1$. For a nonempty pulse all settings act on the same $G$. A trusted lossless analyzer applies the same rotation on every mode. Arbitrary choices of source brightness, preferred plane, tags or hidden correlations within a launch are otherwise allowed.

A fresh setting $i$ chosen independently with weight $w_i$ separates the two eigenmodes of $u_i\cdot\sigma$ at energy-preserving output ports. Incident energies are $T(1\pm u_i\cdot r)/2$. At first the two pads retain exactly $T$ and there is no other supply. A controller can transfer energy between them after learning $i$. Count gross energy moved, counting a transfer once at its destination. If the final fractional imbalance is $z_i=(X_i-Y_i)/T$, the least transfer for this setting and launch is $T|z_i-u_i\cdot r|/2$. Move the deficit once. For $T=0$ use zero score and zero cost. The preparation may include the controller's seed.

The assumption connecting settings is the existence of these common classical incoming amplitudes. In quantum mechanics the three energy differences are incompatible and have no such joint classical interpretation imposed. All results below concern a competitor for the **specified** readings. The projection inequality alone is earlier work.

## General reduction and the limitation of a mean

The largest mean absolute projection of a classical unit vector is
$$
\beta=\max_{|r|\le1}\sum_i w_i|u_i\cdot r|
=\max_{\epsilon_i=\pm1}\left|\sum_i w_i\epsilon_i u_i\right|.
$$
This is the signed-sum bound used in [steering tests](axes-protocol.md). For equal weights on $m=1,2,3$ orthogonal axes it is $1/\sqrt m$. For uniform directions on the sphere it is $1/2$ by integration of $|\cos\theta|$. Consequently the mean transfer $E W$ obeys
$$
E W\ \ge\ E\{\max(X,Y)-c T\},\qquad c=(1+\beta)/2 .
$$
The right side equals the negative of the allowed shortfall from a perfectly localized record relative to the target, plus $(1-c)ET$. Use zero if it is negative. With a single fixed unit ending on one side, uniform directions require at least $1/4$ moved on average, attained when the winner is whichever output has more energy. This statement does not fix any prescribed angular probability law.

For the **full law**, first compare the distribution of totals across settings. Disagreement is already a failure of conservation and independent choice in the ideal model. If the distributions agree, condition on $T$ and denote the marginal law of $z_i$ by $\nu_i$. For finitely many settings the minimum cost at that total is
$$
\inf_{\pi:\,\pi_i=\nu_i}\ E_{\pi}\left[\frac{T}{2}\min_{|r|\le1}\sum_i w_i|z_i-u_i\cdot r|\right].
$$
For necessity, condition on a hidden preparation and draw potential controller outputs for all settings with the right conditional laws. Only one will be observed. For sufficiency, sample a tuple from a coupling before choice, prepare its optimizing field, then carry out the requested transfer after the setting is known. This needs no prediction of the setting. A minimizer can be chosen measurably, for example take the least-norm minimizer by vanishing strictly convex regularization on the compact ball. Average over totals. Extra preparation constraints, finite transfer speed, a required phase or a common hidden law for additional settings can raise the minimum.

## Three orthogonal axes and discrete readings

Use $m=3$ equally likely orthogonal axes. Consider totals where the recorded output can be one-sided or equally split, with $z_i\in\{-1,0,1\}$. Write $k$ for the number of nonzero coordinates in a tuple. At the $k$ active coordinates the sum of errors is at least $k-\sqrt{k}$ by Cauchy–Schwarz. The other errors are nonnegative. For $k>0$ set $r_i=z_i/\sqrt{k}$, zero elsewhere in this coordinate system. For $k=0$ use $r=0$, possible with unresolved modes. Thus the tuple cost is $T f(k)$ where
$$
f(k)=(k-\sqrt k)/6 .
$$
If a single pure path mode were required, $k=0$ could not use the origin. This does not affect the reference example.

Let $q_i=\Pr(|z_i|=1\mid T)$ and $s=\sum_i q_i$. Join the four values of $f$ on $0,1,2,3$ by straight segments to form $\bar f$. The sharp average at this total is
$$
\boxed{T\bar f(s).}
$$
Successive slopes increase, so Jensen gives necessity. Lay three consecutive half-open intervals of lengths $q_i$ on $[0,s)$ and mark $U,U+1,U+2$ for one uniform $U\in[0,1)$. An interval includes at most one mark and is selected with probability $q_i$. Exactly the two integers bracketing $s$ are possible counts, one if $s$ is integral. Give selected coordinates the appropriate conditional signs. The resulting distribution has all prescribed marginals and attains the bound. This uses the elementary interval construction already seen in [30N](../Absorption/locality-proof.md#necessary-and-sufficient-condition).

With one unit and no equal splits, all three coordinates are active and the answer is $(1-1/\sqrt3)/2$. Every sign distribution on the cube diagonals attains it. Independent signs with any specified bias per setting already suffice. Consequently the minimum cannot distinguish squared-amplitude probabilities from arbitrary alternatives on these settings. At zero total, the signs have no observable role.

## Quantum benchmark

Take the 32D input with energy per photon $E_*=\hbar\omega$ at the nominal frequency. Independent common loss before choosing the setting maps weights $(.02,.97,.01)$ to $(.1171,.8748,.0081)$ at 90% survival. At fixed number $n$, occupy one path ray of Bloch vector $s_0=(.99,\sqrt{1-.99^2},0)$ with the other orthogonal mode vacant. Passive analysis gives a binomial split with probability $(1+u_i\cdot s_0)/2$. At two photons the one-sided probability is $(1+(u_i\cdot s_0)^2)/2$. Its sum over three axes is 2 for **every** pure ray. This is also the symmetric two-photon identity in [30M](../Absorption/triple-proof.md). The sharp cost per such pair is $2 f(2)=(2-\sqrt2)/3$. The mean-only bound would be $2/3-1/\sqrt3$. The full mixture costs
$$
.8748 f(3)+.0081\,2 f(2)=.1864486156381
$$
per launch. The number and probability laws are inputs of this calculation. None of them was assumed in the classical projection bound. The discrete readings are target data for the construction, which does not generate their spacing.

[Optical calculations](axes-data.csv) · [Projection and transport checks](axes-lp.csv) · [Field trials](axes-fields.csv) · [Model comparisons](axes-model.csv) · [Plot data](axes-curve.csv).

## Loss, metering and predeclared test

Keep all launches. With arbitrary final readings $X,Y\ge0$ use
$$
F(X,Y)=\frac{\max(X,Y)-c(X+Y)}{\max(1,X+Y)},\qquad c=(1+1/\sqrt3)/2 .
$$
Units are multiples of $E_*$. On the incident energies the expected score is nonpositive because the multiplier depends only on the total before choice. The score ranges from $1/2-c$ to $1-c$, an interval of length $1/2$. Moving energy $w$ at fixed total changes it by at most $w$. Removing energy $\ell$ changes it by at most $\ell$, by the coordinate derivatives on the pieces $X+Y<1$ and $X+Y>1$ and continuity at the boundaries. Thus $E F\le E W+E\ell$ with no assumption about which output loses energy. Additional unaccounted external work must be charged separately or excluded. The score bounds the mean movement of actual energy and does not normalize away the failed launches.

At the stated quantum mixture the expected score before reading errors is $.8748(1-c)+.0081(5/6-c)=.1852287236662$. The registered rule is a measured mean above .14 over 8,192 independent launches. Allow $E\ell\le.01$ after the switch and .020 additional total score bias. A bounded error of .005 in each reading costs at most .010 within the .020 by the derivative bound, even after clipping negative readings to zero. The null $E W\le.08$ gives mean at most .11 including errors. Hoeffding gives size $\le\exp(-8n(.14-.11)^2)<2.43\,10^{-26}$ and miss $\le\exp(-8n(.18522872-.020-.14)^2)<7.67\,10^{-19}$ for the specified reference without added downstream loss. The one-sided 99% lower limit is $\widehat F-.030-\tfrac12\sqrt{\log(100)/(2n)}=.14634$ for the simulated readings. This uses only the primary statistic. [Design](axes-design.csv) · [Controls](axes-test.csv).

For each herald log analyzer, both integrated readings, timestamps, apparatus readiness, escaped heat and independent work monitors. Use the same fixed interval, apertures, pulse spectrum and isolated pads at all settings. Include zero, anomalous and multiple responses. Calibrate the measured region, electrical bias and reset supplies as in [31A](../Retention/pad.md). Unreadable or saturated values can be scored at the minimum for a conservative inference. Independently calibrate analyzer transformations and setting probabilities on every admitted mode. A uniform rotation error of Euclidean length $\delta$ per Bloch axis changes the incident score by at most $\delta/2$. Selection correlated with preparation is outside the theorem. Loss before the choice merely changes the distribution of fields and the photon benchmark. After the choice it can invalidate the test if unbounded.

* Prepare a diagonal wave of total $1/c$ and throw away the weaker share. The recorded energy is one on one pad with zero transfer. Loss is $1/c-1=.26795$. The [discard control](axes-test.csv) mixes other totals similarly. It targets the score, not every cell of the reference distribution.
* Reveal the choice to the source and send the selected eigenmode at the correct strength. No transfer is needed. A bypass mode on which the analyzer does nothing also defeats the assertion. Unresolved labels with the same rotation were already included in $G$.
* Count inference and energy inference differ. With a powered detector the bit and calibrated optical input may agree even if the pad received energy from a supply. The assumed accuracy and total capture are laboratory requirements that have not been demonstrated here.

## Independent checks

[Implementation](axes.py) compares symmetric tensor evolution to binomial laws at $10^{-9}$. It constructs the ordered-interval coupling, independently minimizes absolute deviation by a continuous epigraph program on each potential pattern, and solves a second linear program over all joint probabilities. The results agree within $10^{-7}$ for the optical cases, arbitrary marginal laws, and held-out axes. An initial zero-vector optimizer start stopped on a line search at a near-solution. A strictly feasible interior start passed both feasibility and objective checks. A missing statistics import was corrected before the trial run. The [sphere mesh](axes-mesh.csv) refines separately to absolute error below $10^{-6}$. Mesh points are not trials. Seeds 3205000–1.

[Trial records](axes-trials.csv) include uniform additive errors, direct quantum sampling, an independent wave construction and both failure controls. The five ideal score means passed simultaneous 99% bounded checks. A separate Bonferroni check covers 36 random-setting number cells conditional on their sample sizes for the reference and its imitation. [Cell checks](axes-cells.csv). No hardware observations enter.

**Decision.** The same-meter comparison removes reliance on one arrangement having no redistribution. It retains a calibrated linear analyzer, a single input ensemble and a loss budget. The geometric minimum of moved energy fixes no outcome probabilities at three axes. The next issue is what happens if one wave law has to work for continuously many orientations.
