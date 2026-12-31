# 30U · Cyclic monotonicity, causal order and visible marks

[Illustration](looptest.md) · [Literature and fixed test](looptest-protocol.md) · [Solver](looptest.py)

## Which history rule is under test?

Take a setting-independent random variable $\lambda$. For each realization there is a fixed feasible set of complete histories h, with arbitrary costs $C_\lambda(h)$, and two functions $a(h),b(h)\in\{0,1\}$ denoting the observed early and late flags. Suppress any dependence of the feasible set and flags on $\lambda$. A setting $u=(x,y)$ rewards a by x and b by y, in common cost units. There are no other changes. The report comes from a global minimizer of

$$
C_\lambda(h)-xa(h)-yb(h).
$$

Assume finite attained values and measurable choices. Ties can even be resolved differently at different settings. Common setting-dependent additive constants are irrelevant. No independence between history costs, continuity of their law, locality of the hidden state or restriction on internal computation is needed. An infinite set of histories is harmless because only the least cost for each of at most four observable pairs matters.

This hypothesis permits nonlinear hidden interactions, but changing the controls cannot change those interactions. In particular, the **split settings** of 30S and 30T need not be additive rewards, since altering an optical supply can change the entire cost table. The theorem here applies to other functional forms of the base cost and a specific control coupling. The earlier tests still stand on their own.

## A finite and an integrated condition

Write $f_\lambda(u)=\max_h\{xa(h)+yb(h)-C_\lambda(h)\}$ and $r_\lambda(u)$ for the selected pair. At any two settings

$$
r_\lambda(u)\cdot(v-u)\le f_\lambda(v)-f_\lambda(u).
$$

Just retain the old maximizing history as a candidate. Sum this bound along any finite closed polygon before averaging. For $R(u)=(P(u),Q(u))=\mathbb E r_\lambda(u)$,

$$
\boxed{\sum_i R(u_i)\cdot(u_{i+1}-u_i)\le0,\qquad u_{k+1}=u_1.}
$$

This is [cyclic monotonicity](looptest-protocol.md) with the rewards sign convention. The proof handles atoms and ties directly. It does not require finite expected absolute cost because the inequalities can be summed at fixed hidden state. For a two-point loop the inequality becomes $(R(v)-R(u))\cdot(v-u)\ge0$. Passing all those inequalities alone will not suffice.

For the directional implication define $F(u)=\mathbb E[f_\lambda(u)-f_\lambda(u_*)]$ at a fixed reference setting. Each difference is bounded in magnitude by $\|u-u_*\|_1$. F is convex and Lipschitz, and the averaged inequality makes R a subgradient. On each horizontal line P agrees almost everywhere with the derivative of F along the line. Similarly Q is the vertical derivative almost everywhere on each vertical line. Integrating the increments around a rectangle gives

$$
\int_{x_0}^{x_1}\!\![P(x,y_1)-P(x,y_0)]\,dx
=
\int_{y_0}^{y_1}\!\![Q(x_1,y)-Q(x_0,y)]\,dy .
$$

Thus if the earlier marginal P is independent of the later control, then for each pair of early settings the two Q responses agree almost everywhere in y. More precisely the horizontal increments of F are independent of y, so $F(x,y)=G(x)+H(y)$. At every differentiability point of the convex H, Q is independent of x for **all** x. This excludes at most countably many interior y because the one-sided slopes of H are monotone. Continuous Q removes these exceptions, including boundaries by limits. Without continuity, at a tie for the late bit exactly at one value of y one may choose b by looking at x. This is why no pointwise theorem is asserted under arbitrary tie handling.

Equivalently for smooth marginals $\partial_y P=\partial_x Q$. The result concerns response to the two conjugate controls. It permits correlations without such a response and places no constraint on unrelated hidden coordinates. [Vignale and Galley](looptest-protocol.md) give important reasons to distinguish this restricted visible minimum from general causal variational descriptions.

## A forward memory passes every pairwise test

Let the first bit be Bernoulli x. With probability $\alpha$ copy it, otherwise use an independent Bernoulli y. Thus $P=x$, $Q=\alpha x+(1-\alpha)y$. All randomness is independent of the settings before threshold application. For changes $(s,t)$ in settings the two-point test is

$$
s^2+\alpha st+(1-\alpha)t^2
=(s+\alpha t/2)^2+(1-\alpha-\alpha^2/4)t^2.
$$

The last coefficient is positive at $\alpha=.75$ and at the held-out .43. But the rectangle integral differs by $\alpha(x_1-x_0)(y_1-y_0)$. This is genuine one-way influence, with no need for a dependence of an earlier mark on a later setting.

For the unit square traverse counterclockwise from the origin, m steps per side. Use the response at the **start** of each step. The loop sum is

$$
L_m=\alpha-(2-\alpha)/m.
$$

Indeed the bottom and top sums together give $-1/m$, the right and left give $\alpha-(1-\alpha)/m$. A single arrow selected uniformly and scored by the signed bit has mean $L_m/4$. The prescribed m = 5, $\alpha=.75$ gives .125. Even an approximate reproduction of both marginals on those twenty settings needs maximum error at least .125, since the score is a signed average. At m = 1 the sum is −.5. A comparison looking only at the four corners would fail to expose the problem. Refining the mesh changes the statistic, independently of trial uncertainty.

## What the instrument assumes

A classical controller draws two uniform numbers, compares them with x,y and copies the early result with the stated probability. Equivalently perform two separate binary optimizations with local thresholds, then use the recorded early bit to select the final readout. The physical memory has a write and a later read. The global cost rule would require the **displayed** late bit to earn the y reward. A separate copy after the decision violates that assumption. If costs themselves can depend on the settings, an even simpler bypass draws any desired pair according to the target probabilities and assigns cost zero to that pair and four to every other. It wins on the entire unit square. This puts the desired history law into the choice of costs.

For a quantum comparator initialize two separate two-level memories in $\sqrt{1-x}|0\rangle+\sqrt{x}|1\rangle$ and the analogous y state. Read the first in the displayed basis. With probability $\alpha$ overwrite the second by the recorded bit, otherwise measure its original population. The copy channel on the joint state has Kraus operators $|i,i\rangle\langle i,j|$ for all bits i,j. The mixture with the identity channel gives the same diagonal statistics. Logging the first bit before the channel leaves those probabilities unchanged. The [settings table](looptest-settings.csv) gives the full two-bit law, including blanks. The mixture and recording operation are supplied. This is a controllable memory experiment, not a derivation of the physical measurement rule.

The two probabilities are coefficients of **postulated** local cost shifts in the tested representation. In an actual quantum circuit the knobs change the preparation. An independent physical proposal must justify the reward map, its units, the fixed hidden ensemble and the identity of the optimized and displayed bits. Even a successful memory test cannot establish those identifications. It can reject attempts to represent the specified two-dial device in this form. No optical interference or energy quantization claim follows.

## Errors and verification

Randomly interleave 20 arrows with a fresh reset and preparation per trial. Present the starting setting only to the apparatus. Score the early flag on horizontal and the late flag on vertical arrows, positive for increasing and negative for decreasing steps. Keep both flags, missed marks and times without filtering. Verify dial scales and orientation independently. A calibrated digital implementation needs bounds on preparation, copying and reading in addition to independence. In an optional two-splitter implementation use the [30Q source and detector law](balance-proof.md#the-observable-and-its-uncertainty) for two independent raw bits with the same classical overwrite applied electronically. Including splitter error .002, the two raw-bit error allowances sum to at most .0126 by the [30T budget](bias-proof.md#what-to-record). Retain both underlying detector flags, including coincidences, as well as the displayed bits. Allow at most .0024 more mean error from copying, score setting, recovery and other effects combined. A control that also changes the hidden law is a model change, not a readout tolerance.

Under .015 adverse mean bias in each direction, with n = 8,192 independent trials and k = 512, reject the fixed-cost family at a sum of at least k. Hoeffding bounds for range two give size at most $\exp[-(k-.015n)^2/(2n)]$ and miss probability at most $\exp[-(.110n-k+1)^2/(2n)]$. [Size](looptest-test.csv) is below .000097 and power above .99990. A null result does not establish the global family. The six planned 30P–U statistics have aggregate nominal size below .00075 by a union bound under the respective nulls. Combined with a simultaneous calibration failure allowance of .009 that would keep family error below .01. No physical trial has been run.

[Replay](README.md#replay) with looptest.py and looptest_plot.py. The optimizer checks all 81 four-cost tables from $\{0,.4,.8\}^4$, including most favorable tie selection for each arrow. A linear feasibility problem for supporting planes through the 36 grid vertices fails for the forward device and succeeds for two independent bits. Kraus propagation agrees with independent classical enumeration within $10^{-9}$. [Mesh effects](looptest-data.csv) and [seeded trials](looptest-sample.csv) are separate. Seed 3002101, 131,072 trials per case, 20 checks including m = 7 and $\alpha=.43$, simultaneous 99% Hoeffding radius $\sqrt{2\log(40/.01)/131072}$. No comparison chosen by the simulated outputs.
